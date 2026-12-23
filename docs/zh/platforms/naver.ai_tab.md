# Naver AI Tab 回答采集接口（`naver.ai_tab`）

用 AskCrawl 在Naver AI Tab 里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.0021（约 ¥0.014），每千条 $2.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "naver.ai_tab", max_price="0.01", idempotency_key="naver-ai-tab-1")
answer = next(a for a in run if a["engine"] == "naver.ai_tab")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，6 条来源只列 2 条：

```json
{
  "engine": "naver.ai_tab",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "소규모 기업에는 **무료 기능과 협업 통합을 중시하면 Lark**, 마케팅과 영업을 함께 관리하려면 **HubSpot**, 확장성과 인공지능 기능을 원하면 **Salesforce**가 적합해요. 비용은 10인 이하 기준 계정당 월 약 1.5만 ~ 8만 원을 예상할 수 있으므로, 무료 또…",
  "citations": [
    {
      "url": "https://blog.naver.com/blogbox_/224469745212",
      "cited": true
    },
    {
      "url": "https://www.larksuite.com/ko_kr/blog/best-free-crm-software",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.0021（约 ¥0.014），完整版每条 $0.0047（约 ¥0.031），字段更多。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 95 条。
- 多久出结果：一半在 37 秒内，九成在 41 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 1 个。

## 适合做什么

- 韩国市场
- 完整版看 Naver 购物商品、折扣和配送

## 同一家的其他入口

- [Naver AI 概览](naver.ai_briefing.md)：网页，每条 $0.0021。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
