# 抖音 AI 搜索和小红书点点的回答，能用接口批量获取吗？

能。用 AskCrawl 的 `douyin.ai_search` 和 `xiaohongshu.diandian`：给一组问题，返回 AI 总结的回答原文；点点还返回列出的笔记链接。抖音 AI 搜每条 `$0.0253`（约 ¥0.170），小红书点点每条 `$0.1057`（约 ¥0.708）。

点点一条就超过试用单条 `$0.03` 的上限，即使余额够也要先充值（`$10` 起，充值余额不过期）。只试抖音可改为只问 `douyin.ai_search`，重新报价，确认后同步更新核对金额、费用上限和请求编号。

## 跑起来

**1 题 × 2 端，各问一次，合计最高 `$0.131`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-douyin-xiaohongshu-ai-search#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-douyin-xiaohongshu-ai-search
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["敏感肌用什么防晒霜比较好？"],
           engines=["douyin.ai_search", "xiaohongshu.diandian"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.131" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.131", idempotency_key="docs-douyin-xhs-1")
for a in run.answered:
    print("==", a["engine"], len(a["text"]), "字")
    print(a["text"][:150].replace("\n", " "))
    for c in (a["citations"] or [])[:3]:
        print("来源", c["title"], c["url"])
print("花费 $" + run.charged)
```

2026-12-23 的输出，花费取自当次接口返回，最终结算以账单为准。

```text
== douyin.ai_search 1092 字
敏感肌选择防晒霜的核心原则是：<mark>优先选纯物理防晒（含氧化锌/二氧化钛）或温和化学防晒，避开酒精、香精、色素、防腐剂</mark>，结合肤质和场景选款，脆弱期以“硬防晒”为主。    ### 一、按肤质选款（附具体推荐）   - **干敏皮**：选滋润纯物理防晒，避免拔干。     - 薇诺
== xiaohongshu.diandian 1174 字
敏感肌选防晒最怕刺激泛红，兼顾温和度与防晒力，这几款上脸比较安心：  1. **薇诺娜清透防晒乳**（37%人推荐，参考74人经验）  👍 **敏肌友好**：含马齿苋成分，温和无香精，泛红敏感期可用。  💦 **清爽质地**：乳液质地好推开，不油腻不假白。  ❗ **避坑**：适合日常通勤，叠加部分
来源 None https://www.xiaohongshu.com/explore/685e0aec000000000b01e5cc
来源 None https://www.xiaohongshu.com/explore/69848301000000001a0217b4
来源 None https://www.xiaohongshu.com/explore/69e1a9e2000000002103b3d2
花费 $0.131
```

点点的回答里直接写着“37%人推荐，参考74人经验”，笔记链接只能证明被列出，逐篇引用状态未知。需要引用标记时，按[点点 App](../platforms/xiaohongshu.diandian_app.md)的条件另行采集。

## 站内搜索也能一起查

想知道 AI 为什么这么答，把同一个词在平台里搜一遍：`client.quote_sites(...)` 先报价，`client.search_sites(...)` 一个词同时搜多个平台。做法见[站内搜索文档](https://www.askcrawl.com/zh/docs/site-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-douyin-xiaohongshu-ai-search)。

## 同类入口

| 入口 | 编号 |
|---|---|
| 小红书点点 App，可截图 | [`xiaohongshu.diandian_app`](../platforms/xiaohongshu.diandian_app.md) |
| 知乎直答 | [`zhihu.zhida`](../platforms/zhihu.zhida.md) |
| 微博智搜 | [`weibo.ai_search`](../platforms/weibo.ai_search.md) |
| 微信搜一搜 AI | [`wechat.ai_search`](../platforms/wechat.ai_search.md) |

相关：[抖音 AI 搜](../platforms/douyin.ai_search.md) · [小红书点点](../platforms/xiaohongshu.diandian.md)
