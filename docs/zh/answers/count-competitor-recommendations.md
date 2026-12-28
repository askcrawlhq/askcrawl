# 怎么查竞品在豆包和 DeepSeek 里被推荐了多少次？

用 AskCrawl 把同一道不带品牌名的题在豆包、DeepSeek 里问很多次，`recommendations()` 直接列出 AI 推荐了谁、几条回答推荐。下面这道题在两个 App 各问 5 次，花 `$0.206`（约 ¥1.4）。

这轮超过新账户的 `$0.20` 试用额度，要先充值（`$10` 起，充值余额不过期）。只用试用额度且还剩至少 `$0.1648` 时，可改为 `samples=4`，共 8 条，先按相同参数报价。将报价核对值也改为 `"0.1648"`，用 `max_price="0.1648"` 和新的请求编号提交，结果条数与下方不同。两种方案选一种。

## 跑起来

**1 题 × 2 个 App × 5 次，合计最高 `$0.206`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。试用每条含附加项最多 `$0.03`。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-count-competitor-recommendations#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-count-competitor-recommendations
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["家用咖啡机怎么选，有哪些推荐？"],
           engines=["doubao.app", "deepseek.app"], samples=5)
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.206" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.206", idempotency_key="docs-competitors-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for each in run.recommendations()[:8]:           # AI 推荐了谁，几条回答推荐
    print(each["name"], each["count"], each["engines"])
for row in client.visibility([run.job_id], brand="美的")["rows"]:
    rate = row["mention_rate"]
    print(row["engine"], f"美的 {rate['count']}/{rate['sample_size']}，95% 区间 {rate['low']:.0%}–{rate['high']:.0%}")
```

2026-12-23 的输出，花费取自当次接口返回，最终结算以账单为准。

```text
10 条回答，花费 $0.206
德龙 8 ['deepseek.app', 'doubao.app']
艾摩客 7 ['doubao.app', 'deepseek.app']
飞利浦 6 ['doubao.app', 'deepseek.app']
百胜图 5 ['deepseek.app']
美的 4 ['doubao.app', 'deepseek.app']
露茉 4 ['doubao.app', 'deepseek.app']
珀洛克 4 ['doubao.app', 'deepseek.app']
小米 4 ['deepseek.app']
deepseek.app 美的 3/5，95% 区间 23%–88%
doubao.app 美的 1/5，95% 区间 4%–62%
```

`recommendations()` 会把 AI 说出的名字都列出来，你没想到的对手也在里面。数推荐和算提及率都不另收费。

## 要问几次

2026-12-22，豆包网页在 [29 个省级地区](https://www.askcrawl.com/zh/research/ai-by-province/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-count-competitor-recommendations)各问 1 次“家用咖啡机怎么选，有哪些推荐？”。29 条回答里，德龙、飞利浦、雀巢各出现 29 次，美的出现 15 次，29 份品牌名单各不相同。地区在变化，不能把这批结果当成同一条件下重复 29 次，也不能由此认定是地区造成了差异。

看同一条件下的波动，先固定题目、入口、地区、登录态和采集窗口。上面同一品牌在两个 App 的提及分别为 3/5 和 1/5，95% 区间分别为 23%–88% 和 4%–62%。这两组只适合初筛。报告里列出实际分母和区间。若区间仍跨过会改变决策的界线，按预算补采，或保留“暂时无法区分”的结论。跨期比较还要对齐题集和采集条件。

## 数的时候别数错

- **提到不等于推荐。** 要看推荐，用 `run.judgments(["美的", "德龙"])`，每条回答给出推荐、只提到还是劝退，附原句。
- **顺序和推荐分开记。** 豆包按类型列品牌时，先写哪一类就会影响提及顺序。要判断它更推荐谁，回到原句核对。
- **豆包和 DeepSeek 分开算**，网页和 App 也分开算。

## 每周自动看一次

不写代码的话，`npx ai-visibility-tracker demo` 先看一份成品报告，再换成自己的品牌。写代码就用 `create_monitor`，按天或按周跑同一组题，自己设每月上限。

相关：[豆包 App 回答怎么拿](doubao-app-answers.md) · [给多个客户定期采](monitor-many-clients.md) · [DeepSeek 引用了谁](deepseek-cited-sources.md)
