# Qwen App answers API (`qwen.app`)

AskCrawl asks your question on Qwen App and returns the full answer text and product cards as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "qwen.app")
print(answer["prompt"], answer["text"])
print([p.get("title") for p in answer["products"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened:

```json
{
  "engine": "qwen.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌挑防晒，核心就一条：**先看防晒剂类型，再看成分表干不干净**。我先帮你查一下现在在售的靠谱款。\n\n\n敏感肌挑防晒，逻辑其实很窄，抓住这几点基本不会踩雷：\n\n- **防晒剂类型是第一位**：认准**氧化锌、二氧化钛**这类纯物理防晒剂，它们只在皮肤表面成膜反射紫外线、不被吸收，是皮肤科公认的敏感肌、医美术后首选；…",
  "products": [
    {
      "title": "芳珂防紫外线防晒霜孕妇可用",
      "price_text": "115.5",
      "seller": "万宁官方海外旗舰店",
      "platform": "taobao"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 96 s, 90% within about 6 min.

## Options

- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See which sites are cited
- See Taobao products

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, `$0.00625` per answer.
- [Qwen Web (with screenshots)](qwen.web_screenshot.md): website, `$0.0191` per answer.
- [Quark AI Search](quark.search.md): website, `$0.0191` per answer.
- [Quark Chat](quark.chat.md): website, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/qwen-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-qwen.app) · 2026-12-28 · [中文](../../zh/platforms/qwen.app.md)
