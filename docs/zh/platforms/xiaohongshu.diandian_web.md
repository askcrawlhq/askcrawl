# 小红书点点（网页）回答采集接口（`xiaohongshu.diandian_web`）

用 AskCrawl 在小红书点点（网页）里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.2113（约 ¥1.4），每千条 $211.30，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("石头和科沃斯的扫地机器人哪个好？", "xiaohongshu.diandian_web", max_price="0.43", idempotency_key="xiaohongshu-diandian-web-1")
answer = next(a for a in run if a["engine"] == "xiaohongshu.diandian_web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，4 条来源只列 2 条：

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

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.2113（约 ¥1.4）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 多久出结果：一半在 80 秒内，九成在 80 秒内（2026-12-22 测 2 条）。

## 能选什么

- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 要小红书网页截图时用

## 同一家的其他入口

- [小红书点点](xiaohongshu.diandian.md)：平台内，每条 $0.1057。
- [小红书点点（App）](xiaohongshu.diandian_app.md)：手机 App，每条 $0.2113。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
