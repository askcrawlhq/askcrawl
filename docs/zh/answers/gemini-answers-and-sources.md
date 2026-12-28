# 有没有采集 Gemini 回答和引用来源的接口？

有。AskCrawl 的 `gemini.web`：给一组问题，它在 Gemini 网页里提问，返回回答原文和引用来源的网址，还能接着统计 Gemini 推荐了哪些牌子。每条 `$0.00225`（约 ¥0.015），1,000 条 `$2.25`，不用 Google 账号。

## 跑起来

**4 题 × 2 次，合计最高 `$0.018`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。试用每条含附加项最多 `$0.03`。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-gemini-answers-and-sources#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-gemini-answers-and-sources
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
questions = ["美国人买家用咖啡机看重什么？", "便携投影仪哪个牌子好？", "独立站怎么选收款方式？", "亚马逊新手卖什么品类好？"]
job = dict(prompts=questions,
           engines=["gemini.web"], samples=2)
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.018" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.018", retry_failed=0, idempotency_key="docs-gemini-zh-1")
print(len(run.answered), "条回答，", len(run.citations()), "个来源，花费 $" + run.charged)
for q in questions:
    answers = [a for a in run.answered if a["prompt"] == q]
    pages = [{c["url"] for c in a["citations"]} for a in answers if a["citations"] is not None]
    if len(answers) != 2 or len(pages) != 2:
        print(q, "实得", len(answers), "条回答，无法比较。需要两条回答且都有来源清单。")
        if pages:
            print("已有清单列出", len(pages[0]), "个网页")
        continue
    first, second = pages
    print(q, "第一次", len(first), "个网页，第二次", len(second), "个，相同", len(first & second), "个")
for name in run.recommendations()[:6]:          # Gemini 推荐了谁
    print(name["name"], name["count"], "条回答推荐")
```

输出示例。费用按下列条数和 2026-12-27 基础单价估算。自己运行时，程序显示接口返回的金额。

```text
8 条回答， 39 个来源，预计费用 $0.018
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

示例中每题有两条回答。投影仪那题，两次列出的网页只有 2 个相同，可极米、坚果、当贝、明基、爱普生、小米两次都被推荐。**在这个示例里，来源换得快，推荐的牌子稳得多。**

- 看推荐了谁：每题问 3 次只作初筛。即使 3 次都出现，也只能报这批的 3/3。要估长期出现率，固定题面和地区，跨时段复查并列出有效回答数和区间。
- 看引用了哪些网页：按题合并多次回答的来源，按网址去重，单列 `cited: true` 的网页。记录每轮新增多少，再决定是否补采。

改 `samples` 后重新核对报价和上限。100 道题各问 3 次，300 条，`$0.675`（约 ¥4.5），超过试用余额和同时未结条数。先充值（`$10` 起，充值余额不过期），按新参数报价，确认后调整 `max_price` 并更换请求编号。

## 和 Gemini 官方接口有什么不同

| | `gemini.web` | Gemini 官方接口 |
|---|---|---|
| 是谁看到的 | 在网页上用 Gemini 的人 | 调接口的程序 |
| 用来做什么 | 看 Gemini 怎么介绍你和对手 | 在自己的产品里生成内容 |
| 推荐的牌子 | `recommendations()` 直接统计，不另收费 | 自己从正文里识别 |

## 换地区问

加 `country="US"` 就是在美国问，做出海的按目标市场各问一遍。验证过 207 个地区。

相关：[Gemini 网页](../platforms/gemini.web.md) · [Google AI Mode](../platforms/google.ai_mode.md) · [国内国外平台一起看](one-api-chatgpt-doubao-deepseek.md)
