# iFLYTEK Spark website answers API (`spark.web`)

AskCrawl asks your question on the iFLYTEK Spark website and returns the full answer text as JSON. Source list only, usage unknown · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0634` per answer, `$63.40` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "spark.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "spark.web",
  "prompt": "成都春熙路附近的火锅店推荐几家，最好有团购套餐",
  "status": "answered",
  "text": "成都春熙路周边火锅选择很多，以下几家在本地口碑和团购性价比上都比较突出，供你参考：\n\n## 一、岳富贵老火锅（三倒拐街25号）\n这家是春熙路、太升南路商圈的老牌人气店，长期占据美团火锅人气榜前列，从春熙路地铁站步行约5分钟、太升南路地铁站B口约200米，逛完街步行可达，还提供免费行李寄存。\n\n- **特色**：主打\"老…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.sina.cn/gc/article/nkcwzty5131135.html",
      "title": "春熙路今晚去哪吃不踩坑?实测5家本地高分店，3类人群闭眼选+FAQ|春熙路美食|成都火锅推荐|不踩坑攻略|本地人常去|夜宵推荐_新浪新闻",
      "site_name": "sina",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://travel.voc.com.cn/news/202607/33313270.html",
      "title": "春熙路太古里逛完吃啥?岳富贵老火锅，人均80+不踩雷 - 娱乐 - 华声文旅 - 华声在线",
      "site_name": "travel.voc.com.cn",
      "cited": null
    }
  ],
  "search_queries": [
    "成都春熙路附近火锅店推荐 团购套餐",
    "成都春熙路太古里火锅店 人均 评价 团购",
    "成都春熙路商圈 热门火锅店 团购优惠 2026"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `search_steps` | What each search asked and which pages it returned | Compare what was found with what was cited |
| `reasoning` | The reasoning the platform displays | See how the AI compares brands |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.0634` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. The basic price exceeds this limit. Top up before asking your own questions.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 91 s, 90% within about 2 min (5 runs on 2026-12-22).

## Options

- Read the platform link in `evidence.share_url`.
- **Thinking mode**: `thinking=True`, free.

## Good for

- See whether a brand is mentioned
- See the pages each search returned

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/spark-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-spark.web) · 2026-12-28 · [中文](../../zh/platforms/spark.web.md)
