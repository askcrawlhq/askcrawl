# 怎么查竞品在豆包和 DeepSeek 里被推荐了多少次？

用 AskCrawl 把同一道不带品牌名的题在豆包、DeepSeek 里问很多次，`recommendations()` 直接列出 AI 推荐了谁、几条回答推荐。下面这道题在两个 App 各问 5 次，花 $0.206（约 ¥1.4）。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("家用咖啡机怎么选，有哪些推荐？", ["doubao.app", "deepseek.app"], samples=5,
                      max_price="0.25", idempotency_key="docs-competitors-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for each in run.recommendations()[:8]:           # AI 推荐了谁，几条回答推荐
    print(each["name"], each["count"], each["engines"])
for row in client.visibility([run.job_id], brand="美的")["rows"]:
    rate = row["mention_rate"]
    print(row["engine"], f"美的 {rate['count']}/{rate['sample_size']}，95% 区间 {rate['low']:.0%}–{rate['high']:.0%}")
```

2026-12-23 实跑的输出：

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

我们在豆包网页里把“家用咖啡机怎么选，有哪些推荐？”问了 29 次（2026-12-22）：德龙、飞利浦、雀巢次次出现，美的出现 15 次，29 条回答的品牌名单没有两条一样。所以：

| 想知道什么 | 每题问几次 |
|---|---|
| 竞品会不会出现 | 5 次起 |
| 出现率大概多少 | 30 次左右 |
| 比上次涨了还是跌了 | 每次 100 次起，或者多加几道同类题 |

`visibility()` 给的提及率带 95% 区间。两次的区间差得够远，再写“涨了”。

## 数的时候别数错

- **提到不等于推荐。** 要看推荐，用 `run.judgments(["美的", "德龙"])`，每条回答给出推荐、只提到还是劝退，附原句。
- **先出现不等于排第一。** 豆包常按类型往下讲，开头那类的牌子总在最前面。
- **豆包和 DeepSeek 分开算**，网页和 App 也分开算。

## 每周自动看一次

不写代码的话，`npx ai-visibility-tracker demo` 先看一份成品报告，再换成自己的品牌。写代码就用 `create_monitor`，按天或按周跑同一组题，自己设每月上限。

相关：[豆包 App 回答怎么拿](doubao-app-answers.md) · [给多个客户定期采](monitor-many-clients.md) · [DeepSeek 引用了谁](deepseek-cited-sources.md)
