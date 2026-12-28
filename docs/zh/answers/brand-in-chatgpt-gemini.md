# ChatGPT 和 Gemini 都提到我的品牌，就能算两次推荐吗？

用 AskCrawl 的 `chatgpt.web` 和 `gemini.web`，给它相同的问题，分别返回网页回答和来源，基础档每条 `$0.0018` 和 `$0.00225`。无需自己的平台账号，没采到不收费。同一品牌在两条回答中出现，算两条提及。先按回答数点名，再看原句是否建议选购。两个品牌并列时，各自保留条件。拒答和无回答按所选档位计费，见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-brand-in-chatgpt-gemini#topup)。

## 同一品牌出现八次，该计几条

AskCrawl 在 2026 年 11 月 29 日留存的一条 Gemini 网页回答，问的是 200 美元以内的降噪耳机。正文里字符串 Sony 出现 8 次，Sennheiser 出现 6 次。计点名时两个品牌各得 1 条。首段同时给出两款，接着按偏好解释怎么选，不能用先后位置排出胜负。

装好 `python3 -m pip install askcrawl==0.4.4`，从公开样例里数出字符串出现次数和提及回答数。代码只读和报价，不创建任务。演示里的 ChatGPT 问的是跑鞋，两个例子分开用。

```python
import re
from askcrawl import AskCrawl, DEMO_KEY

ac = AskCrawl(api_key=DEMO_KEY, max_retries=0)
brands = {"chatgpt.web": ["Brooks", "ASICS"], "gemini.web": ["Sony", "Sennheiser"]}
job = "00000000-0000-4000-8000-0000000de300"
for a in ac.answers(job):
    if a["engine"] not in brands or a["status"] != "answered":
        continue
    for name in brands[a["engine"]]:
        hits = list(re.finditer(re.escape(name), a["text"], re.I))
        print(a["engine"], name, len(hits), int(bool(hits)))

q = ac.quote(["预算 200 美元以内，通勤降噪耳机有什么选择？"], list(brands), samples=3)
print(q["answers"], q["max_charge"])
```

2026-12-28 读取结果。每个品牌最后两列依次为原文命中次数和提及回答数。末行为同题另行报价，未采集。

```text
chatgpt.web Brooks 2 1
chatgpt.web ASICS 1 1
gemini.web Sony 8 1
gemini.web Sennheiser 6 1
6 0.01215
```

最后一行按同一题、两端各问三次报价，6 条合计最多 `$0.01215`。字符串搜索只用于找位置。碰到重名、只在链接里出现、先提后否或只在商品卡出现，回到原文分别标记。`brands` 在这里是本地查找词，题目里没有写品牌。

## 交给客户的两行怎么填

把题号、入口、题目、地区、登录状态、轮次和回答编号一并留存。每个品牌在同一回答里最多计一次。按入口分别写出计划几条、拿到正文几条、提及几条、明确建议几条、有条件建议几条。两边都有正文且条件相同的部分另做对照。

例如一端三次都有正文，另一端只回来两次。能配对的最多两次。空缺的那次保留缺件原因。不要用演示里的两个不同问题算品牌输赢。

给助手的话是“列出提及品牌的原句和适用条件，区分明确建议、有条件建议、仅提及和劝退。把无法判断的留给我看”。

[竞品推荐怎么数](count-competitor-recommendations.md) · [看 Gemini 来源](gemini-answers-and-sources.md) · [同题四端周报实测](../../en/answers/track-brand-mentions.md)

2026-12-28 核过 [ChatGPT](https://www.askcrawl.com/zh/engines/chatgpt-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-brand-in-chatgpt-gemini) 和 [Gemini](https://www.askcrawl.com/zh/engines/gemini-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-brand-in-chatgpt-gemini) 的基础价。
