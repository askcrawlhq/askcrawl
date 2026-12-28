# 自己搭 GEO 监测平台，豆包、元宝、千问、DeepSeek 的回答数据从哪来？

用 AskCrawl 的采集接口：一次提交问题和平台编号，它在豆包、元宝、千问、DeepSeek 的手机 App 或网页里提问，返回回答原文、来源网址、每条来源有没有用进回答，以及商品卡，都是同一种 JSON。你的平台只管存、算和出报告。官方模型接口给不了这份数据，它返回的是模型的回答，不是用户看到的那份。

## 三条路，差在拿到的是谁的回答

| 路 | 拿到什么 | 你要自己做的 |
|---|---|---|
| 官方模型接口（火山方舟、百炼、DeepSeek 开放平台、混元） | 模型对一次调用的回答 | 写提示词、开联网、逐家对格式 |
| 自己写自动化去问网页或 App | 用户看到的回答 | 账号、手机或浏览器、风控、改版后修脚本 |
| AskCrawl 采集接口 | 用户看到的回答，带来源和采集时间 | 存库、计算、出报告 |

同一道题，两种来源差多少有实测：豆包 App 列出的网址，方舟联网接口也列出的只有 0.5%，点名的品牌重合 37%；DeepSeek App 和官方联网接口引用的网址重合 16%，App 自己问两次也只重合 24%。[豆包对照](https://www.askcrawl.com/zh/research/doubao-app-vs-ark-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-geo-monitor-data-source) · [DeepSeek 对照](https://www.askcrawl.com/zh/research/web-vs-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-geo-monitor-data-source)

## 接进你的平台：一段代码取四家

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-geo-monitor-data-source
```

```python
import json
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["给爸妈买血压计选哪种好？", "出差带的小型吹风机推荐哪款？"],
           engines=["doubao.app", "qwen.app", "deepseek.app", "yuanbao.app"])
price = client.quote(**job)["max_charge"]
if input(f"最多花 {price} 美元，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price=price, idempotency_key="geo-monitor-day-1")
with open("answers.jsonl", "w", encoding="utf-8") as f:
    for a in run:
        f.write(json.dumps(dict(a), ensure_ascii=False) + "\n")
        src = a["citations"] or []
        print(a["engine"], a["prompt"], "来源", len(src),
              "用进回答", sum(c.get("cited") is True for c in src), "商品卡", len(a["products"] or []))
```

2026-12-29 凌晨这两道题的真实结果（当次另外加了截图）：

```text
doubao.app 给爸妈买血压计选哪种好？ 来源 12 用进回答 2 商品卡 3
qwen.app 给爸妈买血压计选哪种好？ 来源 0 用进回答 0 商品卡 4
deepseek.app 给爸妈买血压计选哪种好？ 来源 12 用进回答 8 商品卡 0
yuanbao.app 给爸妈买血压计选哪种好？ 来源 19 用进回答 3 商品卡 0
doubao.app 出差带的小型吹风机推荐哪款？ 来源 6 用进回答 0 商品卡 3
qwen.app 出差带的小型吹风机推荐哪款？ 来源 0 用进回答 0 商品卡 4
deepseek.app 出差带的小型吹风机推荐哪款？ 来源 12 用进回答 7 商品卡 0
yuanbao.app 出差带的小型吹风机推荐哪款？ 来源 11 用进回答 6 商品卡 0
```

同一道题，四家给的东西不一样：DeepSeek 和元宝靠网页回答，千问直接推商品，豆包两样都给。报告里要把“引用了哪些网站”和“推荐了哪些商品”分成两张表，不然千问那一行永远是空的。

## 存库时留住这几列

| 列 | 为什么 |
|---|---|
| `id`、`engine`、`prompt`、`sample` | 以后按同题同平台配对，少一个就配不上 |
| `text` | 先存原文再提取品牌，别只存提取结果 |
| `citations[].cited` | 真是用进回答，假是只列出；算引用率只数真的 |
| `products` | 千问、豆包的购物题常常只给商品卡，不看这一列会漏掉推荐 |
| `status` | 没采到的单列，不能算成“没提到” |
| `evidence.captured_at` | 采集时间是 UTC，按天出报表先换成北京时间 |

## 每天跑之前想清楚两件事

- **编号怎么起。** `idempotency_key` 用“客户加日期”。脚本断了用同一个编号再跑，拿回的是同一批，不会重复收费。
- **每题问几次。** AI 每次回答都会变，只问一次看不出涨跌，先每题 3 次。

想直接用现成的，看[开源的 GEO 监测系统](open-source-geo-monitor.md)，数据就是这样接的。

相关：[千问 App 回答怎么采](qwen-app-answers.md) · [DeepSeek App 回答怎么采](deepseek-app-answers.md) · [豆包 App 回答怎么采](doubao-app-answers.md) · [按入口查单价](../platforms/README.md)
