from askcrawl import AskCrawl

client = AskCrawl()
questions = ["三口之家买多大容量的洗衣机？", "刚毕业租房要注意什么？", "跑步膝盖疼应该换什么鞋？"]
job = dict(prompts=questions,
           engines=["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "chatgpt.web"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.06165" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.06165", idempotency_key="docs-fanout-zh-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for a in run.answered:
    if a["search_queries"]:                       # 空的不打印
        print(a["engine"], a["prompt"], a["search_queries"])
