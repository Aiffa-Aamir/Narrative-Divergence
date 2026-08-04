import json
from src.llm_client import call_llm

ANALYSIS_PROMPT = """Analyze this news article snippet.

Outlet: {outlet}
Title: {title}
Snippet: {summary}

Return ONLY valid JSON (no markdown, no backticks) with this exact shape:
{{
  "sentiment": "positive" | "negative" | "neutral",
  "sentiment_score": <float between -1.0 and 1.0>,
  "framing": "<one short phrase describing the angle/framing, e.g. 'focuses on economic risk'>",
  "tone_words": ["<word1>", "<word2>", "<word3>"]
}}"""

SUMMARY_PROMPT = """Here are headlines/snippets on the same news topic from different outlets:

{combined}

Write a neutral, unified 3-sentence summary of what actually happened, stripped of any outlet's framing bias."""


def analyze_article(article: dict) -> dict:
    prompt = ANALYSIS_PROMPT.format(
        outlet=article["outlet"],
        title=article["title"],
        summary=article["summary"],
    )
    raw = call_llm(prompt)
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        parsed = {
            "sentiment": "neutral",
            "sentiment_score": 0.0,
            "framing": "unavailable",
            "tone_words": [],
        }
    return {**article, "analysis": parsed}


def generate_unified_summary(articles: list[dict]) -> str:
    combined = "\n\n".join(
        f"[{a['outlet']}] {a['title']}: {a['summary']}" for a in articles
    )
    return call_llm(SUMMARY_PROMPT.format(combined=combined))


def run_full_analysis(articles: list[dict]) -> dict:
    analyzed = [analyze_article(a) for a in articles]
    summary = generate_unified_summary(articles) if articles else "No articles found."
    return {
        "articles": analyzed,
        "unified_summary": summary,
    }
