from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["海外品牌的项目管理软件有哪些值得用？"],
           engines=["doubao.app", "deepseek.app", "qwen.web"])
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.04745" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.04745", idempotency_key="docs-china-ai-1")
for a in run.answered:
    print(a["engine"], len(a["text"]), "characters,", len(a["citations"] or []), "sources")
for each in run.recommendations()[:8]:
    print(each["name"], each["count"], each["engines"])
print("cost $" + run.charged)
