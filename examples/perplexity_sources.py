import csv
from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
questions = ["跨境电商独立站用什么建站工具好？", "便携储能电源哪个牌子好？", "小团队用什么视频会议软件？", "扫地机器人出口美国要什么认证？"]
job = dict(prompts=questions,
           engines=["perplexity.web"], samples=2)
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0256" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0256", idempotency_key="docs-pplx-zh-1")
sources = run.citations()
print(len(run.answered), "条回答，", len(sources), "个来源，用进回答", sum(c["cited"] is True for c in sources), "个，花费 $" + run.charged)
with open("perplexity.csv", "w", newline="", encoding="utf-8-sig") as f:   # Excel 直接打开
    table = csv.writer(f)
    table.writerow(["问题", "标题", "网址", "用进回答"])
    table.writerows([c["prompt"], c["title"], c["url"], c["cited"]] for c in sources)
in_answers = Counter()                                                     # 每个网站出现在几条回答里
for a in run.answered:
    in_answers.update({urlsplit(c["url"]).netloc.removeprefix("www.") for c in a["citations"] or []})
for site, n in in_answers.most_common(6):
    print(n, site)
