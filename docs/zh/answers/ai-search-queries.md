# 有接口能拿到 AI 联网搜索时用的检索词吗？

有。用 AskCrawl 问 ChatGPT、豆包、千问、Kimi、百度 AI 搜索，每条回答的 `search_queries` 就是 AI 回答前实际去搜的词，和回答原文、引用来源一起返回。ChatGPT 网页每条 `$0.0018`（约 ¥0.012），豆包网页（未登录）、千问网页、百度 AI 搜索每条 `$0.00625`（约 ¥0.042）。

## 跑起来

**3 题 × 4 端，各问一次，合计最高 `$0.06165`。** 先免费报价，核对可用余额后输入 `yes` 才提交。报价与示例不符时停止。采集失败免费，拒答和无回答照常计费。试用每条含附加项最多 `$0.03`。见[计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-ai-search-queries#topup)。

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-ai-search-queries
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
questions = ["三口之家买多大容量的洗衣机？", "刚毕业租房要注意什么？", "跑步膝盖疼应该换什么鞋？"]
job = dict(prompts=questions,
           engines=["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "chatgpt.web"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.06165" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.06165", idempotency_key="docs-fanout-zh-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for a in run.answered:
    if a["search_queries"]:                       # 空的不打印
        print(a["engine"], a["prompt"], a["search_queries"])
```

输出示例。费用按下列条数和 2026-12-27 基础单价估算。自己运行时，程序显示接口返回的金额。

```text
12 条回答，预计费用 $0.06165
qwen.web 三口之家买多大容量的洗衣机？ ['三口之家买多大容量的洗衣机？']
qwen.web 刚毕业租房要注意什么？ ['刚毕业租房要注意什么？']
baidu.ai_search 刚毕业租房要注意什么？ ['刚毕业租房要注意什么?', '刚毕业租房注意事项', '毕业生租房避坑指南']
doubao.web_signed_out 跑步膝盖疼应该换什么鞋？ ['跑步膝盖疼选什么跑鞋 足型 缓震 支撑', '跑步膝痛 跑鞋选购建议 医生']
qwen.web 跑步膝盖疼应该换什么鞋？ ['跑步膝盖疼应该换什么鞋？']
baidu.ai_search 跑步膝盖疼应该换什么鞋？ ['跑步膝盖疼痛的鞋类选择', '跑步鞋的选购要点', '跑步膝盖疼痛的常见原因', '跑步膝盖疼应该换什么鞋?']
chatgpt.web 跑步膝盖疼应该换什么鞋？ ['running knee pain footwear recommendations stability shoes cushioning evidence sports medicine']
```

## 怎么读这个示例

- **百度会把一句话拆开搜。** “刚毕业租房要注意什么？”拆成 3 个词，多出“毕业生租房避坑指南”；膝盖疼那题拆成 4 个。
- **豆包会补上条件。** 用户只问“应该换什么鞋”，豆包去搜的是“足型 缓震 支撑”。
- **ChatGPT 会换成英文去搜。** 问的是中文，搜的是英文词，这一题列出的 17 个来源全是英文网页。
- **千问照原话搜。** 这三条的检索词都保留了原问题。

`search_queries` 为空时别补成用户原话，也别推断这次没联网。`search_triggered` 为 `True` 才表示搜过，`False` 表示没触发，空值表示未知。

## 拿来做什么

| 想做的事 | 怎么用 |
|---|---|
| 找选题 | 把 30 道买家问题跑一遍，检索词去重，每个词就是一篇文章该回答的问题 |
| 改标题 | 检索词里反复出现、你标题里没有的词，补进去 |
| 查为什么没被引用 | 拿检索词去搜一遍，看自己的页面在不在结果里 |

30 道题在千问和百度各问一次，60 条，`$0.375`（约 ¥2.5），超出试用余额，先充值（`$10` 起，充值余额不过期）并按新参数报价。

## 哪些入口返回检索词

ChatGPT、Perplexity、Grok、Meta AI 网页基础档，豆包、千问、Kimi 网页，百度 AI 搜索，夸克，DeepSeek 官方接口，都有 `search_queries`。DeepSeek 网页和 App 加 `thinking=True` 打开深度思考后返回。用上才另加 `$0.0191`，不加图时网页每条最高 `$0.0382`，App 每条最高 `$0.0412`，超过试用单条 `$0.03` 的上限，需先充值。抖音 AI 搜索同样要开思考。文心网页选完整版才有检索词。按档查看[检索词和价格](../reference/README.md)。

2026-12-28 核对了[入口目录](https://api.askcrawl.com/v1/catalog/engines)。导出时可以这样问助手：“把检索词、原问题和推荐追问分三列，另附联网状态，空值原样保留。”

相关：[百度 AI 搜索](../platforms/baidu.ai_search.md) · [豆包网页（未登录）](../platforms/doubao.web_signed_out.md) · [DeepSeek 引用了谁](deepseek-cited-sources.md)
