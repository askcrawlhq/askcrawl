# 元宝 App 回答采集接口（`yuanbao.app`）

用 AskCrawl 在元宝 App 里提问：返回回答原文、商品卡（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "yuanbao.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，28 条来源只列 2 条：

```json
{
  "engine": "yuanbao.app",
  "prompt": "500元以内的降噪耳机哪款值得买？",
  "status": "answered",
  "text": "500元内优先看**真无线入耳式**：地铁、公交的降噪上限更高。经常学习久坐，再考虑头戴式。\n\n按“便携通勤”和“久坐学习”两条路线选，下面四款都在预算内。\n\n## 一、地铁通勤、需要便携——真无线入耳式\n\n### 1. OPPO Enco Free4（通勤降噪首选）\n\n- **降噪与听感：** 自适应降噪对车厢低频有…",
  "citations": [
    {
      "position": 1,
      "title": "500元选耳机:334元的Enco Free4比想象中能打",
      "site_name": "微信公众平台",
      "cited": false
    },
    {
      "position": 2,
      "title": "闭眼买不亏 性价比最高的蓝牙耳机",
      "site_name": "宁夏宝",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "OPPO Enco Free4",
      "price_text": "399",
      "seller": "OPPO京东自营旗舰店",
      "platform": "jd"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 63 秒内，九成在 83 秒内。

## 能选什么

- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求元宝官方分享长图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看 App 和网页的差别

## 同一家的其他入口

- [元宝网页](yuanbao.web.md)：网页，每条 `$0.0191`。
- [微信搜一搜 AI](wechat.ai_search.md)：手机 App，每条 `$0.2113`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/yuanbao-wechat-sources.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/yuanbao-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-yuanbao.app) · 2026-12-28 · [English](../../en/platforms/yuanbao.app.md)
