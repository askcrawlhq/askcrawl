# How can I get Doubao, DeepSeek and Qwen answers from outside China?

Use AskCrawl: it asks your question inside the Chinese apps and websites and sends you the answers and sources as JSON. You don't need a Chinese phone number, a VPN or an account with any of them. The Doubao app is `doubao.app` at `$0.0191` per answer, the DeepSeek app `deepseek.app` at `$0.0221`, and the Qwen website `qwen.web` at `$0.00625`.

## Run it

**Maximum for 1 prompt on each of 3 engines is `$0.04745`.** Check your balance and the free quote. Type `yes` to submit. A changed total stops the script. Failed collections are free. Refusals and no-answer results are billed. Each answer including add-ons must stay within the [trial limit](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-doubao-deepseek-qwen-from-abroad#topup) of `$0.03` when using trial credit.

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-doubao-deepseek-qwen-from-abroad
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["海外品牌的项目管理软件有哪些值得用？"],
           engines=["doubao.app", "deepseek.app", "qwen.web"])
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.04745" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.04745", idempotency_key="docs-china-ai-1")
for a in run.answered:
    print(a["engine"], len(a["text"]), "characters,", len(a["citations"] or []), "sources")
for each in run.recommendations()[:8]:
    print(each["name"], each["count"], each["engines"])
print("cost $" + run.charged)
```

The question means "Which project management tools from foreign brands are worth using?" Output from December 23, 2026. Costs shown come from the API response. See your statement for final charges.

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
| [Doubao app](../platforms/doubao.app.md) | `doubao.app` | `$0.0191` |
| [Doubao website, signed out](../platforms/doubao.web_signed_out.md) | `doubao.web_signed_out` | `$0.00625` |
| [DeepSeek app](../platforms/deepseek.app.md) | `deepseek.app` | `$0.0221` |
| [DeepSeek official API](../platforms/deepseek.api.md) | `deepseek.api` | `$0.0064` |
| [Tencent Yuanbao app](../platforms/yuanbao.app.md) | `yuanbao.app` | `$0.0191` |
| [Qwen website](../platforms/qwen.web.md) | `qwen.web` | `$0.00625` |
| [Qwen app](../platforms/qwen.app.md) | `qwen.app` | `$0.0191` |
| [Kimi website](../platforms/kimi.web.md) | `kimi.web` | `$0.0191` |
| [ERNIE (Wenxin) website](../platforms/ernie.web_screenshot.md) | `ernie.web_screenshot` | `$0.0191` |
| [Baidu AI Search](../platforms/baidu.ai_search.md) | `baidu.ai_search` | `$0.00625` |

Doubao, DeepSeek, Yuanbao, Qwen, Kimi and ERNIE are available as mobile apps too. Request `screenshot=True` for an image. Check [share link availability](../reference/README.md#screenshots-and-platform-links) separately. Yuanbao provides its official share image. DeepSeek provides a screenshot of the official share page opened on the phone. On these six apps, each captured image adds `$0.0191`. With only this add-on, the maximum is `$0.0382` for Doubao or Yuanbao and `$0.0412` for DeepSeek. These exceed the `$0.03` trial limit per answer. Top up first. The minimum top-up is `$10`. Paid credit never expires.

For a Qwen web screenshot or explicit citation flags, use [qwen.web_screenshot](../platforms/qwen.web_screenshot.md). The example uses `qwen.web`, which lists sources with unknown usage. For three app images, switch to `qwen.app` alongside Doubao and DeepSeek apps. Quote the new inputs first. If you agree to the `$0.1176` maximum, update the quote check to `"0.1176"` and use `max_price="0.1176"` and a fresh request ID.

More: [All platforms](../platforms/README.md) · [Track brand mentions](track-brand-mentions.md)
