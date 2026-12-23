# Is there an OpenAI-compatible endpoint that returns answers from the real ChatGPT and Perplexity websites?

Yes. Point the OpenAI SDK at `https://api.askcrawl.com/v1` and set `model` to an AskCrawl engine ID such as `chatgpt.web` or `perplexity.web`. Each request asks the question on that website and returns the answer in the OpenAI format, with its sources in `search_results` and the ones used in the text in `citations`.

## Run it

```python
import os

from openai import OpenAI

client = OpenAI(base_url="https://api.askcrawl.com/v1", api_key=os.environ["ASKCRAWL_API_KEY"])
for model in ("chatgpt.web", "perplexity.web"):
    reply = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "best crm for a small business"}],
        extra_headers={"Idempotency-Key": f"docs-compat-{model}-1"},
    )
    print(model, len(reply.choices[0].message.content), "characters, cost $" + reply.askcrawl["charged"])
    for source in reply.search_results[:2]:
        print("  ", source["url"], "used" if source["cited"] else "listed")
```

Output on December 23, 2026:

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
| API key | Your AskCrawl key from the [console](https://www.askcrawl.com/console/keys/?utm_source=github-docs) |
| Model | An engine ID: `chatgpt.web` ($0.0018), `perplexity.web` ($0.0032), `google.ai_mode` ($0.0031), `gemini.web` ($0.00225) |

This works in anything that lets you set the address and the model name. For n8n there is a [ready workflow](https://github.com/askcrawlhq/examples/tree/main/n8n), and for LangChain a [short example](https://github.com/askcrawlhq/examples/tree/main/langchain).

It asks the last user message as a fresh question, the way a visitor would. To write text with a model inside your product, use the model's own API.

Rules for retries, streaming and errors: [OpenAI-compatible endpoints](https://www.askcrawl.com/docs/openai-compatible/).

More: [ChatGPT answers with citations](real-chatgpt-answers-with-citations.md) · [All platforms](../platforms/README.md)
