# 同时要看 ChatGPT、Gemini 和豆包、DeepSeek，用哪个接口？

用 AskCrawl：一个 Key、一次提交，把 `chatgpt.web`、`gemini.web`、`doubao.web_signed_out`、`deepseek.api` 写在一起，返回同一种格式。国内国外一共 46 个入口，按条付费，没有月费。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("海外品牌的项目管理软件有哪些值得用？", ["chatgpt.web", "gemini.web", "doubao.web_signed_out", "deepseek.api"],
                      max_price="0.04", idempotency_key="docs-cn-global-2")
for each in run.recommendations()[:8]:  # 谁被推荐，在哪几家里
    print(each["name"], each["count"], each["engines"])
run.to_csv("answers.csv")
print("花费 $" + run.charged)
```

2026-12-23 实跑的输出：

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

一轮四条约 $0.017（约 ¥0.11）。要手机 App 里的回答，换成 `doubao.app`、`deepseek.app`，四条约 $0.045（约 ¥0.30）。

## 每家给什么

| 入口 | 编号 | 来源标用没用 | 搜索词 | 商品卡 | 每条 |
|---|---|:-:|:-:|:-:|--:|
| [ChatGPT 网页](../platforms/chatgpt.web.md) | `chatgpt.web` | ✓ | ✓ | ✓ | $0.0018（约 ¥0.012） |
| [Gemini 网页](../platforms/gemini.web.md) | `gemini.web` | ✓ |  |  | $0.00225（约 ¥0.015） |
| [Perplexity 网页](../platforms/perplexity.web.md) | `perplexity.web` | ✓ | ✓ |  | $0.0032（约 ¥0.021） |
| [Google AI 概览](../platforms/google.ai_overview.md) | `google.ai_overview` |  |  |  | $0.0016（约 ¥0.011） |
| [Google AI Mode](../platforms/google.ai_mode.md) | `google.ai_mode` | ✓ |  | ✓ | $0.0031（约 ¥0.021） |
| [豆包 App](../platforms/doubao.app.md) | `doubao.app` | ✓ | ✓ | ✓ | $0.0191（约 ¥0.128） |
| [DeepSeek App](../platforms/deepseek.app.md) | `deepseek.app` | ✓ | ✓ |  | $0.0221（约 ¥0.148） |
| [元宝 App](../platforms/yuanbao.app.md) | `yuanbao.app` | ✓ |  | ✓ | $0.0191（约 ¥0.128） |
| [千问 App](../platforms/qwen.app.md) | `qwen.app` |  |  | ✓ | $0.0191（约 ¥0.128） |
| [Kimi App](../platforms/kimi.app.md) | `kimi.app` | ✓ | ✓ |  | $0.0191（约 ¥0.128） |

全部入口见[平台目录](../platforms/README.md)。

## 放在一起比的时候

- 各家分开算，再并排看。不要把所有回答倒进一个池子算一个总数。
- 同一家的网页、App、官方接口是不同入口，回答不一样。
- 题目按各语言用户的问法写，中文题问国内平台，英文题问海外平台。

相关：[数竞品被推荐几次](count-competitor-recommendations.md) · [给多个客户定期采](monitor-many-clients.md)
