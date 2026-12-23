# Bing China AI Answers answers API (`bing_cn.ai_search`)

AskCrawl asks your question on Bing China AI Answers and returns the full answer text and its sources, each marked as used or only found as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("海信和 TCL 的电视哪个好？", "bing_cn.ai_search", max_price="0.04", idempotency_key="bing-cn-ai-search-1")
answer = next(a for a in run if a["engine"] == "bing_cn.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "bing_cn.ai_search",
  "prompt": "海信和 TCL 的电视哪个好？",
  "status": "answered",
  "text": "海信更适合看直播、综艺和老剧，TCL更适合玩游戏和追求高亮度HDR；若你家主要看卫视内容选海信U系列（如U8约7000元），若重度PS5/Xbox玩家选TCL X系列或Q系列（如X11约8500元）。\n一句话结论\n- 看直播/综艺/老剧为主：选海信。 其信芯H7/H7 Pro画质芯片对低码率信号修复明显。\n- 玩主机游…",
  "citations": [
    {
      "url": "https://cj.sina.com.cn/articles/view/7879777105/1d5abdb5106801tvfm",
      "title": "海信电视和TCL电视哪个好？2026实测3个维度讲透，选错真多花冤枉钱+FAQ",
      "site_name": "新浪财经",
      "cited": true
    },
    {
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
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within about 25 min, 90% within about 25 min (14 runs on 2026-12-22).

## Options

- **Region**: 31 verified locations.
- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- See who Bing's China edition cites

## Same company, other surfaces

- [Microsoft Copilot website](copilot.web.md): website, $0.00415 per answer.
- [Bing Copilot Search](bing.copilot_search.md): website, $0.0013 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
