# 有接口能拿到 AI 联网搜索时用的检索词吗？

有。用 AskCrawl 问 ChatGPT、豆包、千问、Kimi、百度 AI 搜索，每条回答的 `search_queries` 就是 AI 回答前实际去搜的词，和回答原文、引用来源一起返回。ChatGPT 网页每条 $0.0018（约 ¥0.012），豆包网页（未登录）、千问网页、百度 AI 搜索每条 $0.00625（约 ¥0.042）。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
questions = ["三口之家买多大容量的洗衣机？", "刚毕业租房要注意什么？", "跑步膝盖疼应该换什么鞋？"]
run = client.ask_many(questions, ["doubao.web_signed_out", "qwen.web", "baidu.ai_search", "chatgpt.web"],
                      max_price="0.10", idempotency_key="docs-fanout-zh-1")
print(len(run.answered), "条回答，花费 $" + run.charged)
for a in run.answered:
    if a["search_queries"]:                       # 空的不打印
        print(a["engine"], a["prompt"], a["search_queries"])
```

2026-12-26 实跑的输出：

```text
12 条回答，花费 $0.06165
qwen.web 三口之家买多大容量的洗衣机？ ['三口之家买多大容量的洗衣机？']
qwen.web 刚毕业租房要注意什么？ ['刚毕业租房要注意什么？']
baidu.ai_search 刚毕业租房要注意什么？ ['刚毕业租房要注意什么?', '刚毕业租房注意事项', '毕业生租房避坑指南']
doubao.web_signed_out 跑步膝盖疼应该换什么鞋？ ['跑步膝盖疼选什么跑鞋 足型 缓震 支撑', '跑步膝痛 跑鞋选购建议 医生']
qwen.web 跑步膝盖疼应该换什么鞋？ ['跑步膝盖疼应该换什么鞋？']
baidu.ai_search 跑步膝盖疼应该换什么鞋？ ['跑步膝盖疼痛的鞋类选择', '跑步鞋的选购要点', '跑步膝盖疼痛的常见原因', '跑步膝盖疼应该换什么鞋?']
chatgpt.web 跑步膝盖疼应该换什么鞋？ ['running knee pain footwear recommendations stability shoes cushioning evidence sports medicine']
```

## 从这批结果能看出什么

- **百度会把一句话拆开搜。** “刚毕业租房要注意什么？”拆成 3 个词，多出“毕业生租房避坑指南”；膝盖疼那题拆成 4 个。
- **豆包会补上条件。** 用户只问“应该换什么鞋”，豆包去搜的是“足型 缓震 支撑”。
- **ChatGPT 会换成英文去搜。** 问的是中文，搜的是英文词，这一题列出的 17 个来源全是英文网页。
- **千问照原话搜。** 标题直接用用户的问法，最容易对上。

`search_queries` 为空，多半是 AI 没联网就直接答了。`search_triggered` 是 `True` 说明搜过，是空值说明看不出来。

## 拿来做什么

| 想做的事 | 怎么用 |
|---|---|
| 找选题 | 把 30 道买家问题跑一遍，检索词去重，每个词就是一篇文章该回答的问题 |
| 改标题 | 检索词里反复出现、你标题里没有的词，补进去 |
| 查为什么没被引用 | 拿检索词去搜一遍，看自己的页面在不在结果里 |

30 道题在千问和百度各问一次，60 条，$0.375（约 ¥2.5）。

## 哪些入口返回检索词

ChatGPT、Perplexity、Grok、Meta AI 网页，豆包、千问、Kimi 网页，百度 AI 搜索，夸克，DeepSeek 官方接口，都有 `search_queries`。DeepSeek 网页和 App 加 `thinking=True` 打开深度思考后返回。每个入口的单价看[平台目录](../platforms/README.md)“搜索词”那一列。

相关：[百度 AI 搜索](../platforms/baidu.ai_search.md) · [豆包网页（未登录）](../platforms/doubao.web_signed_out.md) · [DeepSeek 引用了谁](deepseek-cited-sources.md)
