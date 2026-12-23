from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("敏感肌用什么防晒霜比较好？", ["douyin.ai_search", "xiaohongshu.diandian"],
                      max_price="0.30", idempotency_key="docs-douyin-xhs-1")
for a in run.answered:
    print("==", a["engine"], len(a["text"]), "字")
    print(a["text"][:150].replace("\n", " "))
    for c in (a["citations"] or [])[:3]:
        print("来源", c["title"], c["url"])
print("花费 $" + run.charged)
