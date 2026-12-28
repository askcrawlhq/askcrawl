from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best crm for a small business", "easiest crm for a sales team of five", "best free crm"]
job = dict(prompts=prompts,
           engines=["chatgpt.web", "perplexity.web", "google.ai_mode", "gemini.web"], samples=2)
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.0621" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.0621", idempotency_key="docs-mentions-1")
print(len(run.answered), "answers, cost $" + run.charged)
for each in run.recommendations()[:6]:                       # who the answers recommend
    print(each["name"], each["count"], each["engines"])
for row in client.visibility([run.job_id], brand="HubSpot", domains=["hubspot.com"])["rows"]:
    seen, cited = row["mention_rate"], row["citation_rate"]
    print(row["engine"], f"HubSpot mentioned {seen['count']}/{seen['sample_size']}, site cited {cited['count']}/{cited['sample_size']}")
