from askcrawl import AskCrawl

client = AskCrawl()  # Reads ASKCRAWL_API_KEY.
run = client.ask_many("best project management software for a 10-person agency", "chatgpt.web",
                      max_price="0.01", idempotency_key="docs-chatgpt-1")
answer = run.answered[0]
print(answer["text"][:200])
for c in answer["citations"]:
    print("used " if c["cited"] else "found", c["url"])
print("searches:", answer["search_queries"])
print("cost $" + run.charged)
