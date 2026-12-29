# Naver AI 概览回答采集接口（`naver.ai_briefing`）

用 AskCrawl 在 Naver AI 概览里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，要取检索词请[换入口](../reference/README.md#来源和检索词)，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0021`（约 ¥0.014），每千条 `$2.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "naver.ai_briefing")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "naver.ai_briefing",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "소규모 비즈니스에 가장 적합한 CRM 소프트웨어는 비즈니스의 특정 요구 사항, 예산, 성장 계획에 따라 달라지므로, 여러 옵션을 비교하여 선택하는 것이 중요합니다.\n\n### 주요 CRM 소프트웨어 비교\n\n| 소프트웨어 | 주요 강점 | 특징 |\n|---|---|---|\n| HubSpot…",
  "citations": [
    {
      "position": 1,
      "cited": null
    },
    {
      "position": 2,
      "cited": null
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.0021`（约 ¥0.014），完整版每条 `$0.0047`（约 ¥0.031），字段组合见[按字段查](../reference/README.md)。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 95 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 37 秒内，九成在 41 秒内。

## 能选什么

- **地区**：basic 固定国家 KR / full 固定国家 KR。按 `conditions.actual` 核对，未知留空。

## 适合做什么

- 韩国市场

## 同一家的其他入口

- [Naver AI Tab](naver.ai_tab.md)：网页，每条 `$0.0021`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/naver-ai-briefing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-naver.ai_briefing) · 2026-12-28 · [English](../../en/platforms/naver.ai_briefing.md)
