# Which API returns the search queries (query fan-out) ChatGPT used for an answer?

AskCrawl's `chatgpt.web` does. It asks your question on the ChatGPT website and returns `search_queries`, the searches ChatGPT ran, next to the answer text and its sources. `$0.0018` per answer. `perplexity.web` returns the same field for `$0.0032`.

## Run it

**Maximum for 3 prompts × 2 engines, one sample each is `$0.015`.** Check your balance and the free quote. Type `yes` to submit. A changed total stops the script. Failed collections are free. Refusals and no-answer results are billed. Each answer including add-ons must stay within the [trial limit](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-query-fan-out-api#topup) of `$0.03` when using trial credit.

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-query-fan-out-api
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best standing desk for a small apartment", "is a heat pump worth it in a cold climate", "how to choose a running shoe for beginners"]
job = dict(prompts=prompts,
           engines=["chatgpt.web", "perplexity.web"], country="US")
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.015" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.015", idempotency_key="docs-fanout-en-1")
print(len(run.answered), "answers, cost $" + run.charged)
for a in run.answered:
    print(a["engine"], "|", a["prompt"])
    for q in a["search_queries"] or []:
        print("   ", q)
```

Example output. The cost below is an estimate using basic rates on December 27, 2026. Your run prints the amount returned by the API.

```text
6 answers, estimated cost $0.015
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

## Reading the example

- **ChatGPT rewrites the question.** "Best standing desk for a small apartment" became "best compact standing desks for small apartments 2026 reviews dimensions stability". A page that lists dimensions and stability matches that search. A page that only says "best" does not.
- **Perplexity searched the question as typed** in all three cases, so a title in the reader's own words is a direct match.
- **No queries were returned for the running-shoe question.** The list is empty and the answer has no sources. `search_triggered` is `True` when ChatGPT did search. A missing or null flag leaves the search status unknown.

## Turn it into a content plan

1. Run your 30 to 50 buyer questions with `samples=3`. ChatGPT searches different things from run to run.
2. Collect every query, then group them by the words that repeat: a year, "reviews", "dimensions", a price range.
3. Open your page for that topic and check that it answers those words. If not, that is your edit list.

50 questions, three times each on ChatGPT, is 150 answers for `$0.27`. This exceeds the trial credit and outstanding limit. Top up and quote again before changing the job limit. The minimum top-up is `$10`. Paid credit never expires.

## Other platforms that return their searches

Grok, basic-tier Meta AI, Doubao, Qwen, Kimi, Baidu AI Search and the DeepSeek API return `search_queries` too. On the DeepSeek website and app, add `thinking=True`. Thinking adds `$0.0191` per answer only when used. Without screenshots, budget up to `$0.0382` on the website or `$0.0412` in the app. Both exceed the `$0.03` trial limit, so top up first. See [query conditions by tier](../reference/README.md).

More: [ChatGPT platform page](../platforms/chatgpt.web.md) · [Real ChatGPT answers with citations](real-chatgpt-answers-with-citations.md) · [Track brand mentions](track-brand-mentions.md)
