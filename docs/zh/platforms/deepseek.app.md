# DeepSeek App 回答采集接口（`deepseek.app`）

用 AskCrawl 在 DeepSeek App 里提问：返回回答原文（JSON）。可区分引用和仅列出，检索词需开深度思考，截图可选。基础版每条 `$0.0221`（约 ¥0.148），每千条 `$22.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "deepseek.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，13 条来源只列 2 条：

```json
{
  "engine": "deepseek.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心原则是**优先选纯物理防晒**（成分主要为氧化锌、二氧化钛），并避开酒精、香精及刺激性防腐剂。物理防晒像给皮肤穿了一层“反射衣”，刺激性低，更适合屏障脆弱的皮肤。\n\n不过，如果某款化学防晒你长期用着没问题，也不必完全排斥；但若正处于泛红、刺痛等敏感发作期，纯物理防晒是更稳妥的选择。\n\n### 几款敏感…",
  "citations": [
    {
      "position": 1,
      "title": "日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝 - 2026日本LDK防曬實測出爐！這款$44開架防曬奪冠：敏感肌可用又不脫妝",
      "site_name": "U Beauty 美容資訊網站",
      "cited": true
    },
    {
      "position": 2,
      "title": "图文详情——科普中国资源服务",
      "site_name": "科普中国",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0221`（约 ¥0.148）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 9 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 64 秒内，九成在约 4 分钟内。

## 能选什么

- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。打开后才返回 AI 搜过的词。
- **截图**：基础版，用 `screenshot=True` 请求手机上打开的官方分享页截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0412`。超过试用单条上限，需先充值。

## 适合做什么

- 看 App 和网页的差别

## 同一家的其他入口

- [DeepSeek 官方接口](deepseek.api.md)：官方接口，每条 `$0.0064`。
- [DeepSeek 网页](deepseek.web.md)：网页，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/deepseek-cited-sources.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/deepseek-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek.app) · 2026-12-28 · [English](../../en/platforms/deepseek.app.md)
