# ERNIE (Wenxin) Web (with screenshots) answers API (`ernie.web_screenshot`)

AskCrawl asks your question on ERNIE (Wenxin) Web (with screenshots) and returns the full answer text and product cards as JSON. Source list only, usage unknown · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "ernie.web_screenshot")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 26 sources shown:

```json
{
  "engine": "ernie.web_screenshot",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "**2000 元档首选追觅 S50 Pro**，国补后约 **1998 元**，吸力、越障、加压拖地都齐全，门槛多、毛发多的家庭最合适。\n\n### 🏆 2000 元档主力机型对比\n\n- **追觅 S50 Pro**：国补后约 **1998 元**，双层越障可达 **6cm**，适合门槛多、养宠家庭。\n\n- **米家 5…",
  "citations": [
    {
      "position": 1,
      "url": "https://k.sina.com.cn/article_7879996114_1d5af32d206801oeb0.html",
      "title": "扫地机器人京东自营怎么选不踩坑？3档预算+5大品牌说清+FAQ|科沃斯|米家|自动化|旗舰|售后_新浪新闻",
      "site_name": "手机新浪网",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://k.sina.cn/article_7879849100_1d5acf48c06801qihk.html",
      "title": "扫地机器人京东自营扫拖洗一体自动怎么选？2026按预算四档推荐，2000到6000元档各有首选+FAQ|地毯|水箱|米家|地面|吸力_新浪新闻",
      "site_name": "手机新浪网",
      "cited": null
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
| `citations` | Sources listed on basic | Check URLs against the text |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |
| `ads` | Ad position, advertiser, copy and extra links | See who advertises next to AI answers |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 91 s, 90% within about 2 min (40 runs on 2026-12-22).

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Use it when you need screenshots or provinces

## Same company, other surfaces

- [ERNIE (Wenxin) Web](ernie.web.md): website, `$0.0021` per answer.
- [Baidu AI Search](baidu.ai_search.md): website, `$0.00625` per answer.
- [ERNIE (Wenxin) App](ernie.app.md): mobile app, `$0.0221` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/ernie-web-screenshot/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-ernie.web_screenshot) · 2026-12-28 · [中文](../../zh/platforms/ernie.web_screenshot.md)
