# DeepSeek Web answers API (`deepseek.web`)

AskCrawl asks your question on DeepSeek Web and returns the full answer text and its sources, each marked as used or only found as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("家用净水器怎么选，推荐哪几款？", "deepseek.web", max_price="0.04", idempotency_key="deepseek-web-1")
answer = next(a for a in run if a["engine"] == "deepseek.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 21 sources shown:

```json
{
  "engine": "deepseek.web",
  "prompt": "家用净水器怎么选，推荐哪几款？",
  "status": "answered",
  "text": "选家用净水器，核心是先根据水质和需求确定技术路线（RO反渗透或超滤），再结合通量、水效和长期换芯成本来筛选具体型号。对于大多数以“龙头水直饮”为目标的家庭，**RO反渗透净水器是更稳妥的选择**。\n\n### 📝 先搞懂这几点，不容易选错\n\n**1. 技术路线：RO反渗透 vs. 超滤**\n这是最根本的分岔口，决定了你能…",
  "citations": [
    {
      "url": "https://wap.yesky.com/dh/332/327332.shtml#1",
      "title": "净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选 - 净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选",
      "site_name": "天极网",
      "cited": true
    },
    {
      "url": "https://www.sohu.com/a/911758968_120578424?scm=10001.325_13-325_13.0.0.5_32#1",
      "title": "家电选购指南之如何挑选净水器？",
      "site_name": "搜狐网",
      "cited": true
    }
  ],
  "search_queries": [
    "家用净水器 选购指南 关键参数",
    "家用净水器 品牌排名 口碑 2026",
    "家用净水器 推荐 高性价比 2026"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `reasoning` | The reasoning the platform displays | See how the AI compares brands |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 89 s, 90% within about 2 min (40 runs on 2026-12-22).

## Options

- **Region**: 31 verified locations.
- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used. It is what returns the searches the AI ran.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See the answer people get on the website
- Compare answers across provinces

## Same company, other surfaces

- [DeepSeek API](deepseek.api.md): official API, $0.0064 per answer.
- [DeepSeek App](deepseek.app.md): mobile app, $0.0221 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
