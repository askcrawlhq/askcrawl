from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("扁平足适合穿什么跑步鞋？", "doubao.app", max_price="0.10", idempotency_key="docs-verify-1", screenshot=True)
answer = run.answered[0]
proof = client.evidence(answer["id"])
print("采集时间", answer["evidence"]["captured_at"], "入口", answer["conditions"]["surface"])
print("原始返回", bool(proof["raw_url"]), "校验值", proof["sha256"][:16] + "…")
print("App 整屏截图", bool(proof["screenshot_url"]), "官方分享链接", bool(proof["share_url"]))
print("花费 $" + run.charged)
