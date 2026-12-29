# Metaso website answers API (`metaso.web`)

AskCrawl asks your question on the Metaso website and returns the full answer text as JSON. Citation flags · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0634` per answer, `$63.40` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "metaso.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "metaso.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "我来帮您搜索适合小户型的扫地机器人推荐。让我先搜索相关信息。\n\n根据搜索结果，我为您整理了适合小户型扫地机器人的推荐。以下信息基于多份产品推荐与评测。\n\n## 小户型扫地机器人推荐\n\n我找到了几款专门为小户型设计的机型，按定位梳理如下：\n\n### 🥇 首推：科沃斯地宝 mini\n这是多份2025年度评测一致推荐的\"年度…",
  "citations": [
    {
      "position": 1,
      "url": "http://k.sina.com.cn/article_1747383115_6826f34b02002uw0c.html",
      "title": "2025年度推荐产品：年度小户型全能扫地机器人科沃斯地宝 mini",
      "site_name": "sina",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://view.inews.qq.com/a/20251212A0705K00",
      "title": "2025年度推荐产品",
      "site_name": "tencent_news",
      "cited": true
    }
  ],
  "search_queries": [
    "适合小户型的扫地机器人推荐2025"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `search_steps` | What each search asked and which pages it returned | Compare what was found with what was cited |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0634` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. The basic price exceeds this limit. Top up before asking your own questions.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 19 s, 90% within 35 s.

## Options

- Read the platform link in `evidence.share_url`.
- **Thinking mode**: `thinking=True`, free.

## Good for

- See the pages each search returned

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/metaso-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-metaso.web) · 2026-12-28 · [中文](../../zh/platforms/metaso.web.md)
