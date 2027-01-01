# 抖音 AI 搜索和小红书点点的回答，能用接口批量获取吗？

能。用 AskCrawl 的 `douyin.ai_search` 和 `xiaohongshu.diandian_app`：给一组问题，返回 AI 总结的回答原文；点点还返回列出的笔记链接。抖音 AI 搜每条 `$0.0253`（约 ¥0.170），小红书点点 App 每条 `$0.2113`（约 ¥1.416）。

点点一条就超过试用单条 `$0.03` 的上限，即使余额够也要先充值（`$10` 起，充值余额不过期）。只试抖音可改为只问 `douyin.ai_search`，重新报价，确认后同步更新核对金额、费用上限和请求编号。

## 跑起来

**1 题 × 2 端，各问一次，合计最高 `$0.2366`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-douyin-xiaohongshu-ai-search#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-douyin-xiaohongshu-ai-search
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["敏感肌用什么防晒霜比较好？"],
           engines=["douyin.ai_search", "xiaohongshu.diandian_app"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.2366" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.2366", idempotency_key="docs-douyin-xhs-2")
for a in run.answered:
    print("==", a["engine"], len(a["text"]), "字")
    print(a["text"][:150].replace("\n", " "))
    for c in (a["citations"] or [])[:3]:
        print("来源", c["title"], c["url"])
print("花费 $" + run.charged)
```

看[抖音 AI 搜样例](../platforms/douyin.ai_search.md)和[点点 App 样例](../platforms/xiaohongshu.diandian_app.md)。点点 App 用真机提问，能区分用进回答和仅检索到的笔记。要留网页截图，可选点点网页，截图费另计。

## 站内搜索也能一起查

想知道 AI 为什么这么答，把同一个词在平台里搜一遍：`client.quote_sites(...)` 先报价，`client.search_sites(...)` 一个词同时搜多个平台。做法见[站内搜索文档](https://www.askcrawl.com/zh/docs/site-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-douyin-xiaohongshu-ai-search)。

## 同类入口

| 入口 | 编号 |
|---|---|
| 小红书点点网页，可截图 | [`xiaohongshu.diandian_web`](../platforms/xiaohongshu.diandian_web.md) |
| 知乎直答 | [`zhihu.zhida`](../platforms/zhihu.zhida.md) |
| 微博智搜 | [`weibo.ai_search`](../platforms/weibo.ai_search.md) |
| 微信搜一搜 AI | [`wechat.ai_search`](../platforms/wechat.ai_search.md) |

相关：[抖音 AI 搜](../platforms/douyin.ai_search.md) · [小红书点点 App](../platforms/xiaohongshu.diandian_app.md)
