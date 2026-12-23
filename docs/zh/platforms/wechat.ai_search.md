# 微信搜一搜 AI 回答采集接口（`wechat.ai_search`）

用 AskCrawl 在微信搜一搜 AI 里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.2113（约 ¥1.4），每千条 $211.30，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("预算 2000 元左右的扫地机器人买哪款？", "wechat.ai_search", max_price="0.43", idempotency_key="wechat-ai-search-1")
answer = next(a for a in run if a["engine"] == "wechat.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，14 条来源只列 2 条：

```json
{
  "engine": "wechat.ai_search",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "2000元左右的预算，已经能买到各家品牌的**中高端主力机型**。选购时主要看两个核心差异：\n\n- **基站形态**：带“自动集尘”的基站通常较矮，适合塞进低矮缝隙；带“洗拖布/热水洗”的基站较高，但能免去手洗抹布的麻烦。\n- **防缠绕设计**：如果家里长发多或有宠物，优先选带**双机械臂贴边**或**主刷自动切割毛…",
  "citations": [
    {
      "url": "https://www.sohu.com/a/1088152237_122645061",
      "title": "扫地机器人真实评测:小米米家M40S双机械臂实测体验_储尘_地面_设计",
      "site_name": "搜狐网",
      "cited": true
    },
    {
      "url": "http://mp.weixin.qq.com/s?__biz=MzA4OTY1NjkxOQ==&mid=2247504398&idx=1&sn=76bc7816ab8f85ff613a4b40463e746e&chksm=91dd46a8bf6d36352981d225f1c2d2473d7b91dba63113e878bfc0a06ee3b90d543239bbc736#rd",
      "title": "2026年小米扫地机器人怎么选？5C、5、5Pro实测对比，差距到底在哪？",
      "site_name": "微信公众平台",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

## 价格和时间

- 基础版每条 $0.2113（约 ¥1.4）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 多久出结果：一半在约 9 分钟内，九成在约 43 分钟内（2026-12-22 测 8 条）。

## 能选什么

- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 看公众号文章有没有被微信的 AI 用上
- 看微信里推荐谁

## 同一家的其他入口

- [元宝网页](yuanbao.web.md)：网页，每条 $0.0191。
- [元宝 App](yuanbao.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
