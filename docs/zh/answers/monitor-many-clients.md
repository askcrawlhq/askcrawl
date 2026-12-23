# 20 个客户、每家 10 个问题、6 个 AI 平台，怎么定期采集回答？

用 AskCrawl 一个脚本就够：每个客户提交一次任务，6 个平台一起问，结果写进一张表。20 × 10 × 6 是 1,200 条回答，用下面这 6 个平台一轮约 $12.67（约 ¥85），每周跑一次，一个月约 $51（约 ¥340）。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
import csv
from collections import defaultdict

from askcrawl import AskCrawl

CLIENTS = {  # 客户 → 品牌名和要问的题。20 个客户、每家 10 题也是这个写法
    "客户A": ("石头", ["小户型适合买什么扫地机器人？", "扫地机器人哪个牌子耐用？"]),
    "客户B": ("纷享销客", ["适合小公司的 CRM 有哪些？", "外勤销售团队用什么 CRM？"]),
}
ENGINES = ["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "deepseek.api", "yuanbao.web", "kimi.web"]

client = AskCrawl()
rows = []
for name, (brand, questions) in CLIENTS.items():
    run = client.ask_many(questions, ENGINES, max_price="0.20", idempotency_key=f"docs-clients-{name.encode().hex()}-1")
    hit = defaultdict(lambda: [0, 0])
    for a in run.answered:
        hit[a["engine"]][0] += brand in a["text"]
        hit[a["engine"]][1] += 1
    rows += [[name, brand, engine, f"{yes}/{n}"] for engine, (yes, n) in hit.items()]
    print(name, len(run.answered), "条回答，没采到", len(run.failed), "条，花费 $" + run.charged)
with open("clients.csv", "w", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerows([["客户", "品牌", "平台", "被点名"], *rows])
for row in rows:
    print(*row)
```

2026-12-23 实跑两个客户的输出：

```text
客户A 12 条回答，没采到 0 条，花费 $0.1267
客户B 11 条回答，没采到 0 条，花费 $0.1267
客户A 石头 doubao.web_signed_out 2/2
客户A 石头 qwen.web 2/2
客户A 石头 baidu.ai_search 2/2
客户A 石头 deepseek.api 1/2
客户A 石头 yuanbao.web 1/2
客户A 石头 kimi.web 1/2
客户B 纷享销客 doubao.web_signed_out 2/2
客户B 纷享销客 qwen.web 2/2
客户B 纷享销客 deepseek.api 1/2
客户B 纷享销客 yuanbao.web 2/2
客户B 纷享销客 kimi.web 2/2
客户B 纷享销客 baidu.ai_search 1/1
```

客户B 有 1 条是百度 AI 搜索那次没出现 AI 回答，记成 `no_answer`，单独看，不算成“没点名”。这种有结果的提问照常计费，没采到的才不收。

## 为什么一个客户一个任务

- **账算得清。** 每个任务都有 `charged`，直接知道这个客户花了多少。给终端客户分账可以带 `end_user`。
- **断了能接着跑。** `idempotency_key` 按客户写，重跑只会拿回同一批，不重复收费。
- **花不超。** `max_price` 是每个客户的上限，可能超过就不提交。
- **没采到的看得见。** 失败的条目留在 `run.failed`，写着原因，不收费，也不会悄悄少一条。

## 每条回答多少钱

| 平台 | 编号 | 每条 |
|---|---|--:|
| 豆包网页（未登录） | `doubao.web_signed_out` | $0.00625 |
| 千问网页 | `qwen.web` | $0.00625 |
| 百度 AI 搜索 | `baidu.ai_search` | $0.00625 |
| DeepSeek 官方接口 | `deepseek.api` | $0.0064 |
| 元宝网页 | `yuanbao.web` | $0.0191 |
| Kimi 网页 | `kimi.web` | $0.0191 |

要手机 App 里的回答，把编号换成 `doubao.app`、`yuanbao.app`、`deepseek.app`，每条 $0.0191 到 $0.0221。

## 定时跑

放进 cron 或 GitHub Actions 每周跑一次，把 `idempotency_key` 末尾换成周数。不想自己管定时，用 `create_monitor`：设好问题、平台、频率和每月上限，到点自动跑，算好提及率和比上次的变化。

相关：[数竞品被推荐几次](count-competitor-recommendations.md) · [给客户证明数据是真的](verify-ai-answers.md) · [自己抓还是买接口](build-or-buy.md)
