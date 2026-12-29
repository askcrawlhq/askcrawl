# 豆包网页回答采集接口（`doubao.web`）

用 AskCrawl 在豆包网页里提问：返回回答原文、商品卡（JSON）。可区分引用和仅列出，可取检索词，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "doubao.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "doubao.web",
  "prompt": "中小企业用什么CRM软件比较好？",
  "status": "answered",
  "text": "# 中小企业CRM推荐（国内SaaS为主，优先轻量、低成本、开箱即用）\n> 一句话选型原则：**小微企业优先SaaS云版本，不用自建服务器；销售团队小先试用免费版；工贸/有进销存需求，优先选能和订单库存打通的；在用金蝶/用友ERP，直接选同厂商CRM，数据打通最省事**\n\n## ✅ 国内主流CRM（最适合国内中小企业）…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.iesdouyin.com/share/video/7676408226384071988",
      "title": "还在纠结 CRM 客户管理系统怎么选？。一张表帮你对比市面上主流 6 款 CRM，不同行业直接抄作业！\n👉橙子 CRM，主打中小企业销售，批发零售、教培、线下门店、房产都能用。性价比高，上手简单，多平",
      "site_name": "抖音",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://www.iesdouyin.com/share/video/7701912483367243017",
      "title": "10款CRM横向对比，中小企业怎么选。选CRM，先看业务是否匹配，再看功能多少。\n\n这篇用两张对比表，整理10款CRM的市场定位、核心能力、突出优势、适用场景与选型提示，供中小企业对照参考。\n\n如果你",
      "site_name": "抖音",
      "cited": false
    }
  ],
  "search_queries": [
    "中小企业CRM软件推荐 2026",
    "中小企业CRM对比 便宜好用",
    "中小企业CRM软件怎么选"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在约 2 分钟内，九成在约 8 分钟内。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看品牌有没有被提到
- 看引用来源

## 同一家的其他入口

- [豆包网页（未登录）](doubao.web_signed_out.md)：网页，每条 `$0.00625`。
- [抖音 AI 搜](douyin.ai_search.md)：网页，每条 `$0.0253`。
- [豆包 App](doubao.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/doubao-web-batch.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/doubao-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao.web) · 2026-12-28 · [English](../../en/platforms/doubao.web.md)
