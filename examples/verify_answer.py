from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["扁平足适合穿什么跑步鞋？"],
           engines=["doubao.app"], screenshot=True)
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0382" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0382", idempotency_key="docs-verify-1")
if not run.answered:
    raise SystemExit("没有可查正文，请核对任务状态和账单")
answer = run.answered[0]
proof = client.evidence(answer["id"])
print("采集时间", answer["evidence"]["captured_at"], "入口", answer["conditions"]["surface"])
print("原始返回", bool(proof["raw_url"]), "校验值", proof["sha256"][:16] + "…")
print("App 整屏截图", bool(proof["screenshot_url"]), "官方分享链接", bool(proof["share_url"]))
print("花费 $" + run.charged)
