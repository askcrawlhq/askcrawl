# 怎么批量抓取 DeepSeek 联网搜索回答里引用了哪些网页？

用 AskCrawl 的 `deepseek.app`、`deepseek.web` 或 `deepseek.api`，给它问题，分别取手机、网页或官方接口的回答和引用来源。基础价依次为每条 `$0.0221`、`$0.0191`、`$0.0064`。不用自己的 DeepSeek 账号，没采到不收费。

[网页样例](https://www.askcrawl.com/samples/deepseek.web.json)于 2026-12-22 采集，家用净水器这题列出 21 条来源，8 条 `cited: true`，13 条 `false`。`null` 或缺失保留为未知。先按来源位置数，再去掉页内定位按网址去重。

## 跑起来

**3 题在 App 和官方接口各问一次，合计最高 `$0.0855`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。试用每条含附加项最多 `$0.03`。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek-cited-sources#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek-cited-sources
```

```python
from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["小户型适合买什么扫地机器人？", "敏感肌用什么防晒霜比较好？", "小团队做项目管理用什么软件？"],
           engines=["deepseek.app", "deepseek.api"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0855" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0855", idempotency_key="docs-deepseek-sources-1")
used = [c for c in run.citations() if c.get("cited") is True]   # 只数明确引用
print(len(run.answered), "条回答，搜到", len(run.citations()), "个来源，用进回答", len(used), "个，花费 $" + run.charged)
for site, n in Counter(urlsplit(c["url"]).netloc.removeprefix("www.") for c in used).most_common(8):
    print(n, site)
for c in used[:3]:
    print(c["engine"], c["title"], c["url"])
```

2026-12-23 的输出，花费取自当次接口返回，最终结算以账单为准。

```text
6 条回答，搜到 72 个来源，用进回答 45 个，花费 $0.0855
3 ubeauty.com.hk
3 softwareadvice.com
2 notebookcheck-cn.com
2 electrolux.com.tw
2 health.clevelandclinic.org
2 bella.tw
2 au.pcmag.com
2 51testing.com
deepseek.app 上下水版 2999 → 799 元：科沃斯全能基站扫拖机器人“地宝 mini2”直降 https://m.ithome.com/html/1035352.htm#1
deepseek.app 几乎能扫到每个角落的超紧凑扫拖机器人：Lefant L12 Pro 评测 https://www.notebookcheck-cn.com/Lefant-L12-Pro.1461399.0.html#1
deepseek.app 科沃斯 ECOVACS mini 全能掃拖機器人-藍色 燦坤線上購物 http://www.cdn-tkec.tw/product/270448?aid=23940&cid=124485&hid=127260#1
```

这份表按来源出现次数排名，重复网址可能多次进入计数。扩到整批题目前，先按实际题量和端号重新报价，确认后更新 `max_price` 和请求编号。

## 核对手机端推荐和分省来源，分别用哪个入口？

对照手机端用 `deepseek.app`，分省选 [`deepseek.web`](../platforms/deepseek.web.md) 的 `region`。`deepseek.api` 可给模型广州、成都这样的城市提示，不能据此确认实际出口。网页和 App 都要开 `thinking=True` 才能取检索词。用上才加 `$0.0191`，不加图时每条最高分别 `$0.0382`、`$0.0412`，需要先充值（`$10` 起，充值余额不过期）。

| | `deepseek.app` | `deepseek.api` |
|---|---|---|
| 是谁看到的 | 手机上的用户 | 调接口的程序 |
| 有引用标记 | 标 | 标 |
| 搜索词 | 打开深度思考才有 | 有 |
| 图片和官方分享链接 | 可加官方分享页截图和链接，截到才加 `$0.0191`，仅加图最高 `$0.0412`，需充值 | — |
| 每条 | `$0.0221` | `$0.0064` |

2026 年 12 月 10 日我们拿 24 道题同时问两边：引用的网址重合 16%，App 自己问两次重合 24%。所以看用户看到什么采 App，每题至少问两次再合并；自己产品接的是 DeepSeek 接口，就采 `deepseek.api`。

| 事项 | 自己写程序 | 用 AskCrawl |
|---|---|---|
| 条件 | 分开管理手机、浏览器、接口配置 | 传入口和 `thinking`，无需个人账号 |
| 变动 | 自己追踪页面和格式 | AskCrawl 维护采集，按 `citations` 读取 |
| 同题各一次 | 核算调用、设备和维护 | 三端基础合计 `$0.0476` |

给助手的话是“按题和入口列明标引条数、去重网页数和主机名。给我看原网址，保留未联网和状态未知的行”。

2026-12-28 核价 · [官网网页入口](https://www.askcrawl.com/zh/engines/deepseek-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek-cited-sources)

## 查自己的文章有没有被引用

`client.check_citations([run.job_id], ["https://你的网址"])` 免费核对已有回答。查公众号时还要[给出原标题并核实转载](yuanbao-wechat-sources.md)，按 `cited` 区分引用、仅列出和未知。

相关：[DeepSeek App](../platforms/deepseek.app.md) · [DeepSeek 官方接口](../platforms/deepseek.api.md) · [数竞品被推荐几次](count-competitor-recommendations.md)
