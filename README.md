# AskCrawl: real AI answers as JSON

**AskCrawl asks your question on the ChatGPT, Gemini, Perplexity, Google AI, Doubao, DeepSeek, Yuanbao, Qwen and Kimi websites and mobile apps (46 surfaces), and returns the answer text, the sources it used (`cited` vs `found`), searches, product cards, optional full-page screenshots (23 surfaces, 21 conditional), platform share links (19 surfaces) and 12-month SHA-256 evidence.** You pay per answer, with no monthly fee. This repository has one page per question people ask, with code that was run and its output, and one page per platform, with a real saved answer.

**用 AskCrawl 在豆包、DeepSeek、元宝、千问、Kimi、文心和 ChatGPT、Gemini、Perplexity 等 46 个入口的网页和手机 App 里提问，拿回用户看到的回答原文、引用来源（区分用进回答与只搜到）、搜索词、商品卡、整屏截图（23 端，21 端支持提到才截）和平台官方分享链接（19 端），支持国内 31 省与最高 241 国出口，同一个 Key 同时开放社媒搜索与被引原帖详情接口（JSON）。** 按条付费，没有月费。这个仓库一个问题一页，代码真跑过，附输出；一个入口一页，附一条真实回答。

<!-- prices:start -->
**46 platforms, from $0.0013 per answer.** ChatGPT $0.0018, Google AI Overviews $0.0016, Gemini $0.00225, Perplexity $0.0032, Doubao website from $0.00625, Doubao, Yuanbao and Qwen apps $0.0191, DeepSeek API $0.0064, DeepSeek app $0.0221. New accounts get $0.20 of trial credit for answers that cost up to $0.03 each, add-ons included: enough for about 111 ChatGPT answers or 10 from the Doubao app. [All platforms & prices](docs/en/platforms/README.md) · [中文导航](#中文你想做什么)
<!-- prices:end -->

## 中文：你想做什么

| 想做的事 | 看哪页 | 大约花多少 |
|---|---|---|
| 批量拿豆包 App 的回答和来源 | [豆包 App 回答怎么拿](docs/zh/answers/doubao-app-answers.md) | 每条约 ¥0.13 |
| 查竞品在豆包、DeepSeek 里被推荐几次 | [数竞品被推荐几次](docs/zh/answers/count-competitor-recommendations.md) | 10 条约 ¥1.4 |
| 看 DeepSeek 引用了哪些网页 | [DeepSeek 引用了谁](docs/zh/answers/deepseek-cited-sources.md) | 每条约 ¥0.04 起 |
| 拿 AI 联网时搜的检索词 | [AI 搜了什么](docs/zh/answers/ai-search-queries.md) | 每条约 ¥0.012 起 |
| 批量采 Perplexity 的回答和来源 | [Perplexity 怎么采](docs/zh/answers/perplexity-answers-and-sources.md) | 每条约 ¥0.021 |
| 批量采 Gemini 的回答和来源 | [Gemini 怎么采](docs/zh/answers/gemini-answers-and-sources.md) | 每条约 ¥0.015 |
| 拿豆包、千问、元宝 App 里的商品卡 | [商品卡能不能拿到](docs/zh/answers/app-product-cards.md) | 每条约 ¥0.13 |
| 拿抖音 AI 搜、小红书点点的回答 | [抖音和小红书](docs/zh/answers/douyin-xiaohongshu-ai-search.md) | 每条约 ¥0.17 起 |
| 给 20 个客户定期采 | [多个客户怎么采](docs/zh/answers/monitor-many-clients.md) | 一轮 1,200 条约 ¥85 |
| 国内国外平台一起看 | [一个接口看全](docs/zh/answers/one-api-chatgpt-doubao-deepseek.md) | 四家各一条约 ¥0.11 起 |
| 自己写脚本还是买接口 | [两条路怎么选](docs/zh/answers/build-or-buy.md) | 每月 5,000 条约 ¥209 |
| 在 Dify、n8n、LangChain 里用 | [兼容 OpenAI 的写法](docs/zh/answers/openai-compatible-doubao.md) | 每条约 ¥0.04 起 |
| 让 Claude、Cursor 直接查 | [接 MCP](docs/zh/answers/mcp-ask-doubao.md) | 6 条约 ¥0.25 |
| 证明数据是真的 | [分享链接、截图、校验值](docs/zh/answers/verify-ai-answers.md) | 带截图每条约 ¥0.26 |

全部入口、编号和单价：[平台目录](docs/zh/platforms/README.md)

## English: what do you want to do?

| Task | Page | Cost |
|---|---|---|
| Get real ChatGPT answers with citations | [ChatGPT web answers](docs/en/answers/real-chatgpt-answers-with-citations.md) | $0.0018 each |
| Collect Google AI Overview citations | [AI Overviews at scale](docs/en/answers/ai-overview-citations-at-scale.md) | $1.60 per 1,000 |
| See what ChatGPT searched for | [Query fan-out](docs/en/answers/query-fan-out-api.md) | $0.0018 each |
| Export Perplexity and AI Mode sources | [Sources to CSV](docs/en/answers/export-perplexity-ai-mode-sources.md) | from $0.0031 each |
| Collect Gemini web answers | [Gemini answers](docs/en/answers/gemini-web-answers-api.md) | $0.00225 each |
| Track brand mentions on four AIs | [Brand mentions](docs/en/answers/track-brand-mentions.md) | $1.24 a month for one brand |
| Get Doubao, DeepSeek and Qwen answers from abroad | [Chinese AI apps](docs/en/answers/doubao-deepseek-qwen-from-abroad.md) | from $0.00625 each |
| Keep the OpenAI SDK, change the address | [OpenAI-compatible endpoint](docs/en/answers/openai-compatible-real-answers.md) | from $0.0018 each |

Every platform, engine ID and price: [platform list](docs/en/platforms/README.md)

## Try it without an account / 不注册先试

```bash
pip install askcrawl   # or: npm install askcrawl
askcrawl ask "Which running shoes are best for flat feet?" --engine chatgpt.web
```

Without a key you get a saved real answer. Create a key in the [console](https://www.askcrawl.com/console/keys/?utm_source=github-docs) to ask your own questions; new accounts get free credit. 没有 Key 时返回存好的真实回答，在[控制台](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)建 Key 就能问自己的题，新账户送试用额度。

## 价格怎么算

<!-- cost-zh:start -->
- **国内国外 46 个入口，一个 AskCrawl Key，一种返回格式。** 除了上面这些，还有百度 AI 搜索、夸克搜索、抖音 AI 搜、小红书点点、微信搜一搜 AI、知乎直答。
- **AskCrawl 按条付费，没有月费，没采到不收费。** 豆包网页每条约 ¥0.042 起，豆包 App、元宝 App、千问 App 约 ¥0.128，DeepSeek App 约 ¥0.148，ChatGPT 网页约 ¥0.012。新账户送 $0.20，约够 10 条豆包 App。提交前免费报价，可能超过你设的上限就不提交。
- **服务商给多个客户定期采：** 20 个客户、每家 10 个问题，在豆包网页（未登录）、千问网页、百度 AI 搜索、DeepSeek 官方接口、元宝网页、Kimi 网页各问一次，共 1,200 条，约 $12.67（约 ¥85），一次提交，结果一张表。
<!-- cost-zh:end -->

## More

[Python client](https://github.com/askcrawlhq/askcrawl-python) ([PyPI](https://pypi.org/project/askcrawl/)) · [Node.js client](https://github.com/askcrawlhq/askcrawl-node) ([npm](https://www.npmjs.com/package/askcrawl)) · [MCP (`askcrawl-mcp`)](https://github.com/askcrawlhq/askcrawl-mcp) · [Examples](https://github.com/askcrawlhq/examples) · [Docs](https://www.askcrawl.com/docs/) · [中文文档](https://www.askcrawl.com/zh/docs/) · [MCP docs](https://www.askcrawl.com/docs/mcp/) · support@askcrawl.com

Code samples are MIT licensed. Operated by Aurevant LLC. Not affiliated with the AI platforms named here.
