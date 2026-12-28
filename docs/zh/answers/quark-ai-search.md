# 怎么拿到夸克 AI 搜索引用了哪些网页？

用 AskCrawl 的 `quark.search`，给它问题，返回夸克 AI 搜索的回答、检索词和带引用标记的来源，每条 `$0.0191`。夸克对话用 `quark.chat`，同价。两个入口都无需你登录夸克，没采到不收费。拒答和无回答按所选档位计费，见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-quark-ai-search#topup)。

要复核客户的文章有没有用上，先看他指的是搜索框还是对话。两份结果都可能写着“参考来源”，能交付的证据却不同。两端都能用 `region="广东"` 选省。`screenshot=True` 时搜索入口只截回答部分，对话入口还可带平台分享链接。仅加图时，两个入口的单条上限均为 `$0.0382`，超过试用单条 `$0.03` 的限制，需先充值（`$10` 起，充值余额不过期）。先查[带图上限](../platforms/quark.chat.md)。

## 同一句问题，间隔十秒的两份结果

2026 年 11 月 29 日，问“扁平足适合穿什么跑步鞋？”。先看表里最后一列，再决定给客户哪份。

| 来自哪里 | 采集时间 UTC | 检索词 | 列出的网址条数 | 正文引用 |
|---|---|---:|---:|---|
| 夸克 AI 搜索 | 14:23:32 | 2 | 17 | 7 条明确引用，10 条仅列出 |
| 夸克对话 | 14:23:42 | 2 | 8 | 8 条均未知 |

这两条适合检验程序会不会把未知算成零。记录里的地区没有对齐，不能据此判断哪个入口更常引用文章。

## 把来源按三种状态统计

装好 `python3 -m pip install askcrawl==0.4.4` 后运行这一段。它只读公开样例，花费 `$0`。

```python
from collections import Counter
from askcrawl import AskCrawl, DEMO_KEY

ac = AskCrawl(api_key=DEMO_KEY, max_retries=0)
job = "00000000-0000-4000-8000-0000000de300"
for a in ac.answers(job):
    if a["engine"] not in {"quark.search", "quark.chat"}:
        continue
    counts = Counter()
    for src in a["citations"] or []:
        flag = src.get("cited")
        state = "引用" if flag is True else "仅列出" if flag is False else "未知"
        counts[state] += 1
    print(a["engine"], dict(counts))
```

2026-12-28 读取公开样例的输出。

```text
quark.search {'仅列出': 10, '引用': 7}
quark.chat {'未知': 8}
```

若客户给了公众号文章，先[用网址和原标题一起核对](yuanbao-wechat-sources.md)。其他网页保留原链接，另去掉 `#` 后的页内定位再精确比较。相同域名下的新闻、首页和客户文章要分开。链接带查询参数时，先确认参数是否指向不同文章，再决定是否合并。

给助手的话是“把我的文章和来源逐条对网址，输出原链接、位置和正文引用状态，把同站不同篇的结果另列”。

[逐端查引用字段](../reference/README.md) · [核对客户报告](verify-ai-answers.md)

单价核对于 2026-12-28，见[夸克 AI 搜索](https://www.askcrawl.com/zh/engines/quark-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-quark-ai-search)与[夸克对话](https://www.askcrawl.com/zh/engines/quark-chat/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-quark-ai-search)。
