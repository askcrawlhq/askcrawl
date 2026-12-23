# 讯飞星火网页回答采集接口（`spark.web`）

用 AskCrawl 在讯飞星火网页里提问：给它问题，返回回答原文、引用来源、AI 搜过的词（JSON）。每条 $0.0634（约 ¥0.425），每千条 $63.40，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("成都春熙路附近的火锅店推荐几家，最好有团购套餐", "spark.web", max_price="0.13", idempotency_key="spark-web-1")
answer = next(a for a in run if a["engine"] == "spark.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "spark.web",
  "prompt": "成都春熙路附近的火锅店推荐几家，最好有团购套餐",
  "status": "answered",
  "text": "成都春熙路周边火锅选择很多，以下几家在本地口碑和团购性价比上都比较突出，供你参考：\n\n## 一、岳富贵老火锅（三倒拐街25号）\n这家是春熙路、太升南路商圈的老牌人气店，长期占据美团火锅人气榜前列，从春熙路地铁站步行约5分钟、太升南路地铁站B口约200米，逛完街步行可达，还提供免费行李寄存。\n\n- **特色**：主打\"老…",
  "citations": [
    {
      "url": "https://www.sina.cn/gc/article/nkcwzty5131135.html",
      "title": "春熙路今晚去哪吃不踩坑?实测5家本地高分店，3类人群闭眼选+FAQ|春熙路美食|成都火锅推荐|不踩坑攻略|本地人常去|夜宵推荐_新浪新闻",
      "site_name": "sina"
    },
    {
      "url": "https://travel.voc.com.cn/news/202607/33313270.html",
      "title": "春熙路太古里逛完吃啥?岳富贵老火锅，人均80+不踩雷 - 娱乐 - 华声文旅 - 华声在线",
      "site_name": "travel.voc.com.cn"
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
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |
| `reasoning` | 平台展示出来的思考过程 | 了解 AI 怎么比较品牌 |

## 价格和时间

- 基础版每条 $0.0634（约 ¥0.425）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 多久出结果：一半在 91 秒内，九成在约 2 分钟内（2026-12-22 测 5 条）。

## 能选什么

- **深度思考**：`thinking=True`，不加价。

## 适合做什么

- 看品牌有没有被提到
- 看每次检索搜回了哪些网页

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
