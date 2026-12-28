# 怎么批量采集 DeepSeek App 的回答和引用网址？

用 AskCrawl 的 `deepseek.app`：给它问题，它在手机上的 DeepSeek App 里联网提问，返回回答原文和引用的网址，每条标明有没有用进回答，还能加 DeepSeek 官方分享页的截图和链接。不用你自己的 DeepSeek 账号，一次最多交 100 道题。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek-app-answers
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["给爸妈买血压计选哪种好？", "出差带的小型吹风机推荐哪款？"],
           engines=["deepseek.app"])
price = client.quote(**job)["max_charge"]          # 免费报价
if input(f"最多花 {price} 美元，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price=price, idempotency_key="deepseek-app-1")
for a in run.answered:
    used = [c for c in a["citations"] or [] if c["cited"]]
    print("==", a["prompt"], "列出", len(a["citations"] or []), "条，用进回答", len(used), "条")
    for c in used:
        print(c["published_at"], c["site_name"], c["url"])
run.to_csv("deepseek-app.csv")
```

2026-12-29 凌晨采到的结果，每题只列前 3 条，网址略去：

```text
== 给爸妈买血压计选哪种好？ 列出 12 条，用进回答 8 条
2026-01-05 同花顺财经
2026-03-02 海南省市场监督管理局
2025-05-29 央广网
== 出差带的小型吹风机推荐哪款？ 列出 12 条，用进回答 7 条
2026-10-01 HKTVmall
2026-10-29 IMTEST
2026-12-15 戴森線上商城
```

第二题是中文问的，用进回答的 7 条里有香港商城、德国测评站、《纽约时报》和联合早报。做国内市场的品牌别只盯国内媒体，这些页面也在替 DeepSeek 挑品牌。

## App、网页、官方接口，选哪个

| | `deepseek.app` | `deepseek.web` | `deepseek.api` |
|---|---|---|---|
| 是谁看到的 | 手机用户 | 网页用户 | 调接口的程序 |
| 引用标记 | 有 | 有 | 有 |
| 搜索词 | 开深度思考才有 | 开深度思考才有 | 有 |
| 选省份 | 不能 | 能 | 只能给城市提示 |

直接调 DeepSeek 官方接口代替 App 行不行？2026 年 12 月 10 日我们拿 24 道题同时问两边，引用的网址只重合 16%。App 自己问两次也只重合 24%，所以每道题至少问两次，再合在一起看。[方法和数据](https://www.askcrawl.com/zh/research/web-vs-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-deepseek-app-answers)

## 读结果时注意

- **算引用只数 `cited` 为 `true` 的。** 上面第一题列了 12 条，用上 8 条；按 12 条算会把没用上的站也算进去。
- **要搜索词，加 `thinking=True`。** 不开深度思考时 `search_queries` 是空的。
- **要证据，加 `screenshot=True`。** 返回 DeepSeek 官方分享页的截图和可以点开的链接，见[各家 App 的回答截图](app-answer-screenshots.md)。
- **DeepSeek 没有商品卡，** `products` 是空的，推荐了谁要从正文里数。

[单价和选项](../platforms/deepseek.app.md) · [按网站统计 DeepSeek 引用](deepseek-cited-sources.md) · [千问 App 回答怎么采](qwen-app-answers.md) · [豆包 App 回答怎么采](doubao-app-answers.md)
