# ERNIE (Wenxin) Web (with screenshots) answers API (`ernie.web_screenshot`)

AskCrawl asks your question on ERNIE (Wenxin) Web (with screenshots) and returns the full answer text, its sources and product cards as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("预算 2000 元左右的扫地机器人买哪款？", "ernie.web_screenshot", max_price="0.04", idempotency_key="ernie-web-screenshot-1")
answer = next(a for a in run if a["engine"] == "ernie.web_screenshot")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 26 sources shown:

```json
{
  "engine": "ernie.web_screenshot",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "**2000 元档首选追觅 S50 Pro**，国补后约 **1998 元**，吸力、越障、加压拖地都齐全，门槛多、毛发多的家庭最合适。\n\n### 🏆 2000 元档主力机型对比\n\n- **追觅 S50 Pro**：国补后约 **1998 元**，双层越障可达 **6cm**，适合门槛多、养宠家庭。\n\n- **米家 5…",
  "citations": [
    {
      "url": "https://k.sina.com.cn/article_7879996114_1d5af32d206801oeb0.html",
      "title": "扫地机器人京东自营怎么选不踩坑？3档预算+5大品牌说清+FAQ|科沃斯|米家|自动化|旗舰|售后_新浪新闻",
      "site_name": "手机新浪网"
    },
    {
      "url": "https://k.sina.cn/article_7879849100_1d5acf48c06801qihk.html",
      "title": "扫地机器人京东自营扫拖洗一体自动怎么选？2026按预算四档推荐，2000到6000元档各有首选+FAQ|地毯|水箱|米家|地面|吸力_新浪新闻",
      "site_name": "手机新浪网"
    }
  ],
  "products": [
    {
      "title": "追觅S50Pro扫地机器人6cm越障扫地洗拖一体洗地拖地一体机全自动扫拖一体水箱版高温灭菌",
      "price_text": "1900",
      "seller": "追觅京东自营旗舰店",
      "platform": "jd",
      "url": "https://item.jd.com/100190275456.html"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |
| `ads` | Ad position, advertiser, copy and extra links | See who advertises next to AI answers |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 91 s, 90% within about 2 min (40 runs on 2026-12-22).

## Options

- **Region**: 31 verified locations.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- Use it when you need screenshots or provinces

## Same company, other surfaces

- [ERNIE (Wenxin) Web](ernie.web.md): website, $0.0021 per answer.
- [Baidu AI Search](baidu.ai_search.md): website, $0.00625 per answer.
- [ERNIE (Wenxin) App](ernie.app.md): mobile app, $0.0221 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
