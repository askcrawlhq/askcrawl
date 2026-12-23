# 抖音 AI 搜回答采集接口（`douyin.ai_search`）

用 AskCrawl 在抖音 AI 搜里提问：给它问题，返回回答原文（JSON）。每条 $0.0253（约 ¥0.170），每千条 $25.30，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("敏感肌用什么防晒霜比较好？", "douyin.ai_search", max_price="0.06", idempotency_key="douyin-ai-search-1")
answer = next(a for a in run if a["engine"] == "douyin.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短：

```json
{
  "engine": "douyin.ai_search",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒霜核心原则：优先选**纯物理防晒**（氧化锌/二氧化钛，温和不渗透）或**温和化学防晒**（大分子防晒剂），避开酒精、香精、色素、矿物油及高刺激防腐剂（如羟基苯甲酸酯），优先含修护成分（马齿苋、神经酰胺等）的产品，结合场景选防晒指数（日常SPF30-40/PA+++，户外SPF50+/PA++++）。  \n…"
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.0253（约 ¥0.170）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 7 条。
- 多久出结果：一半在 65 秒内，九成在 80 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **深度思考**：`thinking=True`，用上了才加 $0.0191。打开后才返回 AI 搜过的词。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看哪些视频被用来回答

## 同一家的其他入口

- [豆包网页](doubao.web.md)：网页，每条 $0.0191。
- [豆包网页（未登录）](doubao.web_signed_out.md)：网页，每条 $0.00625。
- [豆包 App](doubao.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
