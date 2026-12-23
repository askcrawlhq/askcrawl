# Quark AI Search answers API (`quark.search`)

AskCrawl asks your question on Quark AI Search and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("扁平足适合穿什么跑步鞋？", "quark.search", max_price="0.04", idempotency_key="quark-search-1")
answer = next(a for a in run if a["engine"] == "quark.search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 17 sources shown:

```json
{
  "engine": "quark.search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "<k1>扁平足跑步时，足部容易过度向内翻转（过度内旋），因此适合选择**以支撑和稳定为核心**的跑鞋，而非一味追求柔软缓震的鞋款。</k1>\n\n[(image_text_list_1)]\n\n以下是为扁平足选择跑步鞋的具体建议和推荐方向：\n\n### 核心选购要点\n\n*   **强支撑与稳定性**：这是首要考虑因素。应选择…",
  "citations": [
    {
      "url": "https://jbk.39.net/bpz/230916/i6ff65t.html",
      "title": "扁平足适合穿什么跑鞋？选错鞋可能加重足部不适_扁平足_39疾病百科",
      "site_name": "39健康网",
      "cited": true
    },
    {
      "url": "https://m.39.net/disease/a_a8g00jk.html",
      "title": "扁平足的跑步鞋怎么选？避开这些误区_扁平足_手机39疾病百科网",
      "site_name": "39健康网",
      "cited": true
    }
  ],
  "search_queries": [
    "扁平足适合穿的跑步鞋",
    "扁平足跑步鞋推荐"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `images` | Images in the answer and the pages they come from | See which images are used |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 81 s, 90% within about 3 min.

## Options

- **Region**: 31 verified locations.
- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- See cited sources

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, $0.00625 per answer.
- [Qwen Web (with screenshots)](qwen.web_screenshot.md): website, $0.0191 per answer.
- [Quark Chat](quark.chat.md): website, $0.0191 per answer.
- [Qwen App](qwen.app.md): mobile app, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
