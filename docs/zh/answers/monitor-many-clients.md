# 20 个客户、每家 10 个问题、6 个 AI 平台，怎么定期采集回答？

用 AskCrawl 每户一单，先看每单和合计报价，确认后再提交。拿到的回答单独记账，最后按客户分别交付周报。20 户 × 10 题 × 6 个入口，每户 60 条，基础档一轮合计 `$12.67`，需充值（`$10` 起，充值余额不过期）。无需自备平台账号。采集失败免费，拒答和无回答照常收费。

## 跑起来

安装 `pip install askcrawl`，在本机设置 `ASKCRAWL_API_KEY`（[建 Key](https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-monitor-many-clients)）。以下两段独立运行。报价会把题目发给 AskCrawl，不采集、不扣费。输入确认词才会向各端提问并花费余额。先用示例题，别填客户隐私。

新账户只试这段。两户各一题，每题问六个端各一次，一共 12 条，每户 `$0.06335`，合计 `$0.1267`。需有这么多剩余额度，且没有其他未结任务。打开结果看每个端的原句，失败或没有正文的单列。

```python
from decimal import Decimal
from askcrawl import AskCrawl

CLIENTS = {
    "A": ("甲牌", ["小户型适合买什么扫地机器人？"]),
    "B": ("乙牌", ["适合小公司的 CRM 有哪些？"]),
}
ENGINES = ["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "deepseek.api", "yuanbao.web", "kimi.web"]
client = AskCrawl()
prices = {n: client.quote(q, ENGINES)["max_charge"] for n, (_, q) in CLIENTS.items()}
total = sum(Decimal(v) for v in prices.values())
print(prices, "合计美元", total)
if total > Decimal("0.20") or input("确认花费请输入 yes ") != "yes":
    raise SystemExit("未提交")
for name, (brand, questions) in CLIENTS.items():
    run = client.ask_many(questions, ENGINES, max_price=prices[name], idempotency_key=f"trial-{name}-1", retry_failed=0)
    print(name, run.job_id, run.charged)
    for a in run:
        print(a["engine"], a["status"], a.get("text") or "无正文")
```

## 付费示例（需充值）

20 × 10 × 6 是 1,200 条回答，20 单，每单 60 条，单户 `$0.6335`，一轮约 `$12.67`（约 ¥85）。基础版各问一次，不加截图。先看可用余额，预留整轮预算。试用余额不足。

下面用 20 个不同品类和代号演示。把代号、品牌和题目换成自己的，再开始新一轮。脚本在本地私有目录运行，同一轮只开一个进程，始终用同一账户。先看所有报价，单户或总额超限都会停。确认词只授权本轮显示的预算。每户的编号和报价保存在 `round-01` 中。

```python
import csv
import hashlib
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

from askcrawl import AskCrawl

categories = "扫地机器人 降噪耳机 运动手表 显示器 投影仪 打印机 吸尘器 咖啡机 净水器 空气净化器 洗碗机 电饭锅 冰箱 空调 取暖器 加湿器 相机 路由器 阅读器 电脑椅".split()
topics = "选哪款？ 哪款耐用？ 有什么平价款？ 新手怎么选？ 哪家售后好？ 常见误区有哪些？ 哪款容易维护？ 有什么高端款？ 怎么挑型号？ 哪些牌子值得比较？".split()
clients = {f"C{i:02}": (f"品牌{i:02}", [c + t for t in topics])
           for i, c in enumerate(categories, 1)}
engines = ["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "deepseek.api", "yuanbao.web", "kimi.web"]
folder = Path("round-01")
folder.mkdir(exist_ok=True)
api = AskCrawl(max_retries=0)
plan = {}
for name, (brand, questions) in clients.items():
    body = dict(prompts=questions, engines=engines, samples=1)
    price = api.quote(**body)["max_charge"]
    key = hashlib.sha256(json.dumps([folder.name, name, brand, body]).encode()).hexdigest()
    path = folder / (name + ".json")
    prior = json.loads(path.read_text()) if path.exists() else None
    if prior and (prior["key"] != key or prior["price"] != price or not prior.get("job")):
        raise SystemExit(f"{name} 输入或报价变动，或成单情况不明。先核对原任务。")
    plan[name] = (body, price, key, path, prior)
    print(name, price, "已有任务" if prior else "待提交")

total = sum(Decimal(v[1]) for v in plan.values())
print("整轮美元上限", total)
if total > Decimal("12.67") or any(Decimal(v[1]) > Decimal("0.6335") for v in plan.values()):
    raise SystemExit("超过预算，未提交")
if input("确认按报价提交尚未开始的客户，请输入 yes ") != "yes":
    raise SystemExit("未提交")

rows = []
for name, (body, price, key, path, prior) in plan.items():
    if prior:
        job_id = prior["job"]
    else:
        record = dict(key=key, price=price)
        with path.open("x") as f:
            json.dump(record, f)
        job_id = api.ask(**body, max_price=price, idempotency_key=key)["id"]
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(dict(record, job=job_id)))
        temp.replace(path)
    job = api.wait(job_id)
    answers = list(api.answers(job_id))
    if len(answers) != len(body["prompts"]) * len(engines):
        raise SystemExit(f"{name} 结果不齐，保留编号再查")
    brand = clients[name][0]
    print(name, job_id, job["charged"], Counter(a["status"] for a in answers))
    for engine in engines:
        texts = [a["text"] for a in answers if a["engine"] == engine and a["status"] == "answered"]
        rows.append([name, brand, engine, sum(brand in text for text in texts), len(texts)])
with (folder / "clients.csv").open("w", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerows([["客户", "品牌", "平台", "字面提及次数", "有回答条数"], *rows])
```

保留整个目录。中断后原样运行，已有任务只查结果。若发送后没收到编号，脚本会停，先按保存的请求标识核对账单和任务，确认前不要删文件或换目录。下一轮另设目录名、重新授权。`clients.csv` 只数原文含品牌名的次数，不能据此判断推荐。按户分别取 `charged` 记账，只把该户的数据交给该户。

### 历史对照

以下是 2026-12-23 的另一批，花费取自当次接口返回，最终结算以账单为准。两户各两题，合计 `$0.2534`，超过新账户试用额度。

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

单任务 1～100 题，端号不重复，每题每端采 1～100 次，题数 × 端数 × 次数 ≤ 500。纯文本题不能重复。SDK 不会自动拆单。先让端数 × 次数不超过 500，再按 `min(100, 500 // (端数 * 次数))` 分题。100 题 × 3 端 × 3 次要拆成 55 题和 45 题。试用还受余额、单条 `$0.03` 和同时未结 100 条限制。

## 每条回答多少钱

| 平台 | 编号 | 每条 |
|---|---|--:|
| 豆包网页（未登录） | `doubao.web_signed_out` | `$0.00625` |
| 千问网页 | `qwen.web` | `$0.00625` |
| 百度 AI 搜索 | `baidu.ai_search` | `$0.00625` |
| DeepSeek 官方接口 | `deepseek.api` | `$0.0064` |
| 元宝网页 | `yuanbao.web` | `$0.0191` |
| Kimi 网页 | `kimi.web` | `$0.0191` |

要手机 App 里的回答，把编号换成 `doubao.app`、`yuanbao.app`、`deepseek.app`，每条 `$0.0191` 到 `$0.0221`。

## 周报交出去之前，先拿五行试算

以下五行是手写的周报验收练习，跟踪品牌甲，四份有正文的回答都列出了甲的同一个网址。

| 原句或状态 | 甲在正文里的位置 | 网址状态 |
|---|---|---|
| 甲不适合这个预算，建议乙 | 提到，明确排除 | 仅列出 |
| 已有系统要接原文，优先试甲 | 提到，附条件推荐 | 引用 |
| 首选乙 | 没提甲 | 引用 |
| 可以比较甲和乙 | 提到，列为候选 | 未知 |
| 采集失败 | 缺件 | 无回答可核 |

给客户的表应写计划 5 条，拿到正文 4 条，提到甲 3 条，有条件优先 1 条，无条件首选 0 条。网址状态能判定的 3 条里用了 2 条。以拿到的 4 条正文为分母，未知的那条若未引用，比例为 2/4，若引用则为 3/4。这个范围与抽样误差分开列。

再交两张工作表。一张按客户列出每单任务号、最高费用、最后扣费和补采报价。另一张把采集失败、未出回答、拒答、引用未知和缺图分别列出。拿一张表打乱顺序、重复导入、再混进另一家客户的同题，原客户的数应保持不变。

让助手做交付前检查时，可以说“按客户、周期、原题号、入口、档位、地区和轮次核账，补采覆盖原缺口，别把补采当作新一期。把跟上一期条件不同的行另外交给我”。

2026-12-28 核过六端[基础档价格](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-monitor-many-clients)。

## 定时跑

需要定期采集时，用 `create_monitor` 另设问题、平台、频率和月上限。它会自动花费余额，须另行确认。

相关：[数竞品被推荐几次](count-competitor-recommendations.md) · [给客户核对原答](verify-ai-answers.md) · [自己抓还是买接口](build-or-buy.md)
