# How can I get Doubao, DeepSeek and Qwen answers from outside China?

Use AskCrawl: it asks your question inside the Chinese apps and websites and sends you the answers and sources as JSON. You don't need a Chinese phone number, a VPN or an account with any of them. The Doubao app is `doubao.app` at $0.0191 per answer, the DeepSeek app `deepseek.app` at $0.0221, and the Qwen website `qwen.web` at $0.00625.

## Run it

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("海外品牌的项目管理软件有哪些值得用？", ["doubao.app", "deepseek.app", "qwen.web"],
                      max_price="0.10", idempotency_key="docs-china-ai-1")
for a in run.answered:
    print(a["engine"], len(a["text"]), "characters,", len(a["citations"] or []), "sources")
for each in run.recommendations()[:8]:
    print(each["name"], each["count"], each["engines"])
print("cost $" + run.charged)
```

The question means "Which project management tools from foreign brands are worth using?" Output on December 23, 2026:

```text
doubao.app 1842 characters, 11 sources
deepseek.app 1449 characters, 13 sources
qwen.web 1744 characters, 14 sources
Jira 3 ['doubao.app', 'deepseek.app', 'qwen.web']
Asana 3 ['doubao.app', 'deepseek.app', 'qwen.web']
monday.com 3 ['doubao.app', 'deepseek.app', 'qwen.web']
ClickUp 3 ['doubao.app', 'deepseek.app', 'qwen.web']
Wrike 3 ['doubao.app', 'deepseek.app', 'qwen.web']
Smartsheet 3 ['doubao.app', 'deepseek.app', 'qwen.web']
Zoho 3 ['doubao.app', 'deepseek.app', 'qwen.web']
Trello 2 ['doubao.app', 'qwen.web']
cost $0.04745
```

## Ask in Chinese

Chinese customers ask in Chinese, so write the prompts that way and give `visibility()` both spellings of your brand: `brand="HubSpot", aliases=["集客"]`. Leave your brand out of the question, or every answer will mention it.

## Which platforms to cover

| Platform | Engine ID | Per answer |
|---|---|--:|
| [Doubao app](../platforms/doubao.app.md) | `doubao.app` | $0.0191 |
| [Doubao website, signed out](../platforms/doubao.web_signed_out.md) | `doubao.web_signed_out` | $0.00625 |
| [DeepSeek app](../platforms/deepseek.app.md) | `deepseek.app` | $0.0221 |
| [DeepSeek official API](../platforms/deepseek.api.md) | `deepseek.api` | $0.0064 |
| [Tencent Yuanbao app](../platforms/yuanbao.app.md) | `yuanbao.app` | $0.0191 |
| [Qwen website](../platforms/qwen.web.md) | `qwen.web` | $0.00625 |
| [Qwen app](../platforms/qwen.app.md) | `qwen.app` | $0.0191 |
| [Kimi website](../platforms/kimi.web.md) | `kimi.web` | $0.0191 |
| [ERNIE (Wenxin) website](../platforms/ernie.web.md) | `ernie.web` | $0.0021 |
| [Baidu AI Search](../platforms/baidu.ai_search.md) | `baidu.ai_search` | $0.00625 |

Doubao, DeepSeek, Yuanbao, Qwen, Kimi and ERNIE are available as mobile apps too. Add `screenshot=True` there and you also get the platform's own share link, which you can open to check the answer.

More: [All platforms](../platforms/README.md) · [Track brand mentions](track-brand-mentions.md)
