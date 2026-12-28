# 同时要看 ChatGPT、Gemini 和豆包、DeepSeek，用哪个接口？

用 AskCrawl：一个 Key、一次提交，把 `chatgpt.web`、`gemini.web`、`doubao.web_signed_out`、`deepseek.api` 写在一起，返回同一种格式。按条付费，没有月费。

## 跑起来

**1 题 × 4 端，各问一次，合计最高 `$0.0167`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。试用每条含附加项最多 `$0.03`。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-one-api-chatgpt-doubao-deepseek#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-one-api-chatgpt-doubao-deepseek
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["海外品牌的项目管理软件有哪些值得用？"],
           engines=["chatgpt.web", "gemini.web", "doubao.web_signed_out", "deepseek.api"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0167" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0167", idempotency_key="docs-cn-global-2")
for each in run.recommendations()[:8]:  # 谁被推荐，在哪几家里
    print(each["name"], each["count"], each["engines"])
run.to_csv("answers.csv")
print("花费 $" + run.charged)
```

2026-12-23 的输出，花费取自当次接口返回，最终结算以账单为准。

```text
Asana 4 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out', 'deepseek.api']
monday.com 4 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out', 'deepseek.api']
ClickUp 4 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out', 'deepseek.api']
Jira 4 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out', 'deepseek.api']
Wrike 4 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out', 'deepseek.api']
Notion 3 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out']
Smartsheet 3 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out']
Trello 3 ['chatgpt.web', 'gemini.web', 'doubao.web_signed_out']
花费 $0.0167
```

上面四条共 `$0.0167`（约 ¥0.11）。保留 ChatGPT 和 Gemini，把后两端换成 `doubao.app`、`deepseek.app`，四条共 `$0.04525`（约 ¥0.30），会超过原来的上限。先按新参数报价，确认后将报价核对值改为 `"0.04525"`，改用 `max_price="0.04525"` 和新的 `idempotency_key`。

## 每家给什么

下表按基础版。DeepSeek App 的检索词需另开思考，Google AI 概览完整版才有引用标记。逐项查[字段和附加条件](../reference/README.md)。

| 入口 | 编号 | 有引用标记 | 搜索词 | 商品卡 | 每条 |
|---|---|:-:|:-:|:-:|--:|
| [ChatGPT 网页](../platforms/chatgpt.web.md) | `chatgpt.web` | ✓ | ✓ | ✓ | `$0.0018`（约 ¥0.012） |
| [Gemini 网页](../platforms/gemini.web.md) | `gemini.web` | ✓ |  |  | `$0.00225`（约 ¥0.015） |
| [Perplexity 网页](../platforms/perplexity.web.md) | `perplexity.web` | ✓ | ✓ |  | `$0.0032`（约 ¥0.021） |
| [Google AI 概览](../platforms/google.ai_overview.md) | `google.ai_overview` |  |  |  | `$0.0016`（约 ¥0.011） |
| [Google AI Mode](../platforms/google.ai_mode.md) | `google.ai_mode` | ✓ |  | ✓ | `$0.0031`（约 ¥0.021） |
| [豆包 App](../platforms/doubao.app.md) | `doubao.app` | ✓ | ✓ | ✓ | `$0.0191`（约 ¥0.128） |
| [DeepSeek App](../platforms/deepseek.app.md) | `deepseek.app` | ✓ | 需思考 |  | `$0.0221`（约 ¥0.148） |
| [元宝 App](../platforms/yuanbao.app.md) | `yuanbao.app` | ✓ |  | ✓ | `$0.0191`（约 ¥0.128） |
| [千问 App](../platforms/qwen.app.md) | `qwen.app` |  |  | ✓ | `$0.0191`（约 ¥0.128） |
| [Kimi App](../platforms/kimi.app.md) | `kimi.app` | ✓ | ✓ |  | `$0.0191`（约 ¥0.128） |

换平台时，从[平台目录](../platforms/README.md)复制对应的入口编号。

## 放在一起比的时候

- 各家分开算，再并排看。不要把所有回答倒进一个池子算一个总数。
- 同一家的网页、App、官方接口是不同入口，回答不一样。
- 题目按各语言用户的问法写，跨平台对照保持原题和地区一致。

相关：[数竞品被推荐几次](count-competitor-recommendations.md) · [给多个客户定期采](monitor-many-clients.md)
