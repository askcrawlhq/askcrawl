# 文心网页（可截图）回答采集接口（`ernie.web_screenshot`）

用 AskCrawl 在文心网页（可截图）里提问：返回回答原文、商品卡（JSON）。仅列出来源，是否引用未知，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "ernie.web_screenshot")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，26 条来源只列 2 条：

```json
{
  "engine": "ernie.web_screenshot",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "**2000 元档首选追觅 S50 Pro**，国补后约 **1998 元**，吸力、越障、加压拖地都齐全，门槛多、毛发多的家庭最合适。\n\n### 🏆 2000 元档主力机型对比\n\n- **追觅 S50 Pro**：国补后约 **1998 元**，双层越障可达 **6cm**，适合门槛多、养宠家庭。\n\n- **米家 5…",
  "citations": [
    {
      "position": 1,
      "url": "https://k.sina.com.cn/article_7879996114_1d5af32d206801oeb0.html",
      "title": "扫地机器人京东自营怎么选不踩坑？3档预算+5大品牌说清+FAQ|科沃斯|米家|自动化|旗舰|售后_新浪新闻",
      "site_name": "手机新浪网",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://k.sina.cn/article_7879849100_1d5acf48c06801qihk.html",
      "title": "扫地机器人京东自营扫拖洗一体自动怎么选？2026按预算四档推荐，2000到6000元档各有首选+FAQ|地毯|水箱|米家|地面|吸力_新浪新闻",
      "site_name": "手机新浪网",
      "cited": null
    }
  ],
  "products": [
    {
      "title": "追觅S50Pro扫地机器人6cm越障扫地洗拖一体洗地拖地一体机全自动扫拖一体水箱版高温灭菌",
      "price_text": "1900",
      "seller": "追觅京东自营旗舰店",
      "platform": "jd",
      "url": "https://item.jd.com/100190275456.html"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |
| `ads` | 广告位、广告主、文案和附加链接 | 看谁在 AI 回答旁边投广告 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 91 秒内，九成在约 2 分钟内（2026-12-22 测 40 条）。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 要截图或选省时用

## 同一家的其他入口

- [文心网页](ernie.web.md)：网页，每条 `$0.0021`。
- [百度 AI 搜索](baidu.ai_search.md)：网页，每条 `$0.00625`。
- [文心 App](ernie.app.md)：手机 App，每条 `$0.0221`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/ernie-web-screenshot/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-ernie.web_screenshot) · 2026-12-28 · [English](../../en/platforms/ernie.web_screenshot.md)
