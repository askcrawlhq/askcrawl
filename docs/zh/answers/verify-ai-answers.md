# 怎么核对采集来的 AI 回答？

用 AskCrawl 的 `evidence` 对照采集时间、原始返回和校验值。先看端和档位，再选 `screenshot=True`。豆包、千问 App 可看整屏截图，元宝 App 给官方分享长图和平台分享链接，DeepSeek App 给手机上打开的官方分享页截图和链接。网页截图反映网页界面。只交付这次实际拿到的凭证。

## 跑起来

豆包 App 加截图超出试用单条 `$0.03` 的限制，需先充值（`$10` 起，充值余额不过期）。

**1 题在豆包 App 问一次，含截图，合计最高 `$0.0382`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-verify-ai-answers#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-verify-ai-answers
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["扁平足适合穿什么跑步鞋？"],
           engines=["doubao.app"], screenshot=True)
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0382" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0382", idempotency_key="docs-verify-1")
if not run.answered:
    raise SystemExit("没有可查正文，请核对任务状态和账单")
answer = run.answered[0]
proof = client.evidence(answer["id"])
print("采集时间", answer["evidence"]["captured_at"], "入口", answer["conditions"]["surface"])
print("原始返回", bool(proof["raw_url"]), "校验值", proof["sha256"][:16] + "…")
print("App 整屏截图", bool(proof["screenshot_url"]), "官方分享链接", bool(proof["share_url"]))
print("花费 $" + run.charged)
```

2026-12-23 的输出，花费取自当次接口返回，最终结算以账单为准。

```text
采集时间 2026-12-23T12:15:12.000Z 入口 app
原始返回 True 校验值 4d59da597cde4ae3…
App 整屏截图 True 官方分享链接 True
花费 $0.0382
```

豆包 App 一条 `$0.0191`，截图加 `$0.0191`，截到才收。元宝和 DeepSeek App 也按这个加价收，仅加图时每条最高分别为 `$0.0382` 和 `$0.0412`，都需先充值。

## 给客户看之前，自己先验一遍

1. **点开分享链接**，正文和交付的一字一句对。
2. **看截图**：正文、来源和交付的对不对得上。核对元宝长图时留意底部标识，别把它当成 App 整屏。
3. **算校验值**：下载原始返回，`shasum -a 256 raw.json`，和 `sha256` 一致，只能说明文件与留存版本一致。
4. **抽 5 道题自己在手机上问**：不会一字不差，看品牌和大意。同一道题每次回答本来就会变，2026 年 12 月 10 日 DeepSeek App 同题问两次，引用的网址只重合 24%。

第四步对不上时，先多问几次再下结论。

## 验收服务商的数据，问这几句

| 问什么 | 要看到什么 |
|---|---|
| 在哪问的 | 网页、App 还是官方接口，写在每条里 |
| 什么时候问的 | 每条都有时间，不是一个报告日期 |
| 没采到的怎么算 | 单独列出来，不算成“没提到” |
| 能不能抽查 | 列明哪些条目有分享链接或图片，供抽查 |

交付时记下采集日期。AskCrawl 对回答、原始返回和截图的保存期为 12 个月，长期留档请提前下载。详见[证据和保存时间](https://www.askcrawl.com/zh/docs/evidence/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-verify-ai-answers)。

相关：[豆包 App 回答怎么拿](doubao-app-answers.md) · [给多个客户定期采](monitor-many-clients.md)
