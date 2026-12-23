# DeepSeek API: answers and sources as JSON (`deepseek.api`)

AskCrawl asks your question on DeepSeek API and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0064 per answer, $6.40 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "deepseek.api", max_price="0.02", idempotency_key="deepseek-api-1")
answer = next(a for a in run if a["engine"] == "deepseek.api")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "deepseek.api",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "针对小户型空间紧凑、家具腿多、杂物零散的特点，选购扫地机器人时**机身体积和基站占地**往往比极致吸力更关键。综合目前市面上的产品，**科沃斯地宝 mini** 是针对性很强的选择；如果看重静音与稳定性，**石头 G20** 也值得考虑。\n\n### 🥇 首选：科沃斯地宝 mini（专为小户型/窄缝设计）\n这款机器在尺寸…",
  "citations": [
    {
      "url": "https://jd.zol.com.cn/1263/12636405_all.html#p12636405_param",
      "title": "科沃斯mini扫拖机器人蓝色款",
      "site_name": "中关村在线",
      "cited": true
    },
    {
      "url": "https://jd.zol.com.cn/1263/12631212.html",
      "title": "蓝色款科沃斯地宝mini扫地机器人超值特惠",
      "site_name": "中关村在线",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年适合小户型的扫地机器人推荐"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `search_steps` | What each search asked and which pages it returned | Compare what was found with what was cited |

## Price and time

- $0.0064 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 31 answers here.
- How long it takes: half within 6 s, 90% within 9 s.

## Options

- **Region**: 2 verified locations.

## Good for

- See what the AI searched, found and cited in each round

## Same company, other surfaces

- [DeepSeek Web](deepseek.web.md): website, $0.0191 per answer.
- [DeepSeek App](deepseek.app.md): mobile app, $0.0221 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
