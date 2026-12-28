# 怎么用代码批量拿到豆包 App 的真实回答和引用来源？

用 AskCrawl 的 `doubao.app`：给它问题，返回豆包 App 里用户看到的回答原文、引用来源、AI 搜过的词和商品卡（JSON 或 CSV）。提问在真机 App 里进行，不用登录你自己的豆包账号，每条 `$0.0191`（约 ¥0.128），没采到不收费。元宝 App、千问 App 可以同批采集。看商品卡查 `products`，查千问的引用标记用[可截图网页](qwen-answers.md)。

## 跑起来

**1 题 × 3 个 App，各问一次，合计最高 `$0.0573`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。试用每条含附加项最多 `$0.03`。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-app-answers#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # 在 https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-app-answers 建，先看已到账余额
```

```python
from askcrawl import AskCrawl

client = AskCrawl()  # 读环境变量 ASKCRAWL_API_KEY
job = dict(prompts=["300 元以内的机械键盘推荐"],
           engines=["doubao.app", "yuanbao.app", "qwen.app"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0573" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0573", idempotency_key="docs-app-answers-1")
for a in run.answered:
    print("==", a["engine"], a["evidence"]["captured_at"])
    print(a["text"][:120].replace("\n", " "))
    print("来源", len(a["citations"] or []), "条，用进回答的", sum(c.get("cited") is True for c in a["citations"] or []), "条")
    print("搜索词", a["search_queries"])
run.to_csv("answers.csv")
print("一共", len(run), "条，花费 $" + run.charged)
```

2026-12-23 的输出节选，保留当次回答和费用，略去商品卡行。卡片字段和价格请用[公开原始记录](app-product-cards.md)单独核对，最终结算以账单为准。

```text
== doubao.app 2026-12-23T12:14:01.000Z
先给结论：300元内优先选**三模无线+热插拔+Gasket麻将音**，分3档给你挑好，全部在预算内。  ### 一、轴体怎么选（新手必看） - **红轴/线性轴**：直上直下，游戏+打字两不误，首选 - **茶轴**：轻微段落感，打字手感
来源 10 条，用进回答的 0 条
搜索词 ['300元以内机械键盘推荐', '300元机械键盘选购指南', '机械键盘 300元以内', '300元内机械键盘直播', '凌豹K98Pro', '前行者X87S', '迈从G87', 'RK R87']
== yuanbao.app 2026-12-23T12:14:19.000Z
300元内先按**是否需要数字区**分：常做表格选98配列三模；桌面紧凑、多设备切换选87配列三模；只求便宜稳定选104键有线。  ## 一、需要数字区，又想无线、可换轴  ### 1. VGN V98Pro V4 奶牛轴（数字录入首选） 
来源 31 条，用进回答的 10 条
搜索词 None
== qwen.app 2026-12-23T12:15:03.000Z
我来帮你挑几款300元内值得入手的机械键盘。  300 元内是机械键盘的"甜点价位"——三模、热插拔、Gasket 结构这些客制化配置都能拿下，挑对了体验不输五六百的。先说怎么挑： 轴体定手感：打字多选线性轴（红轴/麻将轴），声音闷、不吵人
来源 0 条，用进回答的 0 条
搜索词 None
一共 3 条，花费 $0.0573
```

三个 App 给的东西不一样：豆包 App 列了 10 条来源、8 个搜索词和商品卡；元宝 App 列了 31 条来源，10 条用进了回答；千问 App 这一题给了商品卡。这里的 0 只表示没有明确标记的记录，不能据此说千问没引用网页。

## 批量跑

把问题列表传给 `ask_many` 的 `prompts` 参数，一次最多 100 题、500 条回答。它自己提交、等待，把没采到的再补一次。脚本断了，用同一个 `idempotency_key` 再跑，拿回的是同一批，不会重复收费。

上面代码问三个 App，一题各问一次是 3 条，共 `$0.0573`。下表按基础版、不加图计算。只问豆包就把端列表改成 `["doubao.app"]`。

| 每个端的题数和次数 | 只问豆包 App | 豆包、元宝、千问 App 一起问 |
|---|---:|---:|
| 10 题各 1 次 | 10 条，`$0.191`（约 ¥1.3） | 30 条，`$0.573` |
| 100 题各 3 次 | 300 条，`$5.73`（约 ¥38） | 900 条，`$17.19`，至少 2 单 |
| 100 题各 1 次，每周一轮，按 4 轮计 | 400 条，`$7.64`（约 ¥51） | 1,200 条，`$22.92`，每周一单 |

改题数、端或次数后，用相同参数重新报价。确认费用后，每单另取一个 `idempotency_key`，`price !=` 右边的金额和 `max_price` 都填这单的完整报价。10 题只问豆包一次填 `"0.191"`，问三个 App 填 `"0.573"`。900 条可拆两单，每单 50 题、450 条、`$8.595`。每周问三个 App 则每轮 `$5.73`。试用余额 `$0.20`、同时未结最多 100 条，表中只问豆包 App 的 10 题方案需要至少 `$0.191` 可用余额。若先用试用余额跑完上面的三端示例并扣足 `$0.0573`，就只剩 `$0.1427`，不够再问这 10 题。试用额度已到账且未使用时，单端 10 题可以直接试。表内其他组合需先充值（`$10` 起，充值余额不过期）。

## 要看清的三件事

- **列出来源不等于用进回答。** `cited` 是 `true` 的才用进了正文，`false` 只列出处，`null` 或缺失表示未知。算引用只数 `true` 的。
- **商品价格照 App 原样给。** 豆包 App 里打码显示的价格，返回的也是 `1??`。
- **同一题要多问几次。** 三个 App 各问 5 次，15 条需 `$0.2865`，先充值。改 `samples=5` 后重新报价，确认后用新请求编号和对应的 `max_price`。

## 官方接口、网页和 App 怎么选

[同题六条公开回答](doubao-app-vs-web.md)可以复算两端的提及和推荐。要看用户在手机上看到什么，采 `doubao.app`；要看网页，采 [`doubao.web`](../platforms/doubao.web.md) 或更便宜的 [`doubao.web_signed_out`](../platforms/doubao.web_signed_out.md)。火山方舟的官方接口给的是模型对一次调用的回答，适合接进自己的产品。

相关：[豆包 App 入口说明](../platforms/doubao.app.md) · [数竞品被推荐几次](count-competitor-recommendations.md) · [核对回答和留图](verify-ai-answers.md)
