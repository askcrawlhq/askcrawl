from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("家用咖啡机怎么选，有哪些推荐？", ["doubao.app", "deepseek.app"], samples=5,
                      max_price="0.25", idempotency_key="docs-competitors-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for each in run.recommendations()[:8]:           # AI 推荐了谁，几条回答推荐
    print(each["name"], each["count"], each["engines"])
for row in client.visibility([run.job_id], brand="美的")["rows"]:
    rate = row["mention_rate"]
    print(row["engine"], f"美的 {rate['count']}/{rate['sample_size']}，95% 区间 {rate['low']:.0%}–{rate['high']:.0%}")
