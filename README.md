# AskCrawl — China & global AI visibility API

Measure what Doubao, DeepSeek, Tencent Yuanbao, Qwen and RedNote Diandian show consumers. Compare app answers with ChatGPT, Perplexity, Gemini and Google AI on the web.

用 AskCrawl 托管 API 批量取网页和 App 真实回答、引用来源和检索词。按条付费，没采到不收费，拒答和无回答照常计费。

AskCrawl 实测 30 题，豆包 App 列出的网址仅 0.5% 也见于方舟联网接口。 [HTTP & evidence](#http-and-evidence)

**先看一条，不用注册，不花钱：**

```bash
pip install askcrawl
askcrawl ask "500元以内的降噪耳机哪款值得买？" --engine yuanbao.app
```

打出来的是元宝 App 的一条真实回答，开头是“500元内优先看**真无线入耳式**”，后面跟着它列的来源。没填 Key 时只读公开样例，换题也是这一条。

**问自己的题，一张表一次跑完：**

```bash
export ASKCRAWL_API_KEY="你的 Key"
askcrawl batch 题.csv --engines doubao.app,deepseek.app --samples 3
```

题写在 `题` 那一列，给几个客户跑就加一列 `客户`。先免费报价，加上 `--max-spend` 才开始采，可能超过这个数就一单都不提交。断了再运行同一条命令，接着跑，不重复收费。跑完是一个文件夹：回答、来源、检索词、没采到的、每个客户花了多少，各一张表。下周 `askcrawl again 文件夹` 原样再来一遍，告诉你哪道题换了推荐对象、引用的网页有什么变化。[20 个客户怎么跑](docs/zh/answers/monitor-many-clients.md)

## HTTP and evidence

[AskCrawl compared 30 prompts on December 23, 2026](https://www.askcrawl.com/research/doubao-app-vs-ark-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=ark). Across the 29 prompts with app URLs, Ark web search also listed 0.5% of them on average. Keep apps, websites and official APIs separate in reports.

This Python 3 example reads a free saved Yuanbao answer. The demo job may already be complete. For live collection, read `key` from `ASKCRAWL_API_KEY` and change the request ID for each new job. Reuse it after a timeout. The SDK’s `max_price` becomes the HTTP `X-Max-Price` header. One live question here costs at most `$0.0191`.

```py
import json, time, urllib.request as http

base = "https://api.askcrawl.com/v1"
key = "ac_DEMO-public-samples-no-charge"
max_price = "0.0191"
payload = {"prompts": ["500元以内的降噪耳机哪款值得买？"], "engines": ["yuanbao.app"], "samples": 1}

def call(path, body=None):
    headers = {"Authorization": "Bearer " + key}
    if body is not None:
        headers["Content-Type"] = "application/json"
        headers["Idempotency-Key"] = "askcrawl-yuanbao-run-1"
        headers["X-Max-Price"] = max_price
    req = http.Request(base + path, body, headers)
    with http.urlopen(req, timeout=30) as response:
        return json.load(response)["data"]

job = call("/answers", json.dumps(payload).encode())["item"]
print(job["id"])
while job["counts"]["pending"]:
    time.sleep(job.get("retry_after_seconds") or 15)
    job = call("/jobs/" + job["id"])["item"]
for answer in call("/answers?limit=100&job_id=" + job["id"])["items"]:
    if answer["engine"] == "yuanbao.app":
        print(answer["status"], answer["text"], answer["citations"])
```

For a live answer, call `GET /v1/answers/{id}/evidence`. Check the **SHA-256** of the file from `raw_url` against `sha256`. Request `screenshot: true` only on supported surfaces and re-quote first. A captured Yuanbao share image adds `$0.0191`. Keep `screenshot_url` and the platform’s `share_url` separate. For larger result sets, follow `page.next_cursor` until empty.

**想知道 AI 列出的抖音、公众号、小红书原帖是谁发的？**

`askcrawl sources 结果文件夹` 按原帖去重，免费列出每个站能查多少条、多少钱。手里只有网址时，把它们存成一列名为 `url` 的表，运行 `askcrawl sources links.csv`。加 `--max-spend` 和整批美元上限后才会查。结果表每行一帖，能核对作者、发布时间、赞和评论。保留进度文件，断了再跑同一条命令。[看豆包列出的视频，贴链接算费用](https://www.askcrawl.com/zh/tools/doubao-cited-videos/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme)

**按省份采集，附上截图**

```bash
askcrawl batch 题.csv --engines deepseek.web --region 广东 --screenshot
askcrawl ask "广东有哪些适合周末徒步的地方？" --engine deepseek.web --region 广东 --screenshot --quote
```

两条都只报价，总价已含截图，另列截图上限。续跑和 `again` 沿用上次的设置。`answers.csv` 里能看截图链接（15 分钟内有效）、分享链接和实际地区。

[建 Key](https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme)，新账户送 `$0.20` 试用（[每日限量，发完后在有额度时登录补发](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme#topup)），单条含附加项不超过 `$0.03` 的都能用。豆包、元宝、千问 App 基础版每条 `$0.0191`（约 ¥0.128），`$10` 起充，充值余额不过期。拒答和没出现 AI 回答的照常收费。

[按字段选入口](docs/zh/reference/README.md) · [中文问答](docs/zh/answers/README.md) · [Find by field](docs/en/reference/README.md) · [Questions](docs/en/answers/README.md) · [CSV](docs/fields.csv)

## 拿到以后怎么读

**提到不等于推荐。** 手写例子，对照 `judgment.recommendation` 和原句：

| 原句 | 判断 |
|---|---|
| 通勤首选甲牌。 | `recommended` 推荐 |
| 甲牌也出了新款。 | `mentioned` 只提到 |
| 不建议买甲牌。 | `not_recommended` 劝退 |

自带 Key 的任务用 `run.judgments(["甲牌"])`。默认会把题目和回答交给模型判断。不想交给模型就用 `run.judgments(["甲牌"], judge=False)`，只查提及。`unclear` 或没有判断时，回到原句核对。

**列出不等于引用。** 来源 `cited: true` 才算明确引用，`false` 只列出处，`null` 或缺失表示平台没说。比如 `{"cited":null}` 不能算作没引用。

元宝 App 可附官方分享长图和平台分享链接，DeepSeek App 可附官方分享页截图和链接。截到才另收 `$0.0191`，只加图时每条最高分别为 `$0.0382` 和 `$0.0412`，都超出试用单条上限，需先充值。具体选项看各端说明。

**豆包 App 截图多少钱？** 每条另加 `$0.0191`，截到才收。加图后最高 `$0.0382`，需先充值。支持 `screenshot_if_mentioned` 的端可指定只在提及品牌时截图。先查档位和条件。

**能按客户分账吗？** 能。题表里加一列 `客户`，每单只装一个客户的题，`costs.csv` 列出每户花了多少。[多个客户怎么采](docs/zh/answers/monitor-many-clients.md)

**直接调接口有什么限制？** 每单 1～100 题，每题在每个端问 1～100 次，题数 × 不重复的端数 × 次数 ≤ 500。命令行和 `client.batch` 会自动分单。试用账户同时未结最多 100 条。

**发稿后怎么核对？** 按原题复查，先看正文和引用标记，再查来源网址。公众号文章同时给原标题，按标题匹配时再核同名和转载。校验值只供比对留存文件。

<!-- prices:start -->
**From `$0.0013` per answer.** ChatGPT `$0.0018`, Google AI Overviews `$0.0016`, Gemini `$0.00225`, Perplexity `$0.0032`, Doubao website from `$0.00625`, Doubao, Yuanbao and Qwen apps `$0.0191`, DeepSeek API `$0.0064`, DeepSeek app `$0.0221`. New accounts get `$0.20` of trial credit for answers that cost up to `$0.03` each, add-ons included (at most 100 outstanding trial answers): enough for about 111 ChatGPT answers or 10 from the Doubao app. [All platforms & prices](docs/en/platforms/README.md) · [中文导航](#中文你想做什么)
<!-- prices:end -->

## 中文：你想做什么

| 想做的事 | 看哪页 | 大约花多少 |
|---|---|---|
| 批量采豆包未登录网页 | [180 道题一条命令跑完](docs/zh/answers/doubao-web-batch.md) | 540 条，`$3.375`，需充值 |
| 比较豆包 App 和网页的推荐 | [按同题六条原文复算](docs/zh/answers/doubao-app-vs-web.md) | 读公开数据免费 |
| 读夸克搜索和对话的来源 | [哪些是真正的引用](docs/zh/answers/quark-ai-search.md) | 每条 `$0.0191` |
| 选千问的检索词、引用、分省或商品卡 | [三个入口怎么选](docs/zh/answers/qwen-answers.md) | 文字每条 `$0.00625` 起 |
| 核对元宝列出的公众号文章 | [按原标题和引用标记核对](docs/zh/answers/yuanbao-wechat-sources.md) | App 文字每条 `$0.0191` |
| 查 ChatGPT 和 Gemini 是否提到品牌 | [区分提及与推荐](docs/zh/answers/brand-in-chatgpt-gemini.md) | 同题两端各三次 `$0.01215` |
| 批量拿豆包 App 的回答和来源 | [豆包 App 回答怎么拿](docs/zh/answers/doubao-app-answers.md) | 每条约 ¥0.13 |
| 查竞品在豆包、DeepSeek 里被推荐几次 | [数竞品被推荐几次](docs/zh/answers/count-competitor-recommendations.md) | 10 条约 ¥1.4，需充值 |
| 看 DeepSeek 引用了哪些网页 | [DeepSeek 引用了谁](docs/zh/answers/deepseek-cited-sources.md) | 每条约 ¥0.04 起 |
| 拿 AI 联网时搜的检索词 | [AI 搜了什么](docs/zh/answers/ai-search-queries.md) | 每条约 ¥0.012 起 |
| 批量采 Perplexity 的回答和来源 | [Perplexity 怎么采](docs/zh/answers/perplexity-answers-and-sources.md) | 每条约 ¥0.021 |
| 批量采 Gemini 的回答和来源 | [Gemini 怎么采](docs/zh/answers/gemini-answers-and-sources.md) | 每条约 ¥0.015 |
| 拿豆包、千问、元宝 App 里的商品卡 | [商品卡能不能拿到](docs/zh/answers/app-product-cards.md) | 每条约 ¥0.13 |
| 拿抖音 AI 搜、小红书点点的回答 | [抖音和小红书](docs/zh/answers/douyin-xiaohongshu-ai-search.md) | 抖音 AI 搜每条约 ¥0.17，点点需充值 |
| 给 20 个客户定期采 | [多个客户怎么采](docs/zh/answers/monitor-many-clients.md) | 分 20 单，一轮 1,200 条约 ¥85 |
| 国内国外平台一起看 | [一个接口看全](docs/zh/answers/one-api-chatgpt-doubao-deepseek.md) | 四家各一条约 ¥0.11 起 |
| 自己写脚本还是买接口 | [两条路怎么选](docs/zh/answers/build-or-buy.md) | 豆包网页（未登录）每月 5,000 条约 ¥209 |
| 在 Dify、n8n、LangChain 里用 | [兼容 OpenAI 的写法](docs/zh/answers/openai-compatible-doubao.md) | 豆包网页（未登录）每条约 ¥0.04 |
| 让 Claude、Cursor 直接查 | [接 MCP](docs/zh/answers/mcp-ask-doubao.md) | 6 条约 ¥0.25 |
| 核对原答 | [分享链接、截图、校验值](docs/zh/answers/verify-ai-answers.md) | 豆包 App 带截图每条约 ¥0.26，需充值 |

Google AI 概览的[基础档与完整版](docs/zh/platforms/google.ai_overview.md) · [英文批量示例](docs/en/answers/ai-overview-citations-at-scale.md)

按[平台目录](docs/zh/platforms/README.md)选网页、App 或官方接口，再把对应的编号填进 `engines`。价格以提交前的实时报价为准。

## English: what do you want to do?

| Task | Page | Cost |
|---|---|---|
| Get real ChatGPT answers with citations | [ChatGPT web answers](docs/en/answers/real-chatgpt-answers-with-citations.md) | `$0.0018` each |
| Collect Google AI Overview citations | [AI Overviews at scale](docs/en/answers/ai-overview-citations-at-scale.md) | Per 1,000, basic lists sources for `$1.60`. Full adds citation flags where available for `$4.70`. |
| See what ChatGPT searched for | [Query fan-out](docs/en/answers/query-fan-out-api.md) | `$0.0018` each |
| Export Perplexity and AI Mode sources | [Sources to CSV](docs/en/answers/export-perplexity-ai-mode-sources.md) | from `$0.0031` each |
| Collect Gemini web answers | [Gemini answers](docs/en/answers/gemini-web-answers-api.md) | `$0.00225` each |
| Track brand mentions on four AIs | [Brand mentions](docs/en/answers/track-brand-mentions.md) | Per brand per week, 10 questions × 4 engines × 3 samples. `$1.242` for 4 weekly runs, `$1.5525` for 5 |
| Get Doubao, DeepSeek and Qwen answers from abroad | [Chinese AI websites and apps](docs/en/answers/doubao-deepseek-qwen-from-abroad.md) | Doubao (signed out) and Qwen websites `$0.00625` each, apps from `$0.0191` |
| Keep the OpenAI SDK, change the address | [OpenAI-compatible endpoint](docs/en/answers/openai-compatible-real-answers.md) | from `$0.0018` each |

For images, check the tier before requesting `screenshot=True`. The Yuanbao app returns its official share image and link. The DeepSeek app returns a screenshot of its official share page and the link. These two apps charge `$0.0191` per captured image. The image add-on is `$0.0005` on Gemini web and Google AI Mode (basic), and on ChatGPT web, Meta AI web and Bing Copilot Search (full). With no other add-ons, budget up to `$0.0382` for Yuanbao or `$0.0412` for DeepSeek. Both require paid credit. The minimum top-up is `$10`. Paid credit never expires. [Trial credit is subject to daily availability](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme#topup).

Compare [tier-specific fields](docs/en/reference/README.md), then check the current price in the [platform list](docs/en/platforms/README.md)

## Try it without an account / 不注册先试

```bash
pip install askcrawl
ASKCRAWL_API_KEY=ac_DEMO-public-samples-no-charge askcrawl ask "Which running shoes are best for flat feet?" --engine chatgpt.web
```

The public demo key above reads a saved answer. Create a key in the [console](https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme) to ask your own questions. New accounts get free credit. 上面的公开演示 Key 只读样例，在[控制台](https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme)建 Key 就能问自己的题，新账户送试用额度。

## 价格怎么算

<!-- cost-zh:start -->
- **一个 AskCrawl Key，一种返回格式。** 还可问百度 AI 搜索、夸克搜索、抖音 AI 搜、小红书点点（App）、微信搜一搜 AI、知乎直答。
- **AskCrawl 按条付费，没有月费，没采到不收费。** 豆包网页每条约 ¥0.042 起，豆包 App、元宝 App、千问 App 约 ¥0.128，DeepSeek App 约 ¥0.148，ChatGPT 网页约 ¥0.012。新账户送 `$0.20`，约够 10 条豆包 App。提交前免费报价，可能超过你设的上限就不提交。
- **付费分单（需充值）。** 20 个客户、每家 10 个问题，在豆包网页（未登录）、千问网页、百度 AI 搜索、DeepSeek 官方接口、元宝网页、Kimi 网页各问一次。每户一单 60 条，`$0.6335`。20 单共 1,200 条，约 `$12.67`（约 ¥85）。逐户报价，核对总预算并确认后分单提交，结果可合成一张表。
<!-- cost-zh:end -->

## More

[Python client](https://github.com/askcrawlhq/askcrawl-python) ([PyPI](https://pypi.org/project/askcrawl/)) · [Node.js client](https://github.com/askcrawlhq/askcrawl-node) ([npm](https://www.npmjs.com/package/askcrawl)) · [MCP (`askcrawl-mcp`)](https://github.com/askcrawlhq/askcrawl-mcp) · [`seo` CLI provider / `seo` 命令行接入包](https://github.com/askcrawlhq/askcrawl-seo-provider) · [Examples](https://github.com/askcrawlhq/examples) · [Docs](https://www.askcrawl.com/docs/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme) · [中文文档](https://www.askcrawl.com/zh/docs/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme) · [MCP docs](https://www.askcrawl.com/docs/mcp/?ref=gh-askcrawl&utm_source=github-docs&utm_content=readme) · support@askcrawl.com

The examples in this repository use the [MIT license](LICENSE). Aurevant LLC operates AskCrawl independently of the AI platforms listed in the directory.
