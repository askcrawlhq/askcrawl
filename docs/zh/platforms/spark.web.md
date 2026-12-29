# 讯飞星火网页回答采集接口（`spark.web`）

用 AskCrawl 在讯飞星火网页里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0634`（约 ¥0.425），每千条 `$63.40`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "spark.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "spark.web",
  "prompt": "成都春熙路附近的火锅店推荐几家，最好有团购套餐",
  "status": "answered",
  "text": "成都春熙路周边火锅选择很多，以下几家在本地口碑和团购性价比上都比较突出，供你参考：\n\n## 一、岳富贵老火锅（三倒拐街25号）\n这家是春熙路、太升南路商圈的老牌人气店，长期占据美团火锅人气榜前列，从春熙路地铁站步行约5分钟、太升南路地铁站B口约200米，逛完街步行可达，还提供免费行李寄存。\n\n- **特色**：主打\"老…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.sina.cn/gc/article/nkcwzty5131135.html",
      "title": "春熙路今晚去哪吃不踩坑?实测5家本地高分店，3类人群闭眼选+FAQ|春熙路美食|成都火锅推荐|不踩坑攻略|本地人常去|夜宵推荐_新浪新闻",
      "site_name": "sina",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://travel.voc.com.cn/news/202607/33313270.html",
      "title": "春熙路太古里逛完吃啥?岳富贵老火锅，人均80+不踩雷 - 娱乐 - 华声文旅 - 华声在线",
      "site_name": "travel.voc.com.cn",
      "cited": null
    }
  ],
  "search_queries": [
    "成都春熙路附近火锅店推荐 团购套餐",
    "成都春熙路太古里火锅店 人均 评价 团购",
    "成都春熙路商圈 热门火锅店 团购优惠 2026"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |
| `reasoning` | 平台展示出来的思考过程 | 了解 AI 怎么比较品牌 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.0634`（约 ¥0.425）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。基础版已超出单条上限，采自己的题需先充值。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 91 秒内，九成在约 2 分钟内（2026-12-22 测 5 条）。

## 能选什么

- 平台分享链接随回答提供，读 `evidence.share_url`。
- **深度思考**：`thinking=True`，不加价。

## 适合做什么

- 看品牌有没有被提到
- 看每次检索搜回了哪些网页

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/spark-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-spark.web) · 2026-12-28 · [English](../../en/platforms/spark.web.md)
