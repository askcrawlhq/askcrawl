# DeepSeek 网页回答采集接口（`deepseek.web`）

用 AskCrawl 在DeepSeek 网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("家用净水器怎么选，推荐哪几款？", "deepseek.web", max_price="0.04", idempotency_key="deepseek-web-1")
answer = next(a for a in run if a["engine"] == "deepseek.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，21 条来源只列 2 条：

```json
{
  "engine": "deepseek.web",
  "prompt": "家用净水器怎么选，推荐哪几款？",
  "status": "answered",
  "text": "选家用净水器，核心是先根据水质和需求确定技术路线（RO反渗透或超滤），再结合通量、水效和长期换芯成本来筛选具体型号。对于大多数以“龙头水直饮”为目标的家庭，**RO反渗透净水器是更稳妥的选择**。\n\n### 📝 先搞懂这几点，不容易选错\n\n**1. 技术路线：RO反渗透 vs. 超滤**\n这是最根本的分岔口，决定了你能…",
  "citations": [
    {
      "url": "https://wap.yesky.com/dh/332/327332.shtml#1",
      "title": "净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选 - 净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选",
      "site_name": "天极网",
      "cited": true
    },
    {
      "url": "https://www.sohu.com/a/911758968_120578424?scm=10001.325_13-325_13.0.0.5_32#1",
      "title": "家电选购指南之如何挑选净水器？",
      "site_name": "搜狐网",
      "cited": true
    }
  ],
  "search_queries": [
    "家用净水器 选购指南 关键参数",
    "家用净水器 品牌排名 口碑 2026",
    "家用净水器 推荐 高性价比 2026"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `reasoning` | 平台展示出来的思考过程 | 了解 AI 怎么比较品牌 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 89 秒内，九成在约 2 分钟内（2026-12-22 测 40 条）。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **深度思考**：`thinking=True`，用上了才加 $0.0191。打开后才返回 AI 搜过的词。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看普通用户在网页上看到的回答
- 比较各省的回答

## 同一家的其他入口

- [DeepSeek 官方接口](deepseek.api.md)：官方接口，每条 $0.0064。
- [DeepSeek App](deepseek.app.md)：手机 App，每条 $0.0221。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
