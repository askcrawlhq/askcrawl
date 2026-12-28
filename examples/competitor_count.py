from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["家用咖啡机怎么选，有哪些推荐？"],
           engines=["doubao.app", "deepseek.app"], samples=5)
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.206" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.206", idempotency_key="docs-competitors-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for each in run.recommendations()[:8]:           # AI 推荐了谁，几条回答推荐
    print(each["name"], each["count"], each["engines"])
for row in client.visibility([run.job_id], brand="美的")["rows"]:
    rate = row["mention_rate"]
    print(row["engine"], f"美的 {rate['count']}/{rate['sample_size']}，95% 区间 {rate['low']:.0%}–{rate['high']:.0%}")
