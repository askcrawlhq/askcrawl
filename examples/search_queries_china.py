from askcrawl import AskCrawl

client = AskCrawl()
questions = ["三口之家买多大容量的洗衣机？", "刚毕业租房要注意什么？", "跑步膝盖疼应该换什么鞋？"]
run = client.ask_many(questions, ["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "chatgpt.web"],
                      max_price="0.10", idempotency_key="docs-fanout-zh-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for a in run.answered:
    if a["search_queries"]:                       # 空的不打印
        print(a["engine"], a["prompt"], a["search_queries"])
