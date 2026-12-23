# Naver AI 概览回答采集接口（`naver.ai_briefing`）

用 AskCrawl 在Naver AI 概览里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.0021（约 ¥0.014），每千条 $2.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "naver.ai_briefing", max_price="0.01", idempotency_key="naver-ai-briefing-1")
answer = next(a for a in run if a["engine"] == "naver.ai_briefing")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "naver.ai_briefing",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "소규모 비즈니스에 가장 적합한 CRM 소프트웨어는 비즈니스의 특정 요구 사항, 예산, 성장 계획에 따라 달라지므로, 여러 옵션을 비교하여 선택하는 것이 중요합니다.\n\n### 주요 CRM 소프트웨어 비교\n\n| 소프트웨어 | 주요 강점 | 특징 |\n|---|---|---|\n| HubSpot…",
  "citations": [
    {
      "url": "https://www.zoho.com/crm/small-business-crm-software?srcPlan=NewCRM&cxsrc_param=capabilities"
    },
    {
      "url": "https://www.larksuite.com/en_us/blog/best-crm-software"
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

## 同一家的其他入口

- [Naver AI Tab](naver.ai_tab.md)：网页，每条 $0.0021。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
