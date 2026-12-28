from askcrawl import AskCrawl

client = AskCrawl()
questions = ["美国人买家用咖啡机看重什么？", "便携投影仪哪个牌子好？", "独立站怎么选收款方式？", "亚马逊新手卖什么品类好？"]
job = dict(prompts=questions,
           engines=["gemini.web"], samples=2)
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.018" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.018", retry_failed=0, idempotency_key="docs-gemini-zh-1")
print(len(run.answered), "条回答，", len(run.citations()), "个来源，花费 $" + run.charged)
for q in questions:
    answers = [a for a in run.answered if a["prompt"] == q]
    pages = [{c["url"] for c in a["citations"]} for a in answers if a["citations"] is not None]
    if len(answers) != 2 or len(pages) != 2:
        print(q, "实得", len(answers), "条回答，无法比较。需要两条回答且都有来源清单。")
        if pages:
            print("已有清单列出", len(pages[0]), "个网页")
        continue
    first, second = pages
    print(q, "第一次", len(first), "个网页，第二次", len(second), "个，相同", len(first & second), "个")
for name in run.recommendations()[:6]:          # Gemini 推荐了谁
    print(name["name"], name["count"], "条回答推荐")
