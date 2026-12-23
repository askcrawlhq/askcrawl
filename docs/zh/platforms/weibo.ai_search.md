# 微博智搜回答采集接口（`weibo.ai_search`）

用 AskCrawl 在微博智搜里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("扁平足适合穿什么跑步鞋？", "weibo.ai_search", max_price="0.04", idempotency_key="weibo-ai-search-1")
answer = next(a for a in run if a["engine"] == "weibo.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，6 条来源只列 2 条：

```json
{
  "engine": "weibo.ai_search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足选跑鞋的核心是**优先选择支撑型（稳定系）跑鞋**，利用足弓处的硬支撑结构抑制跑步时的过度内旋。选购时可认准亚瑟士、索康尼、美津浓等设有专门支撑产品线的品牌，并根据体重与跑量选择次顶级或顶级支撑款。\n\n具体建议如下：\n\n- **鞋型选择**：扁平足跑步时脚掌易过度向内塌陷，应选足弓内侧有加硬支撑、鞋底抗扭转性好的…",
  "citations": [
    {
      "url": "https://weibo.com/detail/5366167531164862",
      "title": "筠连发布",
      "site_name": "微博",
      "cited": true
    },
    {
      "url": "https://weibo.com/detail/5342039977756591",
      "title": "运动分子",
      "site_name": "微博",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 76 秒内，九成在约 9 分钟内（2026-12-22 测 7 条）。

## 能选什么

- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 热点类问题

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
