# DeepSeek App 回答采集接口（`deepseek.app`）

用 AskCrawl 在DeepSeek App 里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.0221（约 ¥0.148），每千条 $22.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("敏感肌用什么防晒霜比较好？", "deepseek.app", max_price="0.05", idempotency_key="deepseek-app-1")
answer = next(a for a in run if a["engine"] == "deepseek.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，13 条来源只列 2 条：

```json
{
  "engine": "deepseek.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心原则是**优先选纯物理防晒**（成分主要为氧化锌、二氧化钛），并避开酒精、香精及刺激性防腐剂。物理防晒像给皮肤穿了一层“反射衣”，刺激性低，更适合屏障脆弱的皮肤。\n\n不过，如果某款化学防晒你长期用着没问题，也不必完全排斥；但若正处于泛红、刺痛等敏感发作期，纯物理防晒是更稳妥的选择。\n\n### 几款敏感…",
  "citations": [
    {
      "url": "https://ubeauty.com.hk/beauty/skincare/20106042#1",
      "title": "日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝 - 2026日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝",
      "site_name": "U Beauty 美容資訊網站",
      "cited": true
    },
    {
      "url": "https://cloud.kepuchina.cn/h5/detail?id=7520575235934474240",
      "title": "图文详情——科普中国资源服务",
      "site_name": "科普中国",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

## 价格和时间

- 基础版每条 $0.0221（约 ¥0.148）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 9 条。
- 多久出结果：一半在 64 秒内，九成在约 4 分钟内。

## 能选什么

- **深度思考**：`thinking=True`，用上了才加 $0.0191。打开后才返回 AI 搜过的词。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看 App 和网页的差别

## 同一家的其他入口

- [DeepSeek 官方接口](deepseek.api.md)：官方接口，每条 $0.0064。
- [DeepSeek 网页](deepseek.web.md)：网页，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
