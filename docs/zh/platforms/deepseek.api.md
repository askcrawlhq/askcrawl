# DeepSeek 官方接口回答采集接口（`deepseek.api`）

用 AskCrawl 在DeepSeek 官方接口里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0064（约 ¥0.043），每千条 $6.40，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "deepseek.api", max_price="0.02", idempotency_key="deepseek-api-1")
answer = next(a for a in run if a["engine"] == "deepseek.api")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "deepseek.api",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "针对小户型空间紧凑、家具腿多、杂物零散的特点，选购扫地机器人时**机身体积和基站占地**往往比极致吸力更关键。综合目前市面上的产品，**科沃斯地宝 mini** 是针对性很强的选择；如果看重静音与稳定性，**石头 G20** 也值得考虑。\n\n### 🥇 首选：科沃斯地宝 mini（专为小户型/窄缝设计）\n这款机器在尺寸…",
  "citations": [
    {
      "url": "https://jd.zol.com.cn/1263/12636405_all.html#p12636405_param",
      "title": "科沃斯mini扫拖机器人蓝色款",
      "site_name": "中关村在线",
      "cited": true
    },
    {
      "url": "https://jd.zol.com.cn/1263/12631212.html",
      "title": "蓝色款科沃斯地宝mini扫地机器人超值特惠",
      "site_name": "中关村在线",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年适合小户型的扫地机器人推荐"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |

## 价格和时间

- 基础版每条 $0.0064（约 ¥0.043）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 31 条。
- 多久出结果：一半在 6 秒内，九成在 9 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 2 个。

## 适合做什么

- 看 AI 每轮搜了什么、看到了谁、引用了谁

## 同一家的其他入口

- [DeepSeek 网页](deepseek.web.md)：网页，每条 $0.0191。
- [DeepSeek App](deepseek.app.md)：手机 App，每条 $0.0221。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
