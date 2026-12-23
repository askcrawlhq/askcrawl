from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("海外品牌的项目管理软件有哪些值得用？", ["doubao.app", "deepseek.app", "qwen.web"],
                      max_price="0.10", idempotency_key="docs-china-ai-1")
for a in run.answered:
    print(a["engine"], len(a["text"]), "characters,", len(a["citations"] or []), "sources")
for each in run.recommendations()[:8]:
    print(each["name"], each["count"], each["engines"])
print("cost $" + run.charged)
