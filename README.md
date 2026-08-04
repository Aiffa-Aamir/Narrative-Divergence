# 🗞️ Narrative Divergence

Same story. Different spin. See it.

A tool that pulls the same news event from multiple outlets and uses an LLM to analyze sentiment, framing, and tone — surfacing how each source spins the story, alongside one neutral unified summary.

# 🔗 Live: [narrativedivergence-aiffaaamir.vercel.app](https://narrativedivergence-aiffaaamir.vercel.app/)

# Demo

1. Brutalist landing page:
   <img width="904" height="334" alt="1" src="https://github.com/user-attachments/assets/5b812d90-d5e0-47b0-9a95-7030ef33e1c5" />
2. Search a topic:
   <img width="739" height="302" alt="2" src="https://github.com/user-attachments/assets/d6b3f453-35a5-4601-8974-8fd47e8b7b94" />
3. Per-outlet sentiment + framing cards:
   <img width="674" height="396" alt="3" src="https://github.com/user-attachments/assets/8bc5baed-5e78-44ed-beea-e64c29674c0b" />
4. Unified neutral summary + comparison:
   <img width="676" height="419" alt="4" src="https://github.com/user-attachments/assets/de9542db-5292-4725-807b-d507aba3bc05" />
5. Real source article (BBC) matched by the tool"
  <img width="934" height="422" alt="5" src="https://github.com/user-attachments/assets/c471d32a-ffbc-4494-b290-00be99c1695f" />

What it does

Enter any news topic → the app:

Fetches the top matching article from Reuters, BBC, AP News, and Al Jazeera via Google News RSS
Runs each through an LLM to extract:
Sentiment label + score (-1.0 to 1.0)
Framing angle (e.g. "criticizes government policy" vs "optimistic about social change")
Key tone words
Generates one unified, bias-stripped summary of what actually happened
Renders everything as brutalist-style comparison cards

Example: searching "India Gen Z protest 2026" shows Reuters framing it as youth against Modi's policies (negative, -0.70) while BBC frames it as optimistic social change (positive, 0.70) — same event, opposite spin.

## Tech Stack

| Layer | Tool | Why |
|---|---|---|
| LLM | Groq API (llama-3.1-8b-instant) | Free tier, fast inference |
| News source | Google News RSS | Free, no API key |
| Backend | Python (serverless function) | Lightweight, no server to manage |
| Deployment | Vercel | Free hosting, auto-deploy from GitHub |
| Frontend | Vanilla HTML/CSS/JS | No build step, zero dependencies |
| Package management | uv | Fast, modern Python dep management |

## Architecture

```
User query
   → api/analyze.py (Vercel serverless handler)
      → src/news_fetch.py   → pulls 1 article per outlet via RSS
      → src/analyzer.py     → orchestrates per-article LLM analysis
         → src/llm_client.py → calls Groq for sentiment/framing (per article)
                              → calls Groq once more for unified summary
   → JSON response → rendered as cards + summary box
```

## Project Structure

```
narrative-divergence/
├── api/
│   └── analyze.py        # Vercel serverless entrypoint
├── src/
│   ├── news_fetch.py      # RSS fetching logic
│   ├── llm_client.py      # Groq API wrapper
│   └── analyzer.py        # Sentiment/framing orchestration
├── public/
│   ├── index.html
│   ├── app.js
│   └── style.css
├── pyproject.toml
├── vercel.json
├── requirements.txt
└── .env.example
```

## Run Locally

```bash
git clone https://github.com/Aiffa-Aamir/Narrative-Divergence.git
cd Narrative-Divergence
uv sync
cp .env.example .env
# add your free Groq API key to .env (console.groq.com)
vercel dev
```

Open `http://localhost:3000`

## API

```
GET /api/analyze?topic=<your+topic>
```

Returns:

```json
{
  "unified_summary": "string",
  "articles": [
    {
      "outlet": "Reuters",
      "title": "string",
      "link": "string",
      "analysis": {
        "sentiment": "negative",
        "sentiment_score": -0.70,
        "framing": "criticizes government policy",
        "tone_words": ["turned", "against", "cockroach"]
      }
    }
  ]
}
```

## Known Limitations

- Analyzes only the RSS snippet, not full article text
- Single top article per outlet (no multi-article sampling)
- No caching — repeated queries re-run the full LLM pipeline
- Google News RSS is unofficial and could change without notice

## Roadmap

- [ ] Parallelize LLM calls with `asyncio.gather` for lower latency
- [ ] Cache repeated topic queries
- [ ] Full-article scraping for deeper analysis
- [ ] Visual bias meter (aggregate sentiment spread across outlets)
