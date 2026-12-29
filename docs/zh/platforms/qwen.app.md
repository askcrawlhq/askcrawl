# 千问 App 回答采集接口（`qwen.app`）

用 AskCrawl 在千问 App 里提问：返回回答原文、商品卡（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "qwen.app")
print(answer["prompt"], answer["text"])
print([p.get("title") for p in answer["products"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短：

```json
{
  "engine": "qwen.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌挑防晒，核心就一条：**先看防晒剂类型，再看成分表干不干净**。我先帮你查一下现在在售的靠谱款。\n\n\n敏感肌挑防晒，逻辑其实很窄，抓住这几点基本不会踩雷：\n\n- **防晒剂类型是第一位**：认准**氧化锌、二氧化钛**这类纯物理防晒剂，它们只在皮肤表面成膜反射紫外线、不被吸收，是皮肤科公认的敏感肌、医美术后首选；…",
  "products": [
    {
      "title": "芳珂防紫外线防晒霜孕妇可用",
      "price_text": "115.5",
      "seller": "万宁官方海外旗舰店",
      "platform": "taobao"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 96 秒内，九成在约 6 分钟内。

## 能选什么

- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看引用了哪些网站
- 看淘宝商品

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 `$0.00625`。
- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 `$0.0191`。
- [夸克搜索](quark.search.md)：网页，每条 `$0.0191`。
- [夸克对话网页](quark.chat.md)：网页，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/qwen-answers.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/qwen-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen.app) · 2026-12-28 · [English](../../en/platforms/qwen.app.md)
