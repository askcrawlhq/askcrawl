# 有没有采集 Gemini 回答和引用来源的接口？

有。AskCrawl 的 `gemini.web`：给一组问题，它在 Gemini 网页里提问，返回回答原文和引用来源的网址，还能接着统计 Gemini 推荐了哪些牌子。每条 $0.00225（约 ¥0.015），1,000 条 $2.25，不用 Google 账号。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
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
```

2026-12-26 实跑的输出：

```text
8 条回答， 39 个来源，花费 $0.018
美国人买家用咖啡机看重什么？ 第一次 9 个网页，第二次 6 个，相同 4 个
便携投影仪哪个牌子好？ 第一次 7 个网页，第二次 4 个，相同 2 个
独立站怎么选收款方式？ 第一次 3 个网页，第二次 5 个，相同 0 个
亚马逊新手卖什么品类好？ 第一次 2 个网页，第二次 3 个，相同 1 个
极米 2 条回答推荐
坚果 2 条回答推荐
当贝 2 条回答推荐
明基 2 条回答推荐
爱普生 2 条回答推荐
小米 2 条回答推荐
```

## 同一道题要问几次

上面每题问了两次。投影仪那题，两次列出的网页只有 2 个相同，可极米、坚果、当贝、明基、爱普生、小米两次都被推荐。**在这批题里，来源换得快，推荐的牌子稳得多。**

- 看推荐了谁：每题问 3 次，够看出谁次次都在。
- 看引用了哪些网页：每题问 5 次以上再合并，只问一次会漏掉不少。

问几次改 `samples`。100 道题各问 3 次，300 条，$0.675（约 ¥4.5）。

## 和 Gemini 官方接口有什么不同

| | `gemini.web` | Gemini 官方接口 |
|---|---|---|
| 是谁看到的 | 在网页上用 Gemini 的人 | 调接口的程序 |
| 用来做什么 | 看 Gemini 怎么介绍你和对手 | 在自己的产品里生成内容 |
| 推荐的牌子 | `recommendations()` 直接统计，不另收费 | 自己从正文里识别 |

## 换地区问

加 `country="US"` 就是在美国问，做出海的按目标市场各问一遍。验证过 207 个地区。

相关：[Gemini 网页](../platforms/gemini.web.md) · [Google AI Mode](../platforms/google.ai_mode.md) · [国内国外平台一起看](one-api-chatgpt-doubao-deepseek.md)
