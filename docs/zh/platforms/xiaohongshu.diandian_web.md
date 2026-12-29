# 小红书点点（网页）回答采集接口（`xiaohongshu.diandian_web`）

用 AskCrawl 在小红书点点（网页）里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.2113`（约 ¥1.4），每千条 `$211.30`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "xiaohongshu.diandian_web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-12-22 采的真实回答，正文截短，4 条来源只列 2 条：

```json
{
  "engine": "xiaohongshu.diandian_web",
  "prompt": "石头和科沃斯的扫地机器人哪个好？",
  "status": "answered",
  "text": "两家都是第一梯队，没有绝对的好坏，主要看你家的情况更侧重什么。\n\n#### 🧹 核心差异\n\n- **避障和路径规划：石头更强。** 石头在3D结构光+AI识别上积累更深，家具多的户型、杂物密集的环境里识别和绕行更精准，路径规划也更工整。有个两台都买了的用户说科沃斯会出现漏扫，通过重新划分区域才能解决；而石头对新家具有更…",
  "citations": [
    {
      "position": 1,
      "title": "无广｜石头VS科沃斯自用评测（附注意事项）",
      "site_name": "小红书",
      "cited": null
    },
    {
      "position": 2,
      "title": "全网爆火扫拖机器人二选一",
      "site_name": "小红书",
      "cited": null
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.2113`（约 ¥1.4）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。基础版已超出单条上限，采自己的题需先充值。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 80 秒内，九成在 80 秒内（2026-12-22 测 2 条）。

## 能选什么

- **截图**：基础版，用 `screenshot=True` 请求截图。截到才另收 `$0.0191`。仅加图时每条最高 `$0.2304`。超过试用单条上限，需先充值。

## 适合做什么

- 要小红书网页截图时用

## 同一家的其他入口

- [小红书点点](xiaohongshu.diandian.md)：平台内，每条 `$0.1057`。
- [小红书点点（App）](xiaohongshu.diandian_app.md)：手机 App，每条 `$0.2113`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/xiaohongshu-diandian-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-xiaohongshu.diandian_web) · 2026-12-28 · [English](../../en/platforms/xiaohongshu.diandian_web.md)
