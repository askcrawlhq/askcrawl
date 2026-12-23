# 文心网页回答采集接口（`ernie.web`）

用 AskCrawl 在文心网页里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.0021（约 ¥0.014），每千条 $2.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "ernie.web", max_price="0.01", idempotency_key="ernie-web-1")
answer = next(a for a in run if a["engine"] == "ernie.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，21 条来源只列 2 条：

```json
{
  "engine": "ernie.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "**小户型首选科沃斯T80S**，8.6cm超薄机身能钻沙发床底，扫拖洗烘全自动，是50-80㎡最省心的选择。\n\n### 🏠 按面积分档推荐\n\n- **50㎡以下**：优先考虑手持洗地机，手动推一遍约10分钟，比扫地机更快更彻底。\n- **50-80㎡**：选**水箱版**扫地机，省下上下水套件费用约**500-800…",
  "citations": [
    {
      "url": "https://k.sina.cn/article_7880068963_1d5b04f6306801c9tm.html"
    },
    {
      "url": "https://baijiahao.baidu.com/s?id=1877111551923625306&wfr=spider&for=pc"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.0021（约 ¥0.014），完整版每条 $0.00625（约 ¥0.042），字段更多。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 95 条。
- 多久出结果：一半在 37 秒内，九成在 44 秒内。

## 适合做什么

- 看引用来源
- 完整版看检索词、追问和商品

## 同一家的其他入口

- [文心网页（可截图）](ernie.web_screenshot.md)：网页，每条 $0.0191。
- [百度 AI 搜索](baidu.ai_search.md)：网页，每条 $0.00625。
- [文心 App](ernie.app.md)：手机 App，每条 $0.0221。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
