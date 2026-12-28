from askcrawl import AskCrawl

client = AskCrawl()  # Reads ASKCRAWL_API_KEY.
job = dict(prompts=["best project management software for a 10-person agency"],
           engines=["chatgpt.web"])
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.0018" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.0018", idempotency_key="docs-chatgpt-1")
if not run.answered:
    raise SystemExit("Check the job status and charges before requesting another answer.")
answer = run.answered[0]
print(answer["text"][:200])
for c in answer["citations"] or []:
    print({True: "used ", False: "found"}.get(c.get("cited"), "unknown"), c["url"])
print("searches:", answer["search_queries"])
print("cost $" + run.charged)
