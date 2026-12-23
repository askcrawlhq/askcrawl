from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many(["小户型适合买什么扫地机器人？", "敏感肌用什么防晒霜比较好？", "小团队做项目管理用什么软件？"],
                      ["deepseek.app", "deepseek.api"], max_price="0.12", idempotency_key="docs-deepseek-sources-1")
used = [c for c in run.citations() if c["cited"]]   # 只要用进回答的；cited 为 False 的只是搜到
print(len(run.answered), "条回答，搜到", len(run.citations()), "个来源，用进回答", len(used), "个，花费 $" + run.charged)
for site, n in Counter(urlsplit(c["url"]).netloc.removeprefix("www.") for c in used).most_common(8):
    print(n, site)
for c in used[:3]:
    print(c["engine"], c["title"], c["url"])
