# 怎么证明采集来的 AI 回答是真的？

每条回答拿四样东西对：平台官方的分享链接、App 整屏截图、原始返回和它的校验值、采集时间。AskCrawl 在豆包、元宝、千问、DeepSeek、Kimi、文心的 App 里提问时，加 `screenshot=True`，这四样都有。客户点开分享链接，看到的就是那次对话。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("扁平足适合穿什么跑步鞋？", "doubao.app", max_price="0.10", idempotency_key="docs-verify-1", screenshot=True)
answer = run.answered[0]
proof = client.evidence(answer["id"])
print("采集时间", answer["evidence"]["captured_at"], "入口", answer["conditions"]["surface"])
print("原始返回", bool(proof["raw_url"]), "校验值", proof["sha256"][:16] + "…")
print("App 整屏截图", bool(proof["screenshot_url"]), "官方分享链接", bool(proof["share_url"]))
print("花费 $" + run.charged)
```

2026-12-23 实跑的输出：

```text
采集时间 2026-12-23T12:15:12.000Z 入口 app
原始返回 True 校验值 4d59da597cde4ae3…
App 整屏截图 True 官方分享链接 True
花费 $0.0382
```

豆包 App 一条 $0.0191，截图加 $0.0191，截到才收。

## 给客户看之前，自己先验一遍

1. **点开分享链接**，正文和交付的一字一句对。
2. **看截图**：正文、来源和交付的对不对得上。豆包、元宝等是 App 整屏，DeepSeek 是手机里打开的分享页。
3. **算校验值**：下载原始返回，`shasum -a 256 raw.json`，和 `sha256` 一致，说明文件没被改过。
4. **抽 5 道题自己在手机上问**：不会一字不差，看品牌和大意。同一道题每次回答本来就会变，2026 年 12 月 10 日 DeepSeek App 同题问两次，引用的网址只重合 24%。

第四步对不上时，先多问几次再下结论。

## 验收服务商的数据，问这几句

| 问什么 | 要看到什么 |
|---|---|
| 在哪问的 | 网页、App 还是官方接口，写在每条里 |
| 什么时候问的 | 每条都有时间，不是一个报告日期 |
| 没采到的怎么算 | 单独列出来，不算成“没提到” |
| 能不能抽查 | 任选一条，给分享链接或截图 |

回答、原始返回和截图保存 12 个月。规则见[证据和保存时间](https://www.askcrawl.com/zh/docs/evidence/)。

相关：[豆包 App 回答怎么拿](doubao-app-answers.md) · [给多个客户定期采](monitor-many-clients.md)
