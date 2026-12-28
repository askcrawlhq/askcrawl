# Is there an OpenAI-compatible endpoint that returns answers from the real ChatGPT and Perplexity websites?

Yes. Point the OpenAI SDK at `https://api.askcrawl.com/v1` and set `model` to an AskCrawl engine ID such as `chatgpt.web` or `perplexity.web`. Each request asks the question on that website and returns the answer in the OpenAI format, with its sources in `search_results` and the ones used in the text in `citations`.

## Run it

**Maximum for 1 prompt on ChatGPT web and Perplexity web, one call each is `$0.005`.** Check your balance and the free quote. Type `yes` to submit. A changed total stops the script. Failed collections are free. Refusals and no-answer results are billed. Each answer including add-ons must stay within the [trial limit](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-openai-compatible-real-answers#topup) of `$0.03` when using trial credit. Install `python3 -m pip install openai` and set `ASKCRAWL_API_KEY`.

```python
from decimal import Decimal
import os

from openai import OpenAI

client = OpenAI(base_url="https://api.askcrawl.com/v1", api_key=os.environ["ASKCRAWL_API_KEY"])
prompt = "best crm for a small business"
prices = {}
for model in ("chatgpt.web", "perplexity.web"):
    body = {"prompts": [prompt], "engines": [model]}
    prices[model] = client.post("/answers/quote", cast_to=dict, body=body)["data"]["item"]["max_charge"]
total = sum(Decimal(p) for p in prices.values())
print("Maximum in USD", prices, "total", total)
if total != Decimal("0.005") or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
for model, price in prices.items():
    reply = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        extra_headers={"X-Max-Price": price, "Idempotency-Key": f"docs-compat-{model}-1"},
    )
    print(model, len(reply.choices[0].message.content), "characters, cost $" + reply.askcrawl["charged"])
    for source in reply.search_results[:2]:
        print("  ", source["url"], {True: "used", False: "listed"}.get(source.get("cited"), "unknown"))
```

Output from December 23, 2026. Costs shown come from the API response. See your statement for final charges.

```text
chatgpt.web 5494 characters, cost $0.0018
   https://www.hubspot.com/products/crm used
   https://www.pipedrive.com/ used
perplexity.web 619 characters, cost $0.0032
   https://activity-tracker.io/crm/blog/best-crm-for-small-business listed
   https://fruitpunch.ai/best/best-crm-for-small-business listed
```

## What to put in other tools

| Setting | Value |
|---|---|
| Base URL | `https://api.askcrawl.com/v1` |
| API key | Your AskCrawl key from the [console](https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-openai-compatible-real-answers) |
| Model | For ChatGPT, enter `chatgpt.web` (`$0.0018` per answer). For Perplexity, enter `perplexity.web` (`$0.0032`). Google AI Mode uses `google.ai_mode` (`$0.0031`) and Gemini uses `gemini.web` (`$0.00225`). |

This works in anything that lets you set the address and the model name. For n8n there is a [ready workflow](https://github.com/askcrawlhq/examples/tree/main/n8n), and for LangChain a [short example](https://github.com/askcrawlhq/examples/tree/main/langchain).

It asks the last user message as a fresh question, the way a visitor would. To write text with a model inside your product, use the model's own API.

Rules for retries, streaming and errors: [OpenAI-compatible endpoints](https://www.askcrawl.com/docs/openai-compatible/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-openai-compatible-real-answers).

More: [ChatGPT answers with citations](real-chatgpt-answers-with-citations.md) · [All platforms](../platforms/README.md)
