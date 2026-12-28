# Perplexity 的回答和来源怎么批量采集？

用 AskCrawl 的 `perplexity.web`：给一组问题，它在 Perplexity 网页里逐题提问，返回回答原文、来源和引用标记（true 明确引用，false 只列出处，null 未知）和 Perplexity 搜过的词。每条 `$0.0032`（约 ¥0.021），1,000 条 `$3.20`，不用 Perplexity 账号。

## 跑起来

**4 题 × 2 次，合计最高 `$0.0256`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。试用每条含附加项最多 `$0.03`。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-perplexity-answers-and-sources#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-perplexity-answers-and-sources
```

```python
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
```

输出示例。费用按下列条数和 2026-12-27 基础单价估算。自己运行时，程序显示接口返回的金额。

```text
8 条回答， 80 个来源，用进回答 27 个，预计费用 $0.0256
4 cloud.tencent.com
2 github.com
2 mostlogin.com
2 shopify.com
2 adspower.net
2 ekomspace.com
```

`perplexity.csv` 一行一个来源，按“用进回答”筛出 `True`，可查看正文明确引用的网页。无法判断的单列。

## 为什么按“出现在几条回答里”数

每条回答 Perplexity 都列 10 个来源，80 个里用进正文的是 27 个，约三分之一。同一个网站在一条回答里可能出现几次，按来源条数排，会把它数重。上面的代码先在每条回答里去重，再数网站出现在几条回答里。

这组样例中，出现次数最多的网站也只覆盖了 8 条回答中的 4 条。先按题查看来源，再比较网站覆盖了多少条回答。

## 题多的时候

以下费用都超出试用余额，需先充值（`$10` 起，充值余额不过期）。按每单的实际参数报价，确认后再设 `max_price`。

| 要跑多少 | 花费 |
|--:|--:|
| 100 道题，各问 1 次 | `$0.32`（约 ¥2.1） |
| 100 道题，各问 3 次 | `$0.96`（约 ¥6.4） |
| 1,000 条 | `$3.20`（约 ¥21） |

一次最多 100 道题、500 条回答，再多就分批，每批换一个 `idempotency_key`。脚本断了原样再跑，已经采到的不重复收费。

## Perplexity 网页和 Sonar 的引用次数能合并吗？

想知道用户在 Perplexity 网页上看到什么，采 `perplexity.web`。自己的产品接的是 Perplexity 的 Sonar 接口，想看它怎么答，采 `perplexity.api`，每条 `$0.0092`。官方接口列出来源，用没用上记未知。两边的回答分开存。

相关：[Perplexity 网页](../platforms/perplexity.web.md) · [Perplexity 官方接口](../platforms/perplexity.api.md) · [国内国外平台一起看](one-api-chatgpt-doubao-deepseek.md)
