import csv
from collections import defaultdict

from askcrawl import AskCrawl

CLIENTS = {  # 客户 → 品牌名和要问的题。20 个客户、每家 10 题也是这个写法
    "客户A": ("石头", ["小户型适合买什么扫地机器人？", "扫地机器人哪个牌子耐用？"]),
    "客户B": ("纷享销客", ["适合小公司的 CRM 有哪些？", "外勤销售团队用什么 CRM？"]),
}
ENGINES = ["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "deepseek.api", "yuanbao.web", "kimi.web"]

client = AskCrawl()
rows = []
for name, (brand, questions) in CLIENTS.items():
    run = client.ask_many(questions, ENGINES, max_price="0.20", idempotency_key=f"docs-clients-{name.encode().hex()}-1")
    hit = defaultdict(lambda: [0, 0])
    for a in run.answered:
        hit[a["engine"]][0] += brand in a["text"]
        hit[a["engine"]][1] += 1
    rows += [[name, brand, engine, f"{yes}/{n}"] for engine, (yes, n) in hit.items()]
    print(name, len(run.answered), "条回答，没采到", len(run.failed), "条，花费 $" + run.charged)
with open("clients.csv", "w", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerows([["客户", "品牌", "平台", "被点名"], *rows])
for row in rows:
    print(*row)
