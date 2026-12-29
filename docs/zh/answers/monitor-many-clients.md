# 20 个客户、每家 10 个问题、6 个 AI 平台，怎么定期采集回答？

把所有客户的题放进一张表，一条命令跑完。AskCrawl 按客户分单，断了接着跑，只补没采到的，最后给你一张按客户分的账单。20 户 × 10 题 × 6 个入口，每户 60 条，基础档一轮合计 `$12.67`，需充值（`$10` 起，充值余额不过期）。不用准备各平台的账号。没采到不收费，拒答和没出现 AI 回答的照常收费。

## 先用两户试一遍

新账户的试用额度够跑这一轮。把下面三行存成 `题.csv`，编码选 UTF-8：

```csv
客户,题
甲公司,小户型适合买什么扫地机器人？
乙公司,适合小公司的 CRM 有哪些？
```

装好命令行，填自己的 Key（[建 Key](https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-monitor-many-clients)），先免费报价：

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"
askcrawl batch 题.csv --engines doubao.web_signed_out,qwen.web,baidu.ai_search,deepseek.api,yuanbao.web,kimi.web
```

```text
一共 12 条回答（2 道题 × 6 个平台，2 个客户），分 2 单，整批最多 $0.1267。
只报价，没有提交，没有收费。要跑就加上 --max-spend 0.1267
```

照它说的加上 `--max-spend 0.1267` 再跑，才会提交。整批可能超过这个数，就一单都不提交。

## 付费示例（需充值）

20 × 10 × 6 是 1,200 条回答，20 单，每单 60 条，单户 `$0.6335`，一轮约 `$12.67`（约 ¥85）。基础版各问一次，不加截图。把 20 家的 200 道题都写进同一张表，命令不变：

```bash
askcrawl batch 题.csv --engines doubao.web_signed_out,qwen.web,baidu.ai_search,deepseek.api,yuanbao.web,kimi.web --max-spend 12.67
```

- **断了怎么办？** 断网、关机都不要紧，再运行同一条命令就接着跑。提交过的不会再提交，也不会重复收费。结果文件夹里存着进度，别删。
- **没采到的怎么办？** 自动补一次，不收没采到的钱。补完还没有的列在 `missing.csv`。
- **同一道题两家都要呢？** 各写一行。每一单只装一个客户的题，回答和账单不会串。
- **中途想加题？** 新题另存一张表再跑，只付新题的钱。改了原来那张表，会算成新的一批。

跑完是一个文件夹：

| 文件 | 给谁看 |
|---|---|
| `answers.csv` | 每条回答一行，带客户、题、平台和原文 |
| `sources.csv` | AI 列了哪些网页。`used` 是用上了，`listed` 只列出，`unknown` 是平台没说 |
| `searches.csv` | AI 自己搜了哪些词 |
| `missing.csv` | 没采到、拒答、没出现 AI 回答的，写明收没收费 |
| `costs.csv` | 每个客户花了多少，合计多少 |

2026 年 12 月 29 日实跑过一批：两个客户、三道题，豆包网页和 DeepSeek 网页各问一次。中途掐断过一次，换一台环境接着跑，6 条都拿到了，一共收 `$0.1146`。账单原样：

```text
client,answers,answered,no_answer,refused,failed,jobs,charged_usd
甲,4,4,0,0,0,1,0.0764
乙,2,2,0,0,0,1,0.0382
合计,6,6,0,0,0,2,0.1146
```

## 每家被提到几次

把文件夹名和品牌换成自己的。只数正文里有没有出现品牌名，算不算推荐要[看原句](count-competitor-recommendations.md)。

```python
import csv
from collections import Counter

FOLDER = "题-23f23d"
BRANDS = {"甲": "薇诺娜", "乙": "石头"}

hit, total = Counter(), Counter()
with open(f"{FOLDER}/answers.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        if row["status"] == "answered":
            key = row["client"], row["engine"]
            total[key] += 1
            hit[key] += BRANDS[row["client"]] in row["text"]
for key in total:
    print(*key, f"{hit[key]}/{total[key]}")
```

上面那批跑出来是：

```text
甲 deepseek.web 0/2
甲 doubao.web 1/2
乙 deepseek.web 0/1
乙 doubao.web 1/1
```

每题只问一次，这几个数只说明这几条回答里有没有。要按周看涨跌，每题多问几次，加 `--samples 3`。

## 下周再来一遍，看变了什么

```bash
askcrawl again 上次的文件夹
```

同样的题、平台和次数再问一遍，然后和上次比：哪道题换了推荐对象，两期各引了哪几页，每个名字被提到的比例变没变。样本不够的会写明说不准，不当成变化。不写 `--max-spend` 就沿用上次的上限。

想让平台按时自己跑，用 `create_monitor` 建监测任务，另设问题、平台、频率和月上限。它会自动花费余额，建之前先看好月上限。

## 每条回答多少钱

| 平台 | 编号 | 每条 |
|---|---|--:|
| 豆包网页（未登录） | `doubao.web_signed_out` | `$0.00625` |
| 千问网页 | `qwen.web` | `$0.00625` |
| 百度 AI 搜索 | `baidu.ai_search` | `$0.00625` |
| DeepSeek 官方接口 | `deepseek.api` | `$0.0064` |
| 元宝网页 | `yuanbao.web` | `$0.0191` |
| Kimi 网页 | `kimi.web` | `$0.0191` |

要手机 App 里的回答，把编号换成 `doubao.app`、`yuanbao.app`、`deepseek.app`，每条 `$0.0191` 到 `$0.0221`。

## 周报交出去之前，先拿五行试算

以下五行是手写的周报验收练习，跟踪品牌甲，四份有正文的回答都列出了甲的同一个网址。

| 原句或状态 | 甲在正文里的位置 | 网址状态 |
|---|---|---|
| 甲不适合这个预算，建议乙 | 提到，明确排除 | 仅列出 |
| 已有系统要接原文，优先试甲 | 提到，附条件推荐 | 引用 |
| 首选乙 | 没提甲 | 引用 |
| 可以比较甲和乙 | 提到，列为候选 | 未知 |
| 采集失败 | 缺件 | 无回答可核 |

给客户的表应写计划 5 条，拿到正文 4 条，提到甲 3 条，有条件优先 1 条，无条件首选 0 条。网址状态能判定的 3 条里用了 2 条。以拿到的 4 条正文为分母，未知的那条若未引用，比例为 2/4，若引用则为 3/4。这个范围与抽样误差分开列。

让助手做交付前检查时，可以说“按客户、周期、原题、入口、地区和轮次核账，补采覆盖原缺口，别把补采当作新一期。把跟上一期条件不同的行另外交给我”。

## 写进自己的程序

Python 用 `client.batch("题.csv", ["doubao.app", "deepseek.app"], samples=3, max_spend=20)`，Node.js 同名。返回回答、缺漏、每户花费和下一步命令。直接调接口时，每单最多 100 题、500 条回答，自己拆单：[接口文档](https://www.askcrawl.com/zh/docs/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-monitor-many-clients)。

2026-12-28 核过六端[基础档价格](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-monitor-many-clients)。

相关：[把豆包、DeepSeek 的回答接进 GEO 产品](https://www.askcrawl.com/zh/use-cases/geo-product/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-monitor-many-clients) · [数竞品被推荐几次](count-competitor-recommendations.md) · [给客户核对原答](verify-ai-answers.md) · [自己抓还是买接口](build-or-buy.md)
