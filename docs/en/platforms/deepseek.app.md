# DeepSeek App answers API (`deepseek.app`)

AskCrawl asks your question on DeepSeek App and returns the full answer text and its sources, each marked as used or only found as JSON. $0.0221 per answer, $22.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("敏感肌用什么防晒霜比较好？", "deepseek.app", max_price="0.05", idempotency_key="deepseek-app-1")
answer = next(a for a in run if a["engine"] == "deepseek.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 13 sources shown:

```json
{
  "engine": "deepseek.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心原则是**优先选纯物理防晒**（成分主要为氧化锌、二氧化钛），并避开酒精、香精及刺激性防腐剂。物理防晒像给皮肤穿了一层“反射衣”，刺激性低，更适合屏障脆弱的皮肤。\n\n不过，如果某款化学防晒你长期用着没问题，也不必完全排斥；但若正处于泛红、刺痛等敏感发作期，纯物理防晒是更稳妥的选择。\n\n### 几款敏感…",
  "citations": [
    {
      "url": "https://ubeauty.com.hk/beauty/skincare/20106042#1",
      "title": "日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝 - 2026日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝",
      "site_name": "U Beauty 美容資訊網站",
      "cited": true
    },
    {
      "url": "https://cloud.kepuchina.cn/h5/detail?id=7520575235934474240",
      "title": "图文详情——科普中国资源服务",
      "site_name": "科普中国",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

## Price and time

- $0.0221 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 9 answers here.
- How long it takes: half within 64 s, 90% within about 4 min.

## Options

- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used. It is what returns the searches the AI ran.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- Compare the app with the web version

## Same company, other surfaces

- [DeepSeek API](deepseek.api.md): official API, $0.0064 per answer.
- [DeepSeek Web](deepseek.web.md): website, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
