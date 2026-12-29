# Bing China AI Answers answers API (`bing_cn.ai_search`)

AskCrawl asks your question on Bing China AI Answers and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "bing_cn.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "bing_cn.ai_search",
  "prompt": "海信和 TCL 的电视哪个好？",
  "status": "answered",
  "text": "海信更适合看直播、综艺和老剧，TCL更适合玩游戏和追求高亮度HDR；若你家主要看卫视内容选海信U系列（如U8约7000元），若重度PS5/Xbox玩家选TCL X系列或Q系列（如X11约8500元）。\n一句话结论\n- 看直播/综艺/老剧为主：选海信。 其信芯H7/H7 Pro画质芯片对低码率信号修复明显。\n- 玩主机游…",
  "citations": [
    {
      "position": 1,
      "url": "https://cj.sina.com.cn/articles/view/7879777105/1d5abdb5106801tvfm",
      "title": "海信电视和TCL电视哪个好？2026实测3个维度讲透，选错真多花冤枉钱+FAQ",
      "site_name": "新浪财经",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://cj.sina.com.cn/articles/view/9096626040/21e337f7807201icye",
      "title": "TCL和海信的85寸，同价位哪个画质表现更好？",
      "site_name": "新浪财经",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 25 min, 90% within about 25 min (14 runs on 2026-12-22).

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See who Bing's China edition cites

## Same company, other surfaces

- [Microsoft Copilot website](copilot.web.md): website, `$0.00415` per answer.
- [Bing Copilot Search](bing.copilot_search.md): website, `$0.0013` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/bing-cn-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-bing_cn.ai_search) · 2026-12-28 · [中文](../../zh/platforms/bing_cn.ai_search.md)
