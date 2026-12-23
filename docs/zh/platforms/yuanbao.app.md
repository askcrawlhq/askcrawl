# 元宝 App 回答采集接口（`yuanbao.app`）

用 AskCrawl 在元宝 App 里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、商品卡（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("500元以内的降噪耳机哪款值得买？", "yuanbao.app", max_price="0.04", idempotency_key="yuanbao-app-1")
answer = next(a for a in run if a["engine"] == "yuanbao.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，28 条来源只列 2 条：

```json
{
  "engine": "yuanbao.app",
  "prompt": "500元以内的降噪耳机哪款值得买？",
  "status": "answered",
  "text": "500元内优先看**真无线入耳式**：地铁、公交的降噪上限更高。经常学习久坐，再考虑头戴式。\n\n按“便携通勤”和“久坐学习”两条路线选，下面四款都在预算内。\n\n## 一、地铁通勤、需要便携——真无线入耳式\n\n### 1. OPPO Enco Free4（通勤降噪首选）\n\n- **降噪与听感：** 自适应降噪对车厢低频有…",
  "citations": [
    {
      "url": "http://ningxiabao.com/a/202207/518537.html",
      "title": "闭眼买不亏 性价比最高的蓝牙耳机",
      "site_name": "宁夏宝",
      "cited": true
    },
    {
      "url": "http://mp.weixin.qq.com/s?src=11×tamp=1795971462&ver=7118&signature=tAqG-ep6408xOhTT7xuMVA5LdCkYpHJhfkq5ASloVXWvotD41w8T8Arteq7G9pWBxfcaKrviIsmXqhB-sPZRWubzGPRD8iKYJv9Lkvpweihm0uSsEJo5K8GWGvbmsR4r&new=1",
      "title": "500元选耳机:5款133到499,60dB降噪在档上",
      "site_name": "微信公众平台",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "OPPO Enco Free4",
      "price_text": "399",
      "seller": "OPPO京东自营旗舰店",
      "platform": "jd",
      "url": "https://item.jd.com/100266036816.html"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 63 秒内，九成在 83 秒内。

## 能选什么

- **深度思考**：`thinking=True`，用上了才加 $0.0191。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看 App 和网页的差别

## 同一家的其他入口

- [元宝网页](yuanbao.web.md)：网页，每条 $0.0191。
- [微信搜一搜 AI](wechat.ai_search.md)：手机 App，每条 $0.2113。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
