# 豆包网页版可以批量拿到回答和搜索词吗？

用 AskCrawl 的 `doubao.web_signed_out`，给它一组问题，返回未登录网页的回答、搜索词和来源，每条 `$0.00625`。想确认哪一页被正文引用，选 `doubao.web`，每条 `$0.0191`。两种都不用交出自己的豆包账号，没采到不收费。拒答和无回答按所选档位计费，见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-web-batch#topup)。

要给 180 道题各跑 3 次，用未登录网页。每单最多 100 题、500 条回答，先放 100 题，再放 80 题。按 180 道不重复的公开测试题实际报价，两单分别为 300 条、`$1.875` 和 240 条、`$1.50`，超过试用余额与未结条数限制，正式采集需充值（`$10` 起，充值余额不过期），合计 `$3.375`。留一列原题号，第二批的第 1 题对应总表第 101 题。重排题目时靠这个编号合表。

## 读一次样例，再给自己的清单报价

装好 `python3 -m pip install askcrawl==0.4.4`。把公开问题一行一道放进 `questions.txt`，使用公开示例题试跑也可以。保存为 `quote.py`。直接运行只用演示题，执行 `python3 quote.py questions.txt` 才会把文件里的问题送去免费报价。

```python
import sys
from pathlib import Path
from decimal import Decimal
from askcrawl import AskCrawl, DEMO_KEY

ac = AskCrawl(api_key=DEMO_KEY, max_retries=0)
engine = "doubao.web_signed_out"
demo = "00000000-0000-4000-8000-0000000de300"
r = next(x for x in ac.answers(demo) if x["engine"] == engine)
print(r["prompt"], len(r["search_queries"] or []), len(r["citations"] or []))
raw = [r["prompt"]]
if len(sys.argv) == 2:
    raw = Path(sys.argv[1]).read_text(encoding="utf-8-sig").splitlines()
qs = [s.strip() for s in raw if s.strip()]
if not 1 <= len(qs) <= 180:
    raise ValueError("本例接受 1 至 180 道公开问题")
if len(set(qs)) != len(qs):
    raise ValueError("请合并重复问题，重复采集用 samples 设置")
total = Decimal(0)
for start in range(0, len(qs), 100):
    batch = qs[start:start+100]
    q = ac.quote(batch, [engine], samples=3)
    total += Decimal(q["max_charge"])
    print(start+1, start+len(batch), q["answers"], q["max_charge"])
print("合计美元", total, "超过预算" if total > Decimal("3.375") else "预算内")
```

2026-12-28 运行 `python3 quote.py`，第二行依次为起止题号、回答条数、报价上限（美元）。

```text
中小企业用什么CRM系统好？ 4 22
1 1 3 0.01875
合计美元 0.01875 预算内
```

演示题“中小企业用什么CRM系统好？”有 4 个检索词、22 条来源。2026 年 12 月 28 日读取这份记录时，22 条的 `cited` 都是空值。导出时把它们放到“列出，是否引用未知”一列。搜索词为空也保留原样，别拿用户问题填进去。演示读取日和采集日分开记。

## 从自己的网页脚本换过来

| 要处理的事 | 自己维护脚本 | 用 AskCrawl |
|---|---|---|
| 入口和会话 | 固定浏览器登录状态 | 未登录用 `doubao.web_signed_out` |
| 一题三份回答 | 自己记录会话与轮次 | `samples=3`，存好每条的 `sample` |
| 网页改版 | 更新提取和等待逻辑 | AskCrawl 维护采集，按字段取值 |
| 费用 | 按机器、请求、维护另计 | 未登录网页三份合计 `$0.01875` |

正式采集时可以用 `doubao.web` 按省提问，例如 `region="广东"`。截图与深度思考另计，确认需要再开。交正式任务时，用自己的 AskCrawl Key 按单设 `max_price`，每批用不同的 `idempotency_key`。提交中断先查原任务。客户的私有题目别放进演示请求。

给 AI 助手的话可以直接用这句。“按原题号拆成两批，分别给我条数、免费报价和合计，保留空的引用状态，等我确认再提交。”

[分批交付](../reference/README.md) · [检索词](ai-search-queries.md) · [豆包 App](doubao-app-answers.md)

2026-12-28 核对了[未登录网页版](https://www.askcrawl.com/zh/engines/doubao-web-signed-out/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-web-batch)和[网页引用版](https://www.askcrawl.com/zh/engines/doubao-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-web-batch)的基础单价。
