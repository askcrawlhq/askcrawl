# Perplexity 的回答和来源怎么批量采集？

用 AskCrawl 的 `perplexity.web`：给一组问题，它在 Perplexity 网页里逐题提问，返回回答原文、引用来源（标出用进回答还是只搜到）和 Perplexity 搜过的词。每条 $0.0032（约 ¥0.021），1,000 条 $3.20，不用 Perplexity 账号。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
import csv
from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
questions = ["跨境电商独立站用什么建站工具好？", "便携储能电源哪个牌子好？", "小团队用什么视频会议软件？", "扫地机器人出口美国要什么认证？"]
run = client.ask_many(questions, "perplexity.web", samples=2, max_price="0.05", idempotency_key="docs-pplx-zh-1")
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
```

2026-12-26 实跑的输出：

```text
8 条回答， 80 个来源，用进回答 27 个，花费 $0.0256
4 cloud.tencent.com
2 github.com
2 mostlogin.com
2 shopify.com
2 adspower.net
2 ekomspace.com
```

`perplexity.csv` 一行一个来源，按“用进回答”筛出 `True`，剩下的就是真正撑起回答的网页。

## 为什么按“出现在几条回答里”数

每条回答 Perplexity 都列 10 个来源，80 个里用进正文的是 27 个，约三分之一。同一个网站在一条回答里可能出现几次，按来源条数排，会把它数重。上面的代码先在每条回答里去重，再数网站出现在几条回答里。

这批题里排第一的网站也只出现在 8 条里的 4 条。所以先按题看各自的来源，再看总排名。

## 题多的时候

| 要跑多少 | 花费 |
|--:|--:|
| 100 道题，各问 1 次 | $0.32（约 ¥2.1） |
| 100 道题，各问 3 次 | $0.96（约 ¥6.4） |
| 1,000 条 | $3.20（约 ¥21） |

一次最多 100 道题、500 条回答，再多就分批，每批换一个 `idempotency_key`。脚本断了原样再跑，已经采到的不重复收费。

## 网页和官方接口选哪个

想知道用户在 Perplexity 网页上看到什么，采 `perplexity.web`。自己的产品接的是 Perplexity 的 Sonar 接口，想看它怎么答，采 `perplexity.api`，每条 $0.0092。两边的回答不一样，分开存。

相关：[Perplexity 网页](../platforms/perplexity.web.md) · [Perplexity 官方接口](../platforms/perplexity.api.md) · [国内国外平台一起看](one-api-chatgpt-doubao-deepseek.md)
