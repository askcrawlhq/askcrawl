# 同一道题，豆包 App 和网页版推荐的品牌差多少？

用 AskCrawl 的 `doubao.app` 和 `doubao.web` 分开数。两个入口都返回回答、检索词和可标明引用的来源，基础价各为每条 `$0.0191`。无需自己的豆包账号，采集失败免费。2026-12-22 问“500 元以内适合通勤的降噪耳机推荐哪款？”，OPPO 在网页的 3 条回答里都被推荐，在 App 的 3 条里都没被提到。拒答和无回答按所选档位计费，见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-app-vs-web#topup)。

**把六条凑成一个 50% 会漏掉这个差异。** 这是同一道题的六条记录，不能用它推算其他问题的差距。换个品牌也会得出不同结果。

## 从公开原文复算

直接在 Python 3 运行。只读 AskCrawl 的[公开记录](https://www.askcrawl.com/zh/guides/doubao-ranking/data.json)，无需注册，不发起采集。文件里有每条回答和人工读过原句后给的标记。OPPO 包含 Enco，苹果包含 iPhone 和 AirPods。

```python
import json
from urllib.request import urlopen

with urlopen("https://www.askcrawl.com/zh/guides/doubao-ranking/data.json") as response:
    data = json.load(response)
for name in ["OPPO", "漫步者", "苹果"]:
    for engine in ["doubao.app", "doubao.web"]:
        rows = [a for a in data["answers"] if a["engine"] == engine]
        marks = [next(b for b in a["brands"] if b["brand"] == name) for a in rows]
        print(name, engine, len(rows), sum(b["mentioned"] for b in marks),
              sum(b["recommended"] for b in marks))
```

2026-12-28 读取。最后三列依次为回答数、提到数、推荐数。

```text
OPPO doubao.app 3 0 0
OPPO doubao.web 3 3 3
漫步者 doubao.app 3 3 3
漫步者 doubao.web 3 3 3
苹果 doubao.app 3 0 0
苹果 doubao.web 3 2 0
```

网页第 1 条提到“苹果手机高码率协议受限”，第 3 条给出苹果用户选耳机的建议。这两处都可以核到品牌名，但推荐苹果耳机的次数是零。

## 换成自己的品类

| 要回答的问题 | 选哪个入口 | 对照时留什么 |
|---|---|---|
| 手机里推荐了哪款，商品卡在哪 | [豆包 App](../platforms/doubao.app.md) | 正文和 `products` 分列，需要留图可选 App 整屏截图 |
| 不同省份看到的推荐有何差别 | [豆包网页](../platforms/doubao.web.md) | 用 `region` 选省，按实际地区分组，未知单列 |
| 访客能搜到哪些网站 | [未登录网页](doubao-web-batch.md) | 单列这个入口的来源，是否用于正文记未知 |

按相同题面在 App 和网页各采 3 次，无附加项的合计上限为 `$0.1146`。先固定题目和品牌别名，再分别核对登录状态、地区、采集窗口和轮次。没有可比条件的两组只并排列数。

给助手的话可以这样写。“把同题回答按入口分开，每条只计一次。把只提到品牌的原句和推荐它的条件分别摘给我。”

2026-12-28 核价 · [官网原文和判读方法](https://www.askcrawl.com/zh/guides/doubao-ranking/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao-app-vs-web) · [批量采 App](doubao-app-answers.md) · [按字段选入口](../reference/README.md)
