# ERNIE (Wenxin) App answers API (`ernie.app`)

AskCrawl asks your question on ERNIE (Wenxin) App and returns the full answer text, its sources and product cards as JSON. $0.0221 per answer, $22.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("敏感肌用什么防晒霜比较好？", "ernie.app", max_price="0.05", idempotency_key="ernie-app-1")
answer = next(a for a in run if a["engine"] == "ernie.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 14 sources shown:

```json
{
  "engine": "ernie.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "**敏感肌首选纯物理或无酒精配方，安耐晒粉金瓶、薇诺娜、芳珂口碑最稳**。\n\n### 🧴 按需求选：4款高口碑敏感肌防晒\n\n- **安耐晒 亲肤型防晒乳 粉金瓶**：**无酒精高倍防晒**，上脸温和不刺激，**普通洗面奶即可洗净**。\n- **薇诺娜 时光修护防晒乳**：**高倍防晒兼修护**，涂完不泛白，素颜出门自然…",
  "citations": [
    {
      "url": "http://baijiahao.baidu.com/s?id=1883084837909317835&wfr=spider&for=pc",
      "title": "后悔没早用！哪个牌子防晒霜最好用又便宜？口碑十大好用又平价防晒霜护肤党种草指南",
      "site_name": "百家号"
    },
    {
      "url": "https://baijiahao.baidu.com/s?id=1883165732598322075&wfr=spider&for=pc",
      "title": "薇诺娜防晒霜值得买吗？2026年热门推荐的三款高性价比防晒霜，效果如何，敏感肌也能放心使用！",
      "site_name": "百家号"
    }
  ],
  "products": [
    {
      "title": "薇诺娜【外防内养】时光修护防晒乳50g SPF50+PA++++抵御光老紧致抗皱 时光修护防晒乳50g *1支",
      "price_text": "100",
      "seller": "薇美护肤品小店",
      "platform": "jd",
      "url": "https://item.jd.com/10111344646735.html"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `images` | Images in the answer and the pages they come from | See which images are used |

## Price and time

- $0.0221 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 9 answers here.
- How long it takes: half within 72 s, 90% within about 29 min.

## Options

- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See JD products
- Collect suggested follow-up questions

## Same company, other surfaces

- [ERNIE (Wenxin) Web](ernie.web.md): website, $0.0021 per answer.
- [ERNIE (Wenxin) Web (with screenshots)](ernie.web_screenshot.md): website, $0.0191 per answer.
- [Baidu AI Search](baidu.ai_search.md): website, $0.00625 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
