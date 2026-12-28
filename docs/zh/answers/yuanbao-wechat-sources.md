# 元宝给出的公众号文章，哪一篇真的被引用了？

用 AskCrawl 的 `yuanbao.app`，给它问题，返回手机端回答和每条来源的标题、网址、位置及引用标记，每条 `$0.0191`。可选元宝官方分享长图和平台分享链接，截到才另收 `$0.0191`，仅加图每条最高 `$0.0382`，超过试用单条 `$0.03` 上限，需先充值（`$10` 起，充值余额不过期）。不需要自己的元宝账号，没采到不收费。拒答和无回答按所选档位计费，见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-yuanbao-wechat-sources#topup)。

要按省复查，改用 [`yuanbao.web`](../platforms/yuanbao.web.md) 的 `region`，按 `conditions.actual` 另分组。平台的 `evidence.share_url` 指向这条回答，公众号文章地址在 `citations[].url`。

2026 年 11 月 29 日，AskCrawl 在元宝 App 问“500元以内的降噪耳机哪款值得买？”。28 条来源里，9 条标为引用。两条公众号来源里，第 1 位仅列出，第 3 位明确引用。只挑排在前面的那条，就会交错证据。

## 先按原标题找文章，再看引用标记

公众号文章常有几小时就变的临时链接。把手机复制的网址和文章原标题一起给出。网址对不上，也可能是同一篇文章。

装好 `python3 -m pip install askcrawl==0.4.4`。只读演示任务，费用 `$0`。这里按网址里的主机名精确筛选，避免其他网页把公众号链接写进参数时也被算进去。

```python
from urllib.parse import urlsplit
from askcrawl import AskCrawl, DEMO_KEY

ac = AskCrawl(api_key=DEMO_KEY, max_retries=0)
job = "00000000-0000-4000-8000-0000000de300"
a = next(r for r in ac.answers(job) if r["engine"] == "yuanbao.app")
for c in a["citations"] or []:
    parts = urlsplit(c.get("url") or "")
    if parts.hostname != "mp.weixin.qq.com":
        continue
    flag = c.get("cited")
    label = "正文引用" if flag is True else "仅列出" if flag is False else "未知"
    state = "临时链接" if parts.path == "/s" and parts.query.startswith("src=") else "待核正文"
    print(c["position"], label, c.get("title"), state)
```

2026-12-28 读取公开样例的输出。

```text
1 仅列出 500元选耳机:334元的Enco Free4比想象中能打 临时链接
3 正文引用 500元选耳机:5款133到499,60dB降噪在档上 临时链接
```

这份旧样例转写网址时误改了字符。上面按公众号主机名、路径和参数名识别临时链接，只展示标题和判读结果。不要由转写错误推断平台行为，也不要把临时参数贴进报告。

## 核对自己发表的文章

用自己的 AskCrawl Key 和已有任务号，按[文章核对文档](https://www.askcrawl.com/zh/docs/citation-check/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-yuanbao-wechat-sources)免费检查。下面的 `job_id`、`article_url` 和 `original_title` 分别填任务号、文章原网址和发布时的完整标题。SDK 会读完分页，核对本身不会发起新采集。

```python
from askcrawl import AskCrawl

client = AskCrawl()
job_id = input("已有任务号：").strip()
article_url = input("文章原网址：").strip()
original_title = input("文章原标题：").strip()
if not all([job_id, article_url, original_title]):
    raise SystemExit("请补齐任务号、网址和原标题")
report = client.check_citations([job_id], [{"url": article_url, "title": original_title}])
for match in report["matches"]:
    print(match["answer_id"], match["position"], match["matched_by"],
          match.get("title"), match.get("cited"))
```

- `matched_by` 表示怎么匹配到候选文章。值为 `title` 时，先看 `matches` 里的标题和网址，再到原文核对发文账号和正文，排除同名文章和转载。若链接过期且无法核对，单列待核。未匹配到时保留待核状态。
- 确认是原文后，另看 `cited`。`true` 是明确引用，`false` 是仅列出，`null` 或缺失是未知。要定位到具体句子，再用 `answer_id` 找到原答，核对编号和上下文。

## 已经有自己的记录表，怎么接

| 表中要填什么 | 自己操作时 | 接口对应项 |
|---|---|---|
| 题目和入口 | 记下原题、手机和会话 | `prompt`、`engine`、`conditions`，无需提交个人账号 |
| 哪篇被引用 | 用原标题和网址核实原文，再看标记 | `matched_by`、`title`、`position`、`cited` |
| 采集维护 | 界面变动后核对定位方法 | AskCrawl 维护提取，交表前复核空值 |
| 一次复查的开销 | 记录人力和设备成本 | 10 题各问一次，文字 `$0.191`，带图 `$0.382` |

给助手的话是“在元宝 App 的结果里按原标题和网址核对公众号文章，复核同名和转载，报告里只列标题和位置，分成正文引用、仅列出、未知三组，保留每行对应的题号”。

[核对凭证](verify-ai-answers.md) · [哪些入口能分辨引用](../reference/README.md)

价格和凭证类型核对于 2026-12-28，见[元宝 App](https://www.askcrawl.com/zh/engines/yuanbao-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-yuanbao-wechat-sources)。
