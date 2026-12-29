# DeepSeek App answers API (`deepseek.app`)

AskCrawl asks your question on DeepSeek App and returns the full answer text as JSON. Citation flags · queries require thinking · optional screenshot. Basic: `$0.0221` per answer, `$22.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "deepseek.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 13 sources shown:

```json
{
  "engine": "deepseek.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心原则是**优先选纯物理防晒**（成分主要为氧化锌、二氧化钛），并避开酒精、香精及刺激性防腐剂。物理防晒像给皮肤穿了一层“反射衣”，刺激性低，更适合屏障脆弱的皮肤。\n\n不过，如果某款化学防晒你长期用着没问题，也不必完全排斥；但若正处于泛红、刺痛等敏感发作期，纯物理防晒是更稳妥的选择。\n\n### 几款敏感…",
  "citations": [
    {
      "position": 1,
      "title": "日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝 - 2026日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝",
      "site_name": "U Beauty 美容資訊網站",
      "cited": true
    },
    {
      "position": 2,
      "title": "图文详情——科普中国资源服务",
      "site_name": "科普中国",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0221` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 9 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 64 s, 90% within about 4 min.

## Options

- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer. It is what returns the searches the AI ran.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot of the official share page on the phone and its link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0412` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Compare the app with the web version

## Same company, other surfaces

- [DeepSeek API](deepseek.api.md): official API, `$0.0064` per answer.
- [DeepSeek Web](deepseek.web.md): website, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/deepseek-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-deepseek.app) · 2026-12-28 · [中文](../../zh/platforms/deepseek.app.md)
