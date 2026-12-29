# 微博智搜回答采集接口（`weibo.ai_search`）

用 AskCrawl 在微博智搜里提问：返回回答原文（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "weibo.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，6 条来源只列 2 条：

```json
{
  "engine": "weibo.ai_search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足选跑鞋的核心是**优先选择支撑型（稳定系）跑鞋**，利用足弓处的硬支撑结构抑制跑步时的过度内旋。选购时可认准亚瑟士、索康尼、美津浓等设有专门支撑产品线的品牌，并根据体重与跑量选择次顶级或顶级支撑款。\n\n具体建议如下：\n\n- **鞋型选择**：扁平足跑步时脚掌易过度向内塌陷，应选足弓内侧有加硬支撑、鞋底抗扭转性好的…",
  "citations": [
    {
      "position": 1,
      "url": "https://weibo.com/detail/5366167531164862",
      "title": "筠连发布",
      "site_name": "微博",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://weibo.com/detail/5342039977756591",
      "title": "运动分子",
      "site_name": "微博",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 76 秒内，九成在约 9 分钟内（2026-12-22 测 7 条）。

## 能选什么

- **截图**：基础版，用 `screenshot=True` 请求截图。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 热点类问题

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/weibo-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-weibo.ai_search) · 2026-12-28 · [English](../../en/platforms/weibo.ai_search.md)
