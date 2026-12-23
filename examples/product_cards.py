from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("300 元以内的机械键盘推荐", ["doubao.app", "yuanbao.app", "qwen.app"],
                      max_price="0.12", idempotency_key="docs-app-answers-1")
for card in run.products():
    print(card["engine"], card["position"], card["title"][:20], card["price_text"], card["seller"])
