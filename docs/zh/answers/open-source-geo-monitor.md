# 有没有开源的 GEO 监测系统源码，能接豆包、DeepSeek、元宝？

有，AskCrawl 开源的 [`geo-monitor`](https://github.com/askcrawlhq/geo-monitor)（MIT 协议，Python）：把题放进一张表，它去豆包、DeepSeek、元宝、千问的手机 App 和网页里提问，出一份中文报告，写明推荐了谁、用了哪些网页，每条原文都能点开。下周再跑一次，直接告诉你哪道题换了推荐对象。程序和数据都在你自己的电脑上，不用装数据库，也不用开服务器。

## 先看一份真实报告

[点开看一份真实报告](https://www.askcrawl.com/zh/tools/geo-report-demo/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-open-source-geo-monitor)，看两期推荐换了谁，逐条核对回答原文。

在本机离线看要 Python 3.9 以上。不注册，不用 Key，不联网，不收费。

```bash
pip install geo-monitor
geo-monitor demo --open
```

打开的是 2026 年 12 月 22 日和 23 日真实采集的 397 条回答：10 道买耳机的题，问了 5 个平台。最上面是这期和上期比有什么变化，往下是每家 AI 推荐了谁、没提到你的题用了哪些网站，最后是逐条原文和来源。

## 换成自己的品牌，接豆包、DeepSeek、元宝

```bash
geo-monitor init                     # 生成 题表.csv 和 品牌表.csv，用 Excel 改
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-open-source-geo-monitor
geo-monitor run --engines doubao.app,deepseek.app,yuanbao.app
```

`run` 先免费报价，输入 `y` 才开始。断了再运行一次就接着跑，不重复收费。软件本身免费，采集按条付费，没采到不收费。

几个客户一起监测，在两张表的“客户”列写上客户名，每个客户单独出一份报告，花费也分开列。已经有别处采的回答，`geo-monitor import 回答.csv` 直接读，表里有“问题、平台、回答”三列就行，这一步不需要 Key。

## 想用 Node.js，或放在 GitHub 上每周自动跑

用另一套 [`ai-visibility-tracker`](https://github.com/askcrawlhq/ai-visibility-tracker)（MIT 协议，要 Node.js 22 以上）。它自带每周自动跑的 GitHub Actions 文件，还能把模型接口的回答放进来一起比。

```bash
npx ai-visibility-tracker demo --lang zh    # 先看演示报告，品牌是虚构的
npx ai-visibility-tracker init "你的品牌" --category "你卖什么" --competitor "对手一" --lang zh --github \
  --engine doubao.app --engine deepseek.app --engine yuanbao.app
npx ai-visibility-tracker run --quote       # 只报价，不提问，不扣费
```

| | geo-monitor | ai-visibility-tracker |
|---|---|---|
| 语言 | Python 3.9 以上 | Node.js 22 以上 |
| 题和品牌写在哪 | 两张 CSV 表 | `tracker.json` |
| 多个客户 | 一张表里分开，各出一份报告 | 每个客户一个文件夹 |
| 每周自动跑 | 系统的定时任务 | 自带 GitHub Actions 文件 |
| 加入模型接口做对比 | 导入回答 | 填自己的 Key，写进 `engines` |

## 为什么它问的是网页和 App，不是模型接口

不少开源项目写着“支持豆包、DeepSeek”，接的是火山方舟、DeepSeek 开放平台这类模型接口。接口返回模型的回答，和用户在 App 里看到的不是同一份。AskCrawl 拿 30 道题同一时间各问一遍：豆包 App 列出的网址，方舟联网接口也列出的只有 0.5%，点名的品牌重合 37%。[方法和数据](https://www.askcrawl.com/zh/research/doubao-app-vs-ark-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-open-source-geo-monitor)

挑源码时先问一句：它的数据从哪来。要监测用户看到的回答，就要采网页和 App。

相关：[自己搭监测平台，回答数据从哪来](geo-monitor-data-source.md) · [给多个客户定期采](monitor-many-clients.md) · [各家 App 的回答截图](app-answer-screenshots.md)
