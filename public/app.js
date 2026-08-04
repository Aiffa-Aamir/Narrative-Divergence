const API_BASE = "/api/analyze";

const input = document.getElementById("topicInput");
const btn = document.getElementById("analyzeBtn");
const loading = document.getElementById("loading");
const errorBox = document.getElementById("error");
const summaryBox = document.getElementById("summaryBox");
const summaryText = document.getElementById("summaryText");
const results = document.getElementById("results");

btn.addEventListener("click", runAnalysis);
input.addEventListener("keydown", (e) => e.key === "Enter" && runAnalysis());

async function runAnalysis() {
  const topic = input.value.trim();
  if (!topic) return;

  resetUI();
  loading.classList.remove("hidden");

  try {
    const res = await fetch(`${API_BASE}?topic=${encodeURIComponent(topic)}`);
    const data = await res.json();

    if (!res.ok) throw new Error(data.error || "Something went wrong");

    loading.classList.add("hidden");
    renderSummary(data.unified_summary);
    renderArticles(data.articles);
  } catch (err) {
    loading.classList.add("hidden");
    errorBox.textContent = err.message;
    errorBox.classList.remove("hidden");
  }
}

function resetUI() {
  errorBox.classList.add("hidden");
  summaryBox.classList.add("hidden");
  results.innerHTML = "";
}

function renderSummary(text) {
  summaryText.textContent = text;
  summaryBox.classList.remove("hidden");
}

function renderArticles(articles) {
  results.innerHTML = articles.map(articleCard).join("");
}

function sentimentBadge(sentiment, score) {
  const map = {
    positive: { emoji: "😊", class: "sentiment-positive" },
    negative: { emoji: "😠", class: "sentiment-negative" },
    neutral: { emoji: "😐", class: "sentiment-neutral" },
  };
  const s = map[sentiment] || map.neutral;
  return `<span class="badge ${s.class}">${s.emoji} ${sentiment.toUpperCase()} (${score.toFixed(2)})</span>`;
}

function articleCard(a) {
  const { analysis } = a;
  return `
    <div class="card">
      <div class="card-header">
        <span class="outlet-tag">${a.outlet}</span>
        ${sentimentBadge(analysis.sentiment, analysis.sentiment_score)}
      </div>
      <h3 class="card-title">${a.title}</h3>
      <p class="card-framing">🔍 Framing: ${analysis.framing}</p>
      <div class="tone-words">
        ${analysis.tone_words.map(w => `<span class="tone-chip">${w}</span>`).join("")}
      </div>
      <a href="${a.link}" target="_blank" class="card-link">Read original →</a>
    </div>
  `;
}