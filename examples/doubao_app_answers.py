from askcrawl import AskCrawl

client = AskCrawl()  # 读环境变量 ASKCRAWL_API_KEY
job = dict(prompts=["300 元以内的机械键盘推荐"],
           engines=["doubao.app", "yuanbao.app", "qwen.app"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0573" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0573", idempotency_key="docs-app-answers-1")
for a in run.answered:
    print("==", a["engine"], a["evidence"]["captured_at"])
    print(a["text"][:120].replace("\n", " "))
    print("来源", len(a["citations"] or []), "条，用进回答的", sum(c.get("cited") is True for c in a["citations"] or []), "条")
    print("搜索词", a["search_queries"])
run.to_csv("answers.csv")
print("一共", len(run), "条，花费 $" + run.charged)
