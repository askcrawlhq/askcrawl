from askcrawl import AskCrawl

client = AskCrawl()  # 读环境变量 ASKCRAWL_API_KEY
run = client.ask_many("300 元以内的机械键盘推荐", ["doubao.app", "yuanbao.app", "qwen.app"],
                      max_price="0.12", idempotency_key="docs-app-answers-1")
for a in run.answered:
    print("==", a["engine"], a["evidence"]["captured_at"])
    print(a["text"][:120].replace("\n", " "))
    print("来源", len(a["citations"] or []), "条，用进回答的", sum(bool(c["cited"]) for c in a["citations"] or []), "条")
    print("搜索词", a["search_queries"])
    for p in (a["products"] or [])[:2]:
        print("商品卡", p["title"], p["price_text"], p["seller"], p["platform"])
run.to_csv("answers.csv")
print("一共", len(run), "条，花费 $" + run.charged)
