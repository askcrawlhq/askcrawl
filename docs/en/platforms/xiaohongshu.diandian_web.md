# Xiaohongshu Diandian Web answers API (`xiaohongshu.diandian_web`)

AskCrawl asks your question on Xiaohongshu Diandian Web and returns the full answer text as JSON. Source list only, usage unknown · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.2113` per answer, `$211.30` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "xiaohongshu.diandian_web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-12-22, text shortened, 2 of 4 sources shown:

```json
{
  "engine": "xiaohongshu.diandian_web",
  "prompt": "石头和科沃斯的扫地机器人哪个好？",
  "status": "answered",
  "text": "两家都是第一梯队，没有绝对的好坏，主要看你家的情况更侧重什么。\n\n#### 🧹 核心差异\n\n- **避障和路径规划：石头更强。** 石头在3D结构光+AI识别上积累更深，家具多的户型、杂物密集的环境里识别和绕行更精准，路径规划也更工整。有个两台都买了的用户说科沃斯会出现漏扫，通过重新划分区域才能解决；而石头对新家具有更…",
  "citations": [
    {
      "position": 1,
      "title": "无广｜石头VS科沃斯自用评测（附注意事项）",
      "site_name": "小红书",
      "cited": null
    },
    {
      "position": 2,
      "title": "全网爆火扫拖机器人二选一",
      "site_name": "小红书",
      "cited": null
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.2113` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. The basic price exceeds this limit. Top up before asking your own questions.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 80 s, 90% within 80 s (2 runs on 2026-12-22).

## Options

- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.2304` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Use it when you need a screenshot of the Xiaohongshu website

## Same company, other surfaces

- [Xiaohongshu Diandian](xiaohongshu.diandian.md): platform, `$0.1057` per answer.
- [Xiaohongshu Diandian App](xiaohongshu.diandian_app.md): mobile app, `$0.2113` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/xiaohongshu-diandian-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-xiaohongshu.diandian_web) · 2026-12-28 · [中文](../../zh/platforms/xiaohongshu.diandian_web.md)
