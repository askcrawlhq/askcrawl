from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["敏感肌用什么防晒霜比较好？"],
           engines=["douyin.ai_search", "xiaohongshu.diandian_app"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.2366" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.2366", idempotency_key="docs-douyin-xhs-2")
for a in run.answered:
    print("==", a["engine"], len(a["text"]), "字")
    print(a["text"][:150].replace("\n", " "))
    for c in (a["citations"] or [])[:3]:
        print("来源", c["title"], c["url"])
print("花费 $" + run.charged)
