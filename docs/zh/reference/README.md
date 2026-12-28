# 哪些 AI 入口能返回我需要的字段？

AskCrawl 按入口和档位列出实测出现过的字段。没有角标的是基础版，**full** 要传 `tier="full"`。组合筛选请用 CSV 同一行。空格表示该档未观察到该字段或没有该选项。具体回答可能为空。

[下载字段表 CSV](../../fields.csv) · [入口和价格](../platforms/README.md) · [按问题找做法](../answers/README.md) · [English](../../en/reference/README.md)

例如想按省查千问，还想核实网页引用，筛选下方三列。下载后在文件所在目录运行 Python 3，无需 Key。结果按美元列出单条基础费用，不含可选加价。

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

## 用公开样例核对

CSV 的 `sample` 链接到对应档位的公开 JSON。样例列留空表示没有对应样例或没有该值，0 表示拿到了空列表或该状态计数为零。采集时间用 `captured_at`，与核对日期分开。不同档位可能问了不同问题。

例如 [Gemini 网页样例](https://www.askcrawl.com/samples/gemini.web.json) 的第 2 和第 4 条来源来自同一个网站，前者明确引用，后者仅列出。先按完整网址和标记核对，再按域名汇总。

在上一段代码的目录运行下面这段。它按来源位置复算三种状态，分母不去重，也不代表回答篇数。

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

## 来源和检索词

按来源逐条看 `citations[].cited`。只有 `true` 算明确引用，`false` 是只列出，`null` 或缺失是未知。只有来源清单的入口按列出统计，用没用仍未知。检索词空时另查 `search_triggered`，空值表示无法确认是否搜索。

| 要查什么 | 可用入口和档位 |
|---|---|
| 引用标记 · flag | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [gemini.web](../platforms/gemini.web.md) · [perplexity.web](../platforms/perplexity.web.md) · [claude.api](../platforms/claude.api.md) · [copilot.web](../platforms/copilot.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **basic + full** · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** · [naver.ai_tab](../platforms/naver.ai_tab.md) **basic + full** · [deepseek.api](../platforms/deepseek.api.md) · [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [afu.web](../platforms/afu.web.md) · [baidu.ai_search](../platforms/baidu.ai_search.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.search](../platforms/quark.search.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [zhihu.zhida](../platforms/zhihu.zhida.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| 仅来源清单 · list | [perplexity.api](../platforms/perplexity.api.md) · [grok.web](../platforms/grok.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **basic + full** · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [qwen.web](../platforms/qwen.web.md) · [ernie.web](../platforms/ernie.web.md) **basic + full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [spark.web](../platforms/spark.web.md) · [quark.chat](../platforms/quark.chat.md) · [xiaohongshu.diandian](../platforms/xiaohongshu.diandian.md) · [xiaohongshu.diandian_web](../platforms/xiaohongshu.diandian_web.md) · [ernie.app](../platforms/ernie.app.md) · [claude.web](../platforms/claude.web.md) |
| 检索词 · `search_queries` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [perplexity.web](../platforms/perplexity.web.md) · [claude.api](../platforms/claude.api.md) · [grok.web](../platforms/grok.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) · [deepseek.api](../platforms/deepseek.api.md) · [doubao.web](../platforms/doubao.web.md) · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [qwen.web](../platforms/qwen.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web](../platforms/ernie.web.md) **full** · [kimi.web](../platforms/kimi.web.md) · [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [spark.web](../platforms/spark.web.md) · [afu.web](../platforms/afu.web.md) · [baidu.ai_search](../platforms/baidu.ai_search.md) · [quark.search](../platforms/quark.search.md) · [quark.chat](../platforms/quark.chat.md) · [doubao.app](../platforms/doubao.app.md) · [kimi.app](../platforms/kimi.app.md) |
| 检索词需 `thinking=True` | [deepseek.web](../platforms/deepseek.web.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [deepseek.app](../platforms/deepseek.app.md) |

## 截图和平台分享

截图用 `screenshot=True`，截到才加价。CSV 的 `screenshot_usd` 和 `thinking_usd` 是单条附加费，思考用上才加价。图片类型按已核对的样例区分，旧图另验。交付看 `evidence.screenshot` 和 `evidence.share_url`，平台分享链接与图片下载地址分开存。

| 要查什么 | 可用入口和档位 |
|---|---|
| 元宝官方分享长图 | [yuanbao.app](../platforms/yuanbao.app.md) |
| 官方分享页截图 | [deepseek.app](../platforms/deepseek.app.md) |
| 网页回答部分截图 | [quark.search](../platforms/quark.search.md) |
| App 整屏截图 | [doubao.app](../platforms/doubao.app.md) · [qwen.app](../platforms/qwen.app.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| 网页截图 | [chatgpt.web](../platforms/chatgpt.web.md) **full** · [gemini.web](../platforms/gemini.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** · [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.chat](../platforms/quark.chat.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [xiaohongshu.diandian_web](../platforms/xiaohongshu.diandian_web.md) |
| 可请求截图，交付前核对图片类型 | [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) |
| 随回答提供分享链接 | [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [spark.web](../platforms/spark.web.md) · [xiaohongshu.diandian](../platforms/xiaohongshu.diandian.md) |
| 需同时选截图才有分享链接 | [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [quark.chat](../platforms/quark.chat.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) |
| 按品牌命中截图 | [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.search](../platforms/quark.search.md) · [quark.chat](../platforms/quark.chat.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [xiaohongshu.diandian_web](../platforms/xiaohongshu.diandian_web.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| 自动存档网页 | [chatgpt.web](../platforms/chatgpt.web.md) **full** · [gemini.web](../platforms/gemini.web.md) · [grok.web](../platforms/grok.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** |
| 存档需 `archive=True` | [naver.ai_briefing](../platforms/naver.ai_briefing.md) **full** · [naver.ai_tab](../platforms/naver.ai_tab.md) **full** · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [qwen.web](../platforms/qwen.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) |

## 哪些入口能选省份、国家或城市？

分省用 `region="广东"` 这样的简称，国家用 `country`，可选州和城市见目录。核对 `conditions.actual`，未知就留空。按入口、登录态、档位、实际地区分组，固定国家和给模型的城市提示单列。

| 要查什么 | 可用入口和档位 |
|---|---|
| 可选省份 | [deepseek.web](../platforms/deepseek.web.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web_screenshot](../platforms/qwen.web_screenshot.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [kimi.web](../platforms/kimi.web.md) · [afu.web](../platforms/afu.web.md) · [bing_cn.ai_search](../platforms/bing_cn.ai_search.md) · [quark.search](../platforms/quark.search.md) · [quark.chat](../platforms/quark.chat.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) |
| 可选国家 | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [gemini.web](../platforms/gemini.web.md) · [perplexity.web](../platforms/perplexity.web.md) · [copilot.web](../platforms/copilot.web.md) · [grok.web](../platforms/grok.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) **basic + full** · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** · [amazon.assistant](../platforms/amazon.assistant.md) · [claude.web](../platforms/claude.web.md) |
| 固定国家 | [meta_ai.web](../platforms/meta_ai.web.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **basic + full** · [naver.ai_tab](../platforms/naver.ai_tab.md) **basic + full** |
| 城市提示，非定位 | [deepseek.api](../platforms/deepseek.api.md) |
| 可选美国州 | [chatgpt.web](../platforms/chatgpt.web.md) **full** · [gemini.web](../platforms/gemini.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) · [google.ai_mode](../platforms/google.ai_mode.md) · [bing.copilot_search](../platforms/bing.copilot_search.md) **full** |
| 可选城市 | [google.ai_overview](../platforms/google.ai_overview.md) · [google.ai_mode](../platforms/google.ai_mode.md) |
| 手机 App | [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [deepseek.app](../platforms/deepseek.app.md) · [kimi.app](../platforms/kimi.app.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) · [xiaohongshu.diandian_app](../platforms/xiaohongshu.diandian_app.md) |
| 官方接口 | [perplexity.api](../platforms/perplexity.api.md) · [claude.api](../platforms/claude.api.md) · [deepseek.api](../platforms/deepseek.api.md) |

## 商品、广告和其他字段

商品卡与团购卡可能指向同一家店，按同一回答内的 `position` 核对。广告单列。商品价格保留 `price_text` 原样。

| 要查什么 | 可用入口和档位 |
|---|---|
| 每次搜索的结果 · `search_steps` | [deepseek.api](../platforms/deepseek.api.md) · [zhipu.web](../platforms/zhipu.web.md) · [metaso.web](../platforms/metaso.web.md) · [spark.web](../platforms/spark.web.md) |
| 推荐追问 · `follow_ups` | [gemini.web](../platforms/gemini.web.md) · [perplexity.web](../platforms/perplexity.web.md) · [grok.web](../platforms/grok.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [amazon.assistant](../platforms/amazon.assistant.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [quark.search](../platforms/quark.search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [zhihu.zhida](../platforms/zhihu.zhida.md) · [ernie.app](../platforms/ernie.app.md) · [wechat.ai_search](../platforms/wechat.ai_search.md) |
| 推荐商品 · `products` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [meta_ai.web](../platforms/meta_ai.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [naver.ai_tab](../platforms/naver.ai_tab.md) **full** · [amazon.assistant](../platforms/amazon.assistant.md) · [doubao.web](../platforms/doubao.web.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) · [qwen.app](../platforms/qwen.app.md) · [ernie.app](../platforms/ernie.app.md) |
| 提到的品牌和商品 · `entities` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** |
| 图片 · `images` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [meta_ai.web](../platforms/meta_ai.web.md) · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **full** · [qwen.web](../platforms/qwen.web.md) · [ernie.web](../platforms/ernie.web.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) · [quark.search](../platforms/quark.search.md) · [xiaohongshu.diandian](../platforms/xiaohongshu.diandian.md) · [ernie.app](../platforms/ernie.app.md) |
| 视频 · `videos` | [gemini.web](../platforms/gemini.web.md) · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [doubao.web](../platforms/doubao.web.md) · [doubao.web_signed_out](../platforms/doubao.web_signed_out.md) · [yuanbao.web](../platforms/yuanbao.web.md) · [qwen.web](../platforms/qwen.web.md) · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [quark.chat](../platforms/quark.chat.md) · [weibo.ai_search](../platforms/weibo.ai_search.md) · [douyin.ai_search](../platforms/douyin.ai_search.md) · [doubao.app](../platforms/doubao.app.md) · [yuanbao.app](../platforms/yuanbao.app.md) |
| 直播间 · `live_rooms` | [doubao.app](../platforms/doubao.app.md) |
| 团购卡 · `local_deals` | [doubao.app](../platforms/doubao.app.md) |
| 门店卡 · `places` | [chatgpt.web](../platforms/chatgpt.web.md) **basic + full** · [gemini.web](../platforms/gemini.web.md) · [meta_ai.web](../platforms/meta_ai.web.md) **full** · [google.ai_overview](../platforms/google.ai_overview.md) **full** · [google.ai_mode](../platforms/google.ai_mode.md) · [naver.ai_tab](../platforms/naver.ai_tab.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) |
| 广告 · `ads` | [ernie.web](../platforms/ernie.web.md) **full** · [ernie.web_screenshot](../platforms/ernie.web_screenshot.md) · [baidu.ai_search](../platforms/baidu.ai_search.md) |
| 同页搜索结果 · `search_page` | [google.ai_overview](../platforms/google.ai_overview.md) **full** · [naver.ai_briefing](../platforms/naver.ai_briefing.md) **full** · [baidu.ai_search](../platforms/baidu.ai_search.md) |
| 推理过程 · `reasoning` | [deepseek.web](../platforms/deepseek.web.md) · [zhipu.web](../platforms/zhipu.web.md) · [spark.web](../platforms/spark.web.md) |

## 大批怎么交付

每单最多 100 题、每题每端最多 100 次，题数 × 不重复的端数 × 次数 ≤ 500。按客户分单，先报价再确认，分单合计。试用同时未结最多 100 条。只补采失败项。[分单和周报](../answers/monitor-many-clients.md)

核对日期 2026-12-28 · [入口与参数目录](https://api.askcrawl.com/v1/catalog/engines) · [计费](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-fields)
