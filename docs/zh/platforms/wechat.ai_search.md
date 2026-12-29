# 微信搜一搜 AI 回答采集接口（`wechat.ai_search`）

用 AskCrawl 在微信搜一搜 AI 里提问：返回回答原文（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.2113`（约 ¥1.4），每千条 `$211.30`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "wechat.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-12-22 采的真实回答，正文截短，14 条来源只列 2 条：

```json
{
  "engine": "wechat.ai_search",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "2000元左右的预算，已经能买到各家品牌的**中高端主力机型**。选购时主要看两个核心差异：\n\n- **基站形态**：带“自动集尘”的基站通常较矮，适合塞进低矮缝隙；带“洗拖布/热水洗”的基站较高，但能免去手洗抹布的麻烦。\n- **防缠绕设计**：如果家里长发多或有宠物，优先选带**双机械臂贴边**或**主刷自动切割毛…",
  "citations": [
    {
      "position": 1,
      "title": "扫地机器人真实评测:小米米家M40S双机械臂实测体验_储尘_地面_设计",
      "site_name": "搜狐网",
      "cited": true
    },
    {
      "position": 2,
      "title": "2026年小米扫地机器人怎么选？5C、5、5Pro实测对比，差距到底在哪？",
      "site_name": "微信公众平台",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.2113`（约 ¥1.4）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。基础版已超出单条上限，采自己的题需先充值。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在约 9 分钟内，九成在约 43 分钟内（2026-12-22 测 8 条）。

## 能选什么

- **截图**：基础版，用 `screenshot=True` 请求截图。截到才另收 `$0.0191`。仅加图时每条最高 `$0.2304`。超过试用单条上限，需先充值。

## 适合做什么

- 看公众号文章有没有被微信的 AI 用上
- 看微信里推荐谁

## 同一家的其他入口

- [元宝网页](yuanbao.web.md)：网页，每条 `$0.0191`。
- [元宝 App](yuanbao.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/wechat-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-wechat.ai_search) · 2026-12-28 · [English](../../en/platforms/wechat.ai_search.md)
