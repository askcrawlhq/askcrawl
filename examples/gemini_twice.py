from collections import defaultdict
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
questions = ["美国人买家用咖啡机看重什么？", "便携投影仪哪个牌子好？", "独立站怎么选收款方式？", "亚马逊新手卖什么品类好？"]
run = client.ask_many(questions, "gemini.web", samples=2, max_price="0.04", idempotency_key="docs-gemini-zh-1")
print(len(run.answered), "条回答，", len(run.citations()), "个来源，花费 $" + run.charged)
pages = defaultdict(list)                       # 问题 → 每次回答列出的网址
for a in run.answered:
    pages[a["prompt"]].append({c["url"] for c in a["citations"] or []})
for q, (first, second) in pages.items():
    print(q, "第一次", len(first), "个网页，第二次", len(second), "个，相同", len(first & second), "个")
for name in run.recommendations()[:6]:          # Gemini 推荐了谁
    print(name["name"], name["count"], "条回答推荐")
