# 有没有开源的 GEO 监测系统源码，能接豆包、DeepSeek、元宝？

有，用 AskCrawl 开源的 [`ai-visibility-tracker`](https://github.com/askcrawlhq/ai-visibility-tracker)（MIT 协议）：填上品牌和客户会问的问题，它去豆包、DeepSeek、元宝、千问的网页和手机 App 里提问，出一份报告，写明每家 AI 提到你几次、推荐了哪些对手、引用了哪些网页。源码可以改，数据存在你自己的电脑或仓库里，不用装数据库，也不用开服务器。

## 三分钟先看一份完整报告

要 Node.js 22 以上。演示用虚构数据，不注册、不采集、不收费。

```bash
git clone https://github.com/askcrawlhq/ai-visibility-tracker.git
cd ai-visibility-tracker
npm install --ignore-scripts
node bin/cli.js demo --lang zh
```

打开 `report/index.html`。报告最上面是接下来该做什么，往下是每家 AI 上你和最强对手的次数、没提到你的回答背后是哪些网页，最后是每条回答的原文。

## 换成自己的品牌，接豆包、DeepSeek、元宝三个 App

```bash
node bin/cli.js init "你的品牌" --category "你卖什么" --competitor "对手一" --lang zh \
  --engine doubao.app --engine deepseek.app --engine yuanbao.app
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-open-source-geo-monitor
node bin/cli.js run --quote          # 只报价，不提问，不扣费
node bin/cli.js run                  # 确认报价后再跑
```

`init` 按品类先出 10 道题，写在 `tracker.json` 里，跑之前换成你的客户真会问的。`max_spend_usd` 是每次采集的花费上限，超过就不提交。软件本身免费，采集按条付费，没采到不收费。

## 源码里每一块在哪

| 你要改的 | 文件 |
|---|---|
| 问哪些平台、每题问几次、花费上限 | `tracker.json` |
| 怎么提交、断了怎么接着取 | `src/collect.js` |
| 提及、推荐、引用怎么数 | `src/analyze.js` |
| 品牌别名和同名排除 | `src/words.js` |
| 网页报告的样子 | `src/html.js` |
| 每周自动跑的 GitHub Actions 文件 | `templates/ai-visibility.yml` |

已经有别处采的回答，`node bin/cli.js import 回答.csv` 直接读，表头写 `prompt,engine,text,sources`，这一步不需要 Key。

## 为什么它问的是网页和 App，不是模型接口

不少开源项目写着“支持豆包、DeepSeek”，接的是火山方舟、DeepSeek 开放平台这类模型接口。接口返回模型的回答，和用户在 App 里看到的不是同一份。AskCrawl 拿 30 道题同一时间各问一遍：豆包 App 列出的网址，方舟联网接口也列出的只有 0.5%，点名的品牌重合 37%。[方法和数据](https://www.askcrawl.com/zh/research/doubao-app-vs-ark-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-open-source-geo-monitor)

挑源码时先问一句：它的数据从哪来。要监测用户看到的回答，就要采网页和 App。想把模型接口也放进来对比，这个项目支持填自己的 Key 加进 `engines`。

相关：[自己搭监测平台，回答数据从哪来](geo-monitor-data-source.md) · [给多个客户定期采](monitor-many-clients.md) · [各家 App 的回答截图](app-answer-screenshots.md)
