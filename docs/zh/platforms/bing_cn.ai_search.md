# 必应国内版 AI 回答回答采集接口（`bing_cn.ai_search`）

用 AskCrawl 在必应国内版 AI 回答里提问：返回回答原文（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "bing_cn.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "bing_cn.ai_search",
  "prompt": "海信和 TCL 的电视哪个好？",
  "status": "answered",
  "text": "海信更适合看直播、综艺和老剧，TCL更适合玩游戏和追求高亮度HDR；若你家主要看卫视内容选海信U系列（如U8约7000元），若重度PS5/Xbox玩家选TCL X系列或Q系列（如X11约8500元）。\n一句话结论\n- 看直播/综艺/老剧为主：选海信。 其信芯H7/H7 Pro画质芯片对低码率信号修复明显。\n- 玩主机游…",
  "citations": [
    {
      "position": 1,
      "url": "https://cj.sina.com.cn/articles/view/7879777105/1d5abdb5106801tvfm",
      "title": "海信电视和TCL电视哪个好？2026实测3个维度讲透，选错真多花冤枉钱+FAQ",
      "site_name": "新浪财经",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://cj.sina.com.cn/articles/view/9096626040/21e337f7807201icye",
      "title": "TCL和海信的85寸，同价位哪个画质表现更好？",
      "site_name": "新浪财经",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在约 25 分钟内，九成在约 25 分钟内（2026-12-22 测 14 条）。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **截图**：基础版，用 `screenshot=True` 请求截图。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看必应国内版的回答引用了谁

## 同一家的其他入口

- [Copilot 聊天网页](copilot.web.md)：网页，每条 `$0.00415`。
- [Bing Copilot 搜索](bing.copilot_search.md)：网页，每条 `$0.0013`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/bing-cn-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-bing_cn.ai_search) · 2026-12-28 · [English](../../en/platforms/bing_cn.ai_search.md)
