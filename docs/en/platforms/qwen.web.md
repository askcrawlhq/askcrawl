# Qwen Web answers API (`qwen.web`)

AskCrawl asks your question on Qwen Web and returns the full answer text, its sources and the searches the AI ran as JSON. $0.00625 per answer, $6.25 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "qwen.web", max_price="0.02", idempotency_key="qwen-web-1")
answer = next(a for a in run if a["engine"] == "qwen.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "qwen.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "为小户型挑选扫地机器人，核心逻辑与常规家庭有所不同。与其追求顶配参数，不如将预算精准投入到解决小户型特有痛点上，例如机身厚度、贴边清洁和基站体积。\n\n🎯 小户型选购三大核心\n\n1.  机身要薄，钻缝要快\n    小户型家具通常比较紧凑，床底、沙发底是积灰重灾区。优先选择机身高度在 9.5厘米以下 的机型，确保能轻松进入…",
  "citations": [
    {
      "url": "https://www.douyin.com/video/7660393152062923963",
      "title": "入手扫地机踩坑频发，根源多是选型失当。租房小户型、养宠、大户型需求差异极大，挑选逻辑各不相同。2000-4000元档位机型侧重不同，理清选购要点再下手，追觅、科沃斯、石头热门款适配场景一目了然。",
      "site_name": "小7研究员"
    },
    {
      "url": "https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_5b6bf96cbc2933f376bf2b34be9c8ff3",
      "title": "【长发养宠家庭怎么挑扫地机？】2026年10月27款扫地机器人分层推荐｜1000到7000元全价位机型梳理",
      "site_name": "哔哩哔哩"
    }
  ],
  "search_queries": [
    "小户型扫地机器人选购指南",
    "2026年高性价比扫地机器人推荐"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `images` | Images in the answer and the pages they come from | See which images are used |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

## Price and time

- $0.00625 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 32 answers here.
- How long it takes: half within 38 s, 90% within about 2 min.

## Good for

- See what the AI searched for
- See videos

## Same company, other surfaces

- [Qwen Web (with screenshots)](qwen.web_screenshot.md): website, $0.0191 per answer.
- [Quark AI Search](quark.search.md): website, $0.0191 per answer.
- [Quark Chat](quark.chat.md): website, $0.0191 per answer.
- [Qwen App](qwen.app.md): mobile app, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
