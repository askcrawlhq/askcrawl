# Xiaohongshu Diandian Web answers API (`xiaohongshu.diandian_web`)

AskCrawl asks your question on Xiaohongshu Diandian Web and returns the full answer text and its sources as JSON. $0.2113 per answer, $211.30 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("石头和科沃斯的扫地机器人哪个好？", "xiaohongshu.diandian_web", max_price="0.43", idempotency_key="xiaohongshu-diandian-web-1")
answer = next(a for a in run if a["engine"] == "xiaohongshu.diandian_web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 4 sources shown:

```json
{
  "engine": "xiaohongshu.diandian_web",
  "prompt": "石头和科沃斯的扫地机器人哪个好？",
  "status": "answered",
  "text": "两家都是第一梯队，没有绝对的好坏，主要看你家的情况更侧重什么。\n\n#### 🧹 核心差异\n\n- **避障和路径规划：石头更强。** 石头在3D结构光+AI识别上积累更深，家具多的户型、杂物密集的环境里识别和绕行更精准，路径规划也更工整。有个两台都买了的用户说科沃斯会出现漏扫，通过重新划分区域才能解决；而石头对新家具有更…",
  "citations": [
    {
      "url": "https://www.xiaohongshu.com/explore/689e0af1000000001c007333?xsec_token=ABAlqGHZaiy1XfRguathRxuFWEA6fxwghFSzPywnANkzI=&xsec_source=pc_dots",
      "title": "无广｜石头VS科沃斯自用评测（附注意事项）",
      "site_name": "小红书"
    },
    {
      "url": "https://www.xiaohongshu.com/explore/6891bef9000000002502177a?xsec_token=ABBXpL7aPQDIRBOu85vtV3zY4zfUYtajvp3ZjWTTegabw=&xsec_source=pc_dots",
      "title": "全网爆火扫拖机器人二选一",
      "site_name": "小红书"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.2113 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- How long it takes: half within 80 s, 90% within 80 s (2 runs on 2026-12-22).

## Options

- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- Use it when you need a screenshot of the Xiaohongshu website

## Same company, other surfaces

- [Xiaohongshu Diandian](xiaohongshu.diandian.md): platform, $0.1057 per answer.
- [Xiaohongshu Diandian App](xiaohongshu.diandian_app.md): mobile app, $0.2113 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
