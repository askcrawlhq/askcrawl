# 必应国内版 AI 回答回答采集接口（`bing_cn.ai_search`）

用 AskCrawl 在必应国内版 AI 回答里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("海信和 TCL 的电视哪个好？", "bing_cn.ai_search", max_price="0.04", idempotency_key="bing-cn-ai-search-1")
answer = next(a for a in run if a["engine"] == "bing_cn.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "bing_cn.ai_search",
  "prompt": "海信和 TCL 的电视哪个好？",
  "status": "answered",
  "text": "海信更适合看直播、综艺和老剧，TCL更适合玩游戏和追求高亮度HDR；若你家主要看卫视内容选海信U系列（如U8约7000元），若重度PS5/Xbox玩家选TCL X系列或Q系列（如X11约8500元）。\n一句话结论\n- 看直播/综艺/老剧为主：选海信。 其信芯H7/H7 Pro画质芯片对低码率信号修复明显。\n- 玩主机游…",
  "citations": [
    {
      "url": "https://cj.sina.com.cn/articles/view/7879777105/1d5abdb5106801tvfm",
      "title": "海信电视和TCL电视哪个好？2026实测3个维度讲透，选错真多花冤枉钱+FAQ",
      "site_name": "新浪财经",
      "cited": true
    },
    {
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
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在约 25 分钟内，九成在约 25 分钟内（2026-12-22 测 14 条）。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 看必应国内版的回答引用了谁

## 同一家的其他入口

- [Copilot 聊天网页](copilot.web.md)：网页，每条 $0.00415。
- [Bing Copilot 搜索](bing.copilot_search.md)：网页，每条 $0.0013。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
