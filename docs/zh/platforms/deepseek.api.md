# DeepSeek 官方接口回答采集接口（`deepseek.api`）

用 AskCrawl 在 DeepSeek 官方接口里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0064`（约 ¥0.043），每千条 `$6.40`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "deepseek.api")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "deepseek.api",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "针对小户型空间紧凑、家具腿多、杂物零散的特点，选购扫地机器人时**机身体积和基站占地**往往比极致吸力更关键。综合目前市面上的产品，**科沃斯地宝 mini** 是针对性很强的选择；如果看重静音与稳定性，**石头 G20** 也值得考虑。\n\n### 🥇 首选：科沃斯地宝 mini（专为小户型/窄缝设计）\n这款机器在尺寸…",
  "citations": [
    {
      "position": 1,
      "url": "https://jd.zol.com.cn/1263/12636405_all.html#p12636405_param",
      "title": "科沃斯mini扫拖机器人蓝色款",
      "site_name": "中关村在线",
      "cited": true
    },
    {
      "position": 2,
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
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0064`（约 ¥0.043）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 31 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 6 秒内，九成在 9 秒内。

## 能选什么

- **地区**：basic 给模型城市提示，非实际定位。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。

## 适合做什么

- 看 AI 每轮搜了什么、看到了谁、引用了谁

## 同一家的其他入口

- [DeepSeek 网页](deepseek.web.md)：网页，每条 `$0.0191`。
- [DeepSeek App](deepseek.app.md)：手机 App，每条 `$0.0221`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/deepseek-cited-sources.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/deepseek-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek.api) · 2026-12-28 · [English](../../en/platforms/deepseek.api.md)
