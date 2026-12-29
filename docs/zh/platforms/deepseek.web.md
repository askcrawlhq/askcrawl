# DeepSeek 网页回答采集接口（`deepseek.web`）

用 AskCrawl 在 DeepSeek 网页里提问：返回回答原文（JSON）。可区分引用和仅列出，检索词需开深度思考，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "deepseek.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，21 条来源只列 2 条：

```json
{
  "engine": "deepseek.web",
  "prompt": "家用净水器怎么选，推荐哪几款？",
  "status": "answered",
  "text": "选家用净水器，核心是先根据水质和需求确定技术路线（RO反渗透或超滤），再结合通量、水效和长期换芯成本来筛选具体型号。对于大多数以“龙头水直饮”为目标的家庭，**RO反渗透净水器是更稳妥的选择**。\n\n### 📝 先搞懂这几点，不容易选错\n\n**1. 技术路线：RO反渗透 vs. 超滤**\n这是最根本的分岔口，决定了你能…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.cqc.com.cn/www/col696/599357.html#1",
      "title": "如何选购净水机",
      "site_name": "中国质量认证中心",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://wap.yesky.com/dh/332/327332.shtml#1",
      "title": "净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选 - 净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选",
      "site_name": "天极网",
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
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `reasoning` | 平台展示出来的思考过程 | 了解 AI 怎么比较品牌 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 89 秒内，九成在约 2 分钟内（2026-12-22 测 40 条）。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。打开后才返回 AI 搜过的词。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看普通用户在网页上看到的回答
- 比较各省的回答

## 同一家的其他入口

- [DeepSeek 官方接口](deepseek.api.md)：官方接口，每条 `$0.0064`。
- [DeepSeek App](deepseek.app.md)：手机 App，每条 `$0.0221`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/deepseek-cited-sources.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/deepseek-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek.web) · 2026-12-28 · [English](../../en/platforms/deepseek.web.md)
