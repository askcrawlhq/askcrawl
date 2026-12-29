# 抖音 AI 搜回答采集接口（`douyin.ai_search`）

用 AskCrawl 在抖音 AI 搜里提问：返回回答原文（JSON）。检索词需开深度思考，截图可选。基础版每条 `$0.0253`（约 ¥0.170），每千条 `$25.30`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "douyin.ai_search")
print(answer["prompt"], answer["text"])
print(answer["search_queries"])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短：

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

- 基础版每条 `$0.0253`（约 ¥0.170）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 7 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 65 秒内，九成在 80 秒内。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。打开后才返回 AI 搜过的词。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0444`。超过试用单条上限，需先充值。

## 适合做什么

- 看哪些视频被用来回答

## 同一家的其他入口

- [豆包网页](doubao.web.md)：网页，每条 `$0.0191`。
- [豆包网页（未登录）](doubao.web_signed_out.md)：网页，每条 `$0.00625`。
- [豆包 App](doubao.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/douyin-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-douyin.ai_search) · 2026-12-28 · [English](../../en/platforms/douyin.ai_search.md)
