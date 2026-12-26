# Which API returns the search queries (query fan-out) ChatGPT used for an answer?

AskCrawl's `chatgpt.web` does. It asks your question on the ChatGPT website and returns `search_queries`, the searches ChatGPT ran, next to the answer text and its sources. $0.0018 per answer. `perplexity.web` returns the same field for $0.0032.

## Run it

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best standing desk for a small apartment", "is a heat pump worth it in a cold climate", "how to choose a running shoe for beginners"]
run = client.ask_many(prompts, ["chatgpt.web", "perplexity.web"], country="US",
                      max_price="0.04", idempotency_key="docs-fanout-en-1")
print(len(run.answered), "answers, cost $" + run.charged)
for a in run.answered:
    print(a["engine"], "|", a["prompt"])
    for q in a["search_queries"] or []:
        print("   ", q)
```

Output on December 26, 2026:

```text
6 answers, cost $0.015
chatgpt.web | best standing desk for a small apartment
    best compact standing desks for small apartments 2026 reviews dimensions stability
perplexity.web | best standing desk for a small apartment
    best standing desk for a small apartment
chatgpt.web | is a heat pump worth it in a cold climate
    cold climate heat pumps performance efficiency below freezing costs backup heating cold climate 2025
perplexity.web | is a heat pump worth it in a cold climate
    is a heat pump worth it in a cold climate
chatgpt.web | how to choose a running shoe for beginners
perplexity.web | how to choose a running shoe for beginners
    how to choose a running shoe for beginners
```

## What this run shows

- **ChatGPT rewrites the question.** "Best standing desk for a small apartment" became "best compact standing desks for small apartments 2026 reviews dimensions stability". A page that lists dimensions and stability matches that search. A page that only says "best" does not.
- **Perplexity searched the question as typed** in all three cases, so a title in the reader's own words is a direct match.
- **ChatGPT skipped the web for the running-shoe question.** The list is empty and the answer has no sources. `search_triggered` is `True` when ChatGPT did search.

## Turn it into a content plan

1. Run your 30 to 50 buyer questions with `samples=3`. ChatGPT searches different things from run to run.
2. Collect every query, then group them by the words that repeat: a year, "reviews", "dimensions", a price range.
3. Open your page for that topic and check that it answers those words. If not, that is your edit list.

50 questions, three times each on ChatGPT, is 150 answers for $0.27.

## Other platforms that return their searches

Grok, Meta AI, Doubao, Qwen, Kimi, Baidu AI Search and the DeepSeek API return `search_queries` too. On the DeepSeek website and app, add `thinking=True`. See the Searches column in the [platform list](../platforms/README.md).

More: [ChatGPT platform page](../platforms/chatgpt.web.md) · [Real ChatGPT answers with citations](real-chatgpt-answers-with-citations.md) · [Track brand mentions](track-brand-mentions.md)
