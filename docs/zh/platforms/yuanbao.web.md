# 元宝网页回答采集接口（`yuanbao.web`）

用 AskCrawl 在元宝网页里提问：返回回答原文、商品卡（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "yuanbao.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，32 条来源只列 2 条：

```json
{
  "engine": "yuanbao.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步时容易**过度内旋**（脚踝向内塌），选跑鞋的核心是**支撑稳、后跟牢、鞋底不塌**。优先选带有内侧高密度支撑的稳定型跑鞋，避开一踩就陷的纯软底鞋。按日常慢跑和长距离训练为你挑选了几款口碑不错的代表款：\n\n## 一、日常慢跑与入门\n\n### 1. 索康尼 GUIDE 向导 17（首选，性价比高）\n\n- **支…",
  "citations": [
    {
      "position": 1,
      "title": "根据足弓选跑鞋",
      "site_name": "人民网",
      "cited": false
    },
    {
      "position": 2,
      "title": "选对鞋,走稳路:高弓足与扁平足的鞋具科学选择指南",
      "site_name": "北京保护健康协会官网",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "SAUCONY GUIDE 向导 17",
      "price_text": "511",
      "seller": "Saucony官方奥莱旗舰店",
      "platform": "jd"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在约 2 分钟内，九成在约 4 分钟内。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 按省份整理商品推荐，分列明确引用的网址和相关视频

## 同一家的其他入口

- [元宝 App](yuanbao.app.md)：手机 App，每条 `$0.0191`。
- [微信搜一搜 AI](wechat.ai_search.md)：手机 App，每条 `$0.2113`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/yuanbao-wechat-sources.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/yuanbao-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-yuanbao.web) · 2026-12-28 · [English](../../en/platforms/yuanbao.web.md)
