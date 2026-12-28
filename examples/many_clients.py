import csv
import hashlib
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

from askcrawl import AskCrawl

categories = "扫地机器人 降噪耳机 运动手表 显示器 投影仪 打印机 吸尘器 咖啡机 净水器 空气净化器 洗碗机 电饭锅 冰箱 空调 取暖器 加湿器 相机 路由器 阅读器 电脑椅".split()
topics = "选哪款？ 哪款耐用？ 有什么平价款？ 新手怎么选？ 哪家售后好？ 常见误区有哪些？ 哪款容易维护？ 有什么高端款？ 怎么挑型号？ 哪些牌子值得比较？".split()
clients = {f"C{i:02}": (f"品牌{i:02}", [c + t for t in topics])
           for i, c in enumerate(categories, 1)}
engines = ["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "deepseek.api", "yuanbao.web", "kimi.web"]
folder = Path("round-01")
folder.mkdir(exist_ok=True)
api = AskCrawl(max_retries=0)
plan = {}
for name, (brand, questions) in clients.items():
    body = dict(prompts=questions, engines=engines, samples=1)
    price = api.quote(**body)["max_charge"]
    key = hashlib.sha256(json.dumps([folder.name, name, brand, body]).encode()).hexdigest()
    path = folder / (name + ".json")
    prior = json.loads(path.read_text()) if path.exists() else None
    if prior and (prior["key"] != key or prior["price"] != price or not prior.get("job")):
        raise SystemExit(f"{name} 输入或报价变动，或成单情况不明。先核对原任务。")
    plan[name] = (body, price, key, path, prior)
    print(name, price, "已有任务" if prior else "待提交")

total = sum(Decimal(v[1]) for v in plan.values())
print("整轮美元上限", total)
if total > Decimal("12.67") or any(Decimal(v[1]) > Decimal("0.6335") for v in plan.values()):
    raise SystemExit("超过预算，未提交")
if input("确认按报价提交尚未开始的客户，请输入 yes ") != "yes":
    raise SystemExit("未提交")

rows = []
for name, (body, price, key, path, prior) in plan.items():
    if prior:
        job_id = prior["job"]
    else:
        record = dict(key=key, price=price)
        with path.open("x") as f:
            json.dump(record, f)
        job_id = api.ask(**body, max_price=price, idempotency_key=key)["id"]
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(dict(record, job=job_id)))
        temp.replace(path)
    job = api.wait(job_id)
    answers = list(api.answers(job_id))
    if len(answers) != len(body["prompts"]) * len(engines):
        raise SystemExit(f"{name} 结果不齐，保留编号再查")
    brand = clients[name][0]
    print(name, job_id, job["charged"], Counter(a["status"] for a in answers))
    for engine in engines:
        texts = [a["text"] for a in answers if a["engine"] == engine and a["status"] == "answered"]
        rows.append([name, brand, engine, sum(brand in text for text in texts), len(texts)])
with (folder / "clients.csv").open("w", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerows([["客户", "品牌", "平台", "字面提及次数", "有回答条数"], *rows])
