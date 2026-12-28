from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["小户型适合买什么扫地机器人？", "敏感肌用什么防晒霜比较好？", "小团队做项目管理用什么软件？"],
           engines=["deepseek.app", "deepseek.api"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0855" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0855", idempotency_key="docs-deepseek-sources-1")
used = [c for c in run.citations() if c.get("cited") is True]   # 只数明确引用
print(len(run.answered), "条回答，搜到", len(run.citations()), "个来源，用进回答", len(used), "个，花费 $" + run.charged)
for site, n in Counter(urlsplit(c["url"]).netloc.removeprefix("www.") for c in used).most_common(8):
    print(n, site)
for c in used[:3]:
    print(c["engine"], c["title"], c["url"])
