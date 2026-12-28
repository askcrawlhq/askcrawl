# Which AI engines return the fields I need?

Pick a tier before combining fields. Unmarked links use basic. **full** requires `tier="full"`. AskCrawl has observed these fields on the listed tiers. A blank cell means unobserved or unavailable on this tier. Individual answers may have empty fields.

[Download CSV](../../fields.csv) · [Prices by engine](../platforms/README.md) · [Buyer questions](../answers/README.md) · [中文](../../zh/reference/README.md)

To check Qwen citations by province, filter three columns. Run this with Python 3 beside the downloaded file. No key required. The price is in USD per answer before add-ons.

```python
import csv
with open("fields.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["engine"].startswith("qwen.") and r["region"] == "province" and r["citations"] == "flag":
            print(r["engine"], r["tier"], r["usd"])
```

```text
qwen.web_screenshot basic 0.0191
```

## Check a saved sample

The CSV links each available tier sample in `sample`. Blank sample values mean missing data. Zero means an empty list or zero matches. Use `captured_at` for collection time. Different tiers may use different prompts.

In the [Gemini web sample](https://www.askcrawl.com/samples/gemini.web.json), sources 2 and 4 are different pages on the same site. Only 2 is cited. Check page URLs and flags before grouping by domain.

Run this beside the CSV to recount source positions across samples. These are positions, including duplicates, rather than counts of answers.

```python
import csv
with open("fields.csv", encoding="utf-8") as f:
    samples = [r for r in csv.DictReader(f) if r["sample"]]
print(len(samples), *(sum(int(r[k]) for r in samples if r[k])
                      for k in ["source_positions", "cited_true", "cited_false", "cited_unknown"]))
```

```text
52 730 179 304 247
```

## Sources and search queries

Read `citations[].cited` per source. Only `true` counts as an explicit citation. `false` means listed only. Null or missing means unknown. A list alone leaves usage unknown. For empty queries, check `search_triggered`. Null leaves search activity unknown.

| Requirement | Engines and tiers |
|---|---|
| Citation flags · flag | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [gemini.web](../platforms/gemini.web.md) · [perplexity.web](../platforms/perplexity.web.md) · [claude.api](../platforms/claude.api.md) · [copilot.web](../platforms/copilot.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **basic + full** · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** · [naver.ai_tab](../platforms/naver.ai_tab.md) **basic + full** · [deepseek.api](../platforms/deepseek.api.md) · [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [afu.web](../platforms/afu.web.md) · [baidu.ai_search](../platforms/baidu.ai_search.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.search](../platforms/quark.search.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [zhihu.zhida](../platforms/zhihu.zhida.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| Source list only · list | [perplexity.api](../platforms/perplexity.api.md) · [grok.web](../platforms/grok.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **basic + full** · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [qwen.web](../platforms/qwen.web.md) · [ernie.web](../platforms/ernie.web.md) **basic + full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [spark.web](../platforms/spark.web.md) · [quark.chat](../platforms/quark.chat.md) · [xiaohongshu.diandian](../platforms/xiaohongshu.diandian.md) · [xiaohongshu.diandian_web](../platforms/xiaohongshu.diandian_web.md) · [ernie.app](../platforms/ernie.app.md) · [claude.web](../platforms/claude.web.md) |
| Search terms · `search_queries` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [perplexity.web](../platforms/perplexity.web.md) · [claude.api](../platforms/claude.api.md) · [grok.web](../platforms/grok.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) · [deepseek.api](../platforms/deepseek.api.md) · [doubao.web](../platforms/doubao.web.md) · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [qwen.web](../platforms/qwen.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web](../platforms/ernie.web.md) **full** · [kimi.web](../platforms/kimi.web.md) · [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [spark.web](../platforms/spark.web.md) · [afu.web](../platforms/afu.web.md) · [baidu.ai_search](../platforms/baidu.ai_search.md) · [quark.search](../platforms/quark.search.md) · [quark.chat](../platforms/quark.chat.md) · [doubao.app](../platforms/doubao.app.md) · [kimi.app](../platforms/kimi.app.md) |
| Searches require `thinking=True` | [deepseek.web](../platforms/deepseek.web.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [deepseek.app](../platforms/deepseek.app.md) |

## Screenshots and platform links

Request `screenshot=True`. CSV columns `screenshot_usd` and `thinking_usd` are extra charges per capture and per answer using thinking mode. Image labels describe checked examples. Inspect older files separately. Check `evidence.screenshot` and keep `evidence.share_url` separate from the image download URL.

| Requirement | Engines and tiers |
|---|---|
| official Yuanbao share image | [yuanbao.app](../platforms/yuanbao.app.md) |
| screenshot of the official share page | [deepseek.app](../platforms/deepseek.app.md) |
| answer section of the web page | [quark.search](../platforms/quark.search.md) |
| app screen | [doubao.app](../platforms/doubao.app.md) · [qwen.app](../platforms/qwen.app.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| web page | [chatgpt.web](../platforms/chatgpt.web.md) **full** · [gemini.web](../platforms/gemini.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** · [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.chat](../platforms/quark.chat.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [xiaohongshu.diandian_web](../platforms/xiaohongshu.diandian_web.md) |
| check image type before delivery | [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) |
| Share link with answer | [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [spark.web](../platforms/spark.web.md) · [xiaohongshu.diandian](../platforms/xiaohongshu.diandian.md) |
| Share link requires screenshot | [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [quark.chat](../platforms/quark.chat.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) |
| Conditional capture by brand | [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.search](../platforms/quark.search.md) · [quark.chat](../platforms/quark.chat.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [xiaohongshu.diandian_web](../platforms/xiaohongshu.diandian_web.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| Automatic page archive | [chatgpt.web](../platforms/chatgpt.web.md) **full** · [gemini.web](../platforms/gemini.web.md) · [grok.web](../platforms/grok.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** |
| Archive requires `archive=True` | [naver.ai_briefing](../platforms/naver.ai_briefing.md) **full** · [naver.ai_tab](../platforms/naver.ai_tab.md) **full** · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [qwen.web](../platforms/qwen.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) |

## Location and surface

Use `region="广东"` for Guangdong and `country` for country selection. Check permitted states and cities in the catalog. Group by surface, login, tier and `conditions.actual`. Leave unknown locations blank. Keep fixed countries and city hints separate.

| Requirement | Engines and tiers |
|---|---|
| Province | [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.search](../platforms/quark.search.md) · [quark.chat](../platforms/quark.chat.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) |
| Country | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [gemini.web](../platforms/gemini.web.md) · [perplexity.web](../platforms/perplexity.web.md) · [copilot.web](../platforms/copilot.web.md) · [grok.web](../platforms/grok.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) **basic + full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** · [amazon.assistant](../platforms/amazon.assistant.md) · [claude.web](../platforms/claude.web.md) |
| Fixed country | [meta_ai.web](../platforms/meta_ai.web.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **basic + full** · [naver.ai_tab](../platforms/naver.ai_tab.md) **basic + full** |
| City hint only | [deepseek.api](../platforms/deepseek.api.md) |
| US state | [chatgpt.web](../platforms/chatgpt.web.md) **full** · [gemini.web](../platforms/gemini.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** |
| City | [google.ai_overview](../platforms/google.ai_overview.md) · [google.ai_mode](../platforms/google.ai_mode.md) |
| Mobile app | [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| Official API | [perplexity.api](../platforms/perplexity.api.md) · [claude.api](../platforms/claude.api.md) · [deepseek.api](../platforms/deepseek.api.md) |

## Shopping, ads and other fields

Match deals and products by `position` within an answer to avoid double counting. Keep ads separate and preserve the original `price_text`.

| Requirement | Engines and tiers |
|---|---|
| Search steps · `search_steps` | [deepseek.api](../platforms/deepseek.api.md) · [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [spark.web](../platforms/spark.web.md) |
| Follow-up questions · `follow_ups` | [gemini.web](../platforms/gemini.web.md) · [perplexity.web](../platforms/perplexity.web.md) · [grok.web](../platforms/grok.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [amazon.assistant](../platforms/amazon.assistant.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [quark.search](../platforms/quark.search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [zhihu.zhida](../platforms/zhihu.zhida.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) |
| Recommended products · `products` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [meta_ai.web](../platforms/meta_ai.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [naver.ai_tab](../platforms/naver.ai_tab.md) **full** · [amazon.assistant](../platforms/amazon.assistant.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [ernie.app](../platforms/ernie.app.md) |
| Entities · `entities` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** |
| Images · `images` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [meta_ai.web](../platforms/meta_ai.web.md) · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **full** · [qwen.web](../platforms/qwen.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) · [quark.search](../platforms/quark.search.md) · [xiaohongshu.diandian](../platforms/xiaohongshu.diandian.md) · [ernie.app](../platforms/ernie.app.md) |
| Videos · `videos` | [gemini.web](../platforms/gemini.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [doubao.web](../platforms/doubao.web.md) · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web](../platforms/qwen.web.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [quark.chat](../platforms/quark.chat.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) |
| Live rooms · `live_rooms` | [doubao.app](../platforms/doubao.app.md) |
| Local deals · `local_deals` | [doubao.app](../platforms/doubao.app.md) |
| Local businesses · `places` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [gemini.web](../platforms/gemini.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [naver.ai_tab](../platforms/naver.ai_tab.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) |
| Ads · `ads` | [ernie.web](../platforms/ernie.web.md) **full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [baidu.ai_search](../platforms/baidu.ai_search.md) |
| Search results on the same page · `search_page` | [google.ai_overview](../platforms/google.ai_overview.md) **full** · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) |
| Reasoning · `reasoning` | [deepseek.web](../platforms/deepseek.web.md) · [zhipu.web](../platforms/zhipu.web.md) · [spark.web](../platforms/spark.web.md) |

## Delivering a batch

Up to 100 prompts and 100 samples per prompt per engine. Prompts × distinct engines × samples must be at most 500 per job. Split by client, sum quotes before approval and retry only failures. Trial accounts can have 100 outstanding answers. [Weekly reporting](../answers/track-brand-mentions.md)

Checked 2026-12-28 · [Live catalog](https://api.askcrawl.com/v1/catalog/engines) · [Pricing](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-fields)
