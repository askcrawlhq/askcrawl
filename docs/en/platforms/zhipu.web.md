# Zhipu GLM website answers API (`zhipu.web`)

AskCrawl asks your question on the Zhipu GLM website and returns the full answer text as JSON. Citation flags · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0634` per answer, `$63.40` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "zhipu.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 15 sources shown:

```json
{
  "engine": "zhipu.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "为小户型挑选扫地机器人，核心在于**“钻得进去、放得下、避得开”**，而不是盲目追求参数堆砌。下面我结合你的需求，梳理了关键选购要点和具体机型推荐。\n\n### 🧠 先搞懂小户型的三大核心痛点\n小户型空间紧张，选购逻辑和大户型完全不同。你需要优先考虑以下三点：\n\n1.  **机身高度是“生死线”**：这决定了机器人能否钻…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.sina.cn/gc/article/nixxqms4474780.html",
      "title": "扫地机器人什么牌子最好最实用?四大品牌6大系列实测2026补贴攻略FAQ",
      "site_name": "sina",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://www.sina.cn/gc/article/niyyeut2174614.html",
      "title": "科沃斯X系列扫地机小户型和石头比哪个更值?3个维度实测FAQ",
      "site_name": "sina",
      "cited": true
    }
  ],
  "search_queries": [
    "\"小户型\" 扫地机器人 推荐 2025 2026",
    "超薄 扫地机器人 家具底部",
    "扫地机器人 评测 \"小户型\""
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `search_steps` | What each search asked and which pages it returned | Compare what was found with what was cited |
| `reasoning` | The reasoning the platform displays | See how the AI compares brands |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0634` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. The basic price exceeds this limit. Top up before asking your own questions.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 79 s, 90% within 95 s.

## Options

- Read the platform link in `evidence.share_url`.
- **Thinking mode**: `thinking=True`, free.

## Good for

- See the pages each search returned

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/zhipu-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-zhipu.web) · 2026-12-28 · [中文](../../zh/platforms/zhipu.web.md)
