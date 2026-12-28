# 千问的网页、可截图网页和 App，该从哪个入口取回答？

用 AskCrawl 的 `qwen.web`，给它问题，取千问网页回答、检索词和来源，每条 `$0.00625`。需要核对正文引用、选省或截图，用 `qwen.web_screenshot`。要看手机里的淘宝商品卡，用 `qwen.app`。后两者的基础价都是每条 `$0.0191`，截图另计。三个入口都不用提供自己的千问账号，没采到不收费。拒答和无回答按所选档位计费，见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen-answers#topup)。

## 看一下要交的那一列

| 客户要填的列 | 应留的字段 | 公开样例里实际出现过什么 |
|---|---|---|
| 模型搜过哪些词 | `qwen.web` 的 `search_queries` | 2026-11-29，小户型扫地机器人，2 个词、10 条来源，引用状态未知 |
| 哪一篇用进了正文 | `qwen.web_screenshot` 的 `citations[].cited` | 2026-12-22，预算 2,000 元的扫地机器人，7 条来源都标明引用 |
| 哪几款商品出现在手机里 | `qwen.app` 的 `products` | 2026-11-29，敏感肌防晒，4 张商品卡 |

第四种需求是让千问读一个完整网址。`qwen.web` 的问题限 1,000 字符，可写裸域名。要发完整网址也选 `qwen.web_screenshot`，可以只取文字。App 的商品卡别拿来填网页的来源列。

三条题目各不相同。拿它们检验字段读取即可。要看同一商品在两端的差异，把同一组问题交给两个入口，保留轮次、条件和返回时间。

## 验收商品卡时为什么还要留空值

装好 `python3 -m pip install askcrawl==0.4.4` 后读三份演示记录，费用 `$0`。

```python
from askcrawl import AskCrawl, DEMO_KEY

ac = AskCrawl(api_key=DEMO_KEY, max_retries=0)
job = "00000000-0000-4000-8000-0000000de300"
def count(value):
    return len(value) if isinstance(value, list) else None

for a in ac.answers(job):
    if a["engine"].startswith("qwen."):
        links = a.get("citations")
        used = None
        if links and all(isinstance(c.get("cited"), bool) for c in links):
            used = sum(c["cited"] is True for c in links)
        print(a["engine"], a["prompt"], count(a.get("search_queries")),
              count(links), used, count(a.get("products")))
```

2026-12-28 读取结果，题目后依次为检索词数、来源数、明确引用数、商品卡数。引用标记不全或没有来源时，这段代码保留 `None`。

```text
qwen.web 适合小户型的扫地机器人推荐哪款？ 2 10 None None
qwen.web_screenshot 预算 2000 元左右的扫地机器人买哪款？ 3 7 7 None
qwen.app 敏感肌用什么防晒霜比较好？ None 0 None 4
```

商品字段是空值，表示这份记录没有给出可数的商品列表。空数组才是可数的零张。两种情况都不能说明回答正文有没有提到品牌，查点名还得单独看 `text`。

## 自己维护网页采集时怎么换算

| 事项 | 自己的脚本 | AskCrawl |
|---|---|---|
| 入口 | 管理浏览器会话或手机 | 提交问题和入口编号，无需个人账号 |
| 选省和截图 | 保存界面设置、固定设备、留图 | `qwen.web_screenshot` 可传 `region="广东"`，要留图再加 `screenshot=True` |
| 页面改动 | 自己更新商品卡选择器 | AskCrawl 维护采集，程序读取 `products` |
| 成本 | 分摊机器、设备和维护 | 可截图网页仅加图超过试用单条 `$0.03` 上限，需先充值（`$10` 起，充值余额不过期），截到才另收 `$0.0191`。带图每条最高 `$0.0382`，30 条合计 `$1.146` |

给助手的话是“按我最终要交的字段选一个千问入口，打印一行演示值，再给 30 道题的免费报价，截图单列”。

[商品卡怎么读](app-product-cards.md) · [保存凭证](../reference/README.md)

2026-12-28 核过[网页](https://www.askcrawl.com/zh/engines/qwen-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen-answers)、[可截图网页](https://www.askcrawl.com/zh/engines/qwen-web-screenshot/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen-answers)和 [App](https://www.askcrawl.com/zh/engines/qwen-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen-answers)的单价与选项。
