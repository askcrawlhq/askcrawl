# 豆包 App 回答采集接口（`doubao.app`）

用 AskCrawl 在豆包 App 里提问：返回回答原文、商品卡（JSON）。可区分引用和仅列出，可取检索词，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "doubao.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "doubao.app",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步，首选**稳定支撑型跑鞋**，内侧带硬质支撑、后跟包裹牢固，能防止足弓塌陷、纠正足外翻，避免膝盖和足底受伤。\n\n### 一、选购要点\n1. 中底内侧有凸起支撑，顶住足弓不塌陷\n2. 后跟港宝要硬，跑步不晃脚踝\n3. 鞋楦偏宽，扁平足大多脚偏宽，不容易挤脚趾\n\n### 二、三款高性价比选择\n#### 1. 李宁…",
  "citations": [
    {
      "position": 1,
      "title": "7双稳定支撑跑鞋推荐 #跑步 #跑鞋 #跑鞋推荐 #稳定支撑 #鞋狗的日常",
      "site_name": "抖音",
      "cited": false
    },
    {
      "position": 2,
      "title": "扁平足&足外翻｜稳定支撑跑鞋选购攻略 如果你跟我一样是扁平足/低足弓，跑步还足外翻，这篇请收好👇\n\n跑了上百场马拉松、越野赛没受伤，除了力量训练，稳定支撑跑鞋是我穿最多的。下面6双亲测无广，对力线引导",
      "site_name": "抖音",
      "cited": false
    }
  ],
  "search_queries": [
    "扁平足适合的跑步鞋推荐",
    "扁平足跑鞋选购要点",
    "扁平足跑步鞋"
  ],
  "products": [
    {
      "title": "李宁烈骏9 ESSENTIAL男子跑鞋｜跑步鞋轻量回弹耐久运动鞋ARZV015",
      "price_text": "2??",
      "seller": "李宁旗舰店",
      "platform": "douyin"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |
| `live_rooms` | 直播间、账号、带货商品和销量原文 | 看直播带货有没有被推荐 |
| `local_deals` | 回答里推荐的店：人均、评价数、套餐和价格 | 看自己的店有没有被推荐、挂的是哪个套餐 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 72 秒内，九成在约 3 分钟内。

## 能选什么

- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看直播间和带货商品
- 看抖音商品和团购

## 同一家的其他入口

- [豆包网页](doubao.web.md)：网页，每条 `$0.0191`。
- [豆包网页（未登录）](doubao.web_signed_out.md)：网页，每条 `$0.00625`。
- [抖音 AI 搜](douyin.ai_search.md)：网页，每条 `$0.0253`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/doubao-app-vs-web.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/doubao-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao.app) · 2026-12-28 · [English](../../en/platforms/doubao.app.md)
