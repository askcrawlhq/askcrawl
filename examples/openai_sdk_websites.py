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
