# 豆包网页版可以批量拿到回答和搜索词吗？

用 AskCrawl 的 `doubao.web_signed_out`，给它一组问题，返回未登录网页的回答、搜索词和来源，每条 `$0.00625`。想确认哪一页被正文引用，选 `doubao.web`，每条 `$0.0191`。两种都不用交出自己的豆包账号，没采到不收费。拒答和无回答按所选档位计费，见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-web-batch#topup)。

要给 180 道题各跑 3 次，用未登录网页，一张表一条命令。180 题 × 3 次是 540 条，自动分两单，合计 `$3.375`，需充值（`$10` 起，充值余额不过期）。

## 一条命令跑完

题存成 `题.csv`，编码选 UTF-8，第一行写 `题`，下面一行一道。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"
askcrawl batch 题.csv --engines doubao.web_signed_out --samples 3
```

这一步只免费报价。2026 年 12 月 29 日用 180 道公开测试题实际报出来：

```text
一共 540 条回答（180 道题 × 1 个平台），分 2 单，整批最多 $3.375。
只报价，没有提交，没有收费。要跑就加上 --max-spend 3.375
```

加上 `--max-spend 3.375` 再运行就开始采。断了再运行同一条命令，接着跑，不重复收费。没采到的自动补一次。跑完得到一个文件夹：`answers.csv` 每条回答一行，`sources.csv` 每个来源一行，`searches.csv` 是豆包自己搜的词，`missing.csv` 是没采到的。下周用 `askcrawl again 文件夹` 原样再来一轮并对比。

## 先读一条样例，不用注册

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)
demo = "00000000-0000-4000-8000-0000000de300"
a = next(x for x in client.answers(demo) if x["engine"] == "doubao.web_signed_out")
print(a["prompt"], len(a["search_queries"] or []), len(a["citations"] or []))
```

```text
中小企业用什么CRM系统好？ 4 22
```

演示题“中小企业用什么CRM系统好？”有 4 个检索词、22 条来源。2026 年 12 月 28 日读取这份记录时，22 条的 `cited` 都是空值。导出时把它们放到“列出，是否引用未知”一列。搜索词为空也保留原样，别拿用户问题填进去。演示读取日和采集日分开记。

## 从自己的网页脚本换过来

| 要处理的事 | 自己维护脚本 | 用 AskCrawl |
|---|---|---|
| 入口和会话 | 固定浏览器登录状态 | 未登录用 `doubao.web_signed_out` |
| 一题三份回答 | 自己记录会话与轮次 | `samples=3`，存好每条的 `sample` |
| 网页改版 | 更新提取和等待逻辑 | AskCrawl 维护采集，按字段取值 |
| 断了、漏了 | 自己记哪条跑过 | 再运行同一条命令，接着跑，不重复收费 |
| 费用 | 按机器、请求、维护另计 | 未登录网页三份合计 `$0.01875` |

想知道哪一页被正文引用，或者要按省提问，把平台换成 `doubao.web`。截图与深度思考另计，确认需要再开。

[多个客户怎么采](monitor-many-clients.md) · [检索词](ai-search-queries.md) · [豆包 App](doubao-app-answers.md)

2026-12-28 核对了[未登录网页版](https://www.askcrawl.com/zh/engines/doubao-web-signed-out/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-web-batch)和[网页引用版](https://www.askcrawl.com/zh/engines/doubao-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-web-batch)的基础单价。
