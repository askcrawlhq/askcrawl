# 豆包 App、千问 App、元宝 App 回答里的商品卡，能用接口拿到吗？

能。用 AskCrawl 在这三个 App 里提问，从 `products` 读取商品名、标价、店铺、平台和链接。具体字段可能为空。编号是 `doubao.app`、`qwen.app`、`yuanbao.app`，每条都是 `$0.0191`（约 ¥0.128）。

## 先核对一张卡的价格

豆包 App 的跑鞋样例里，首张卡片的 `price_text` 是 `2??`，数值字段 `price` 为空。给客户导出时保留遮价原文，数值列留空。填成 200 或 0 都会把均价算错。元宝 App 耳机样例里，OPPO Enco Free4 的标价是 399 CNY。这些是采集时卡片的标价，成交价需另核。

[公开样例整包](https://www.askcrawl.com/samples/all.json)里，下列三条基础版记录问的题不同。它们用来核对字段，各自独立，不能按卡片多少给平台排名。

| App | 采集时间（UTC） | 原题 | 卡片数 |
|---|---|---|---:|
| 豆包 | 2026-11-29 14:54:13 | 扁平足适合穿什么跑步鞋？ | 3 |
| 元宝 | 2026-11-29 16:57:45 | 500元以内的降噪耳机哪款值得买？ | 1 |
| 千问 | 2026-11-29 14:31:27 | 敏感肌用什么防晒霜比较好？ | 4 |

用 Python 3 运行[这个脚本](../../../examples/product_cards.py)。只读公开 JSON，免登录、免费。卡片按回答内的位置列出，最后三列依次为标价原文、数值、币种。`None` 表示空值。整个列表为空值时记未知，拿到空数组才记 0 张。

```python
import json
from urllib.request import urlopen

with urlopen("https://www.askcrawl.com/samples/all.json", timeout=30) as response:
    engines = json.load(response)["engines"]
for engine in ["doubao.app", "yuanbao.app", "qwen.app"]:
    answer = engines[engine]["basic"]
    cards = answer.get("products")
    print(engine, answer["evidence"]["captured_at"], answer["prompt"],
          len(cards) if cards is not None else "未知")
    for card in cards or []:
        print(card["position"], card.get("title"), card.get("platform"),
              card.get("price_text"), card.get("price"), card.get("currency"))
```

2026-12-28 读取结果

```text
doubao.app 2026-11-29T14:54:13Z 扁平足适合穿什么跑步鞋？ 3
1 李宁烈骏9 ESSENTIAL男子跑鞋｜跑步鞋轻量回弹耐久运动鞋ARZV015 douyin 2?? None CNY
2 361°赤焰6丨体考跑鞋推荐减震有氧慢轻便网面透气跑步男女跑鞋 douyin 2?? None CNY
3 【燕麦风】ASICS亚瑟士新款GEL-KAYANO 32 男女稳定支撑跑步鞋 douyin 1??? None CNY
yuanbao.app 2026-11-29T16:57:45Z 500元以内的降噪耳机哪款值得买？ 1
1 OPPO Enco Free4 jd 399 399 CNY
qwen.app 2026-11-29T14:31:27Z 敏感肌用什么防晒霜比较好？ 4
1 芳珂防紫外线防晒霜孕妇可用 taobao 115.5 115.5 CNY
2 日本NOV娜芙物理防晒隔离乳35g taobao 120.06 120.06 CNY
3 John Jeff物理防晒乳霜防紫外线敏感肌日常通勤SPF35学生党姐夫 taobao 39.6 39.6 CNY
4 【成毅同款】蜜丝婷敏感肌适用 taobao 54 54 CNY
```

## 换成自己的商品

[同题采三个 App](doubao-app-answers.md) 时，先报价再确认。一个问题每端问一次，基础档最多 `$0.0573`。采集失败免费，拒答和无回答照常计费。把 `run.products()` 的每一行按回答编号和 `position` 归位，保留 `seller`、`platform` 和 `price_text`。看是否推荐时回到答复原句，卡片的位置只表示展示顺序。

[豆包 App](../platforms/doubao.app.md) · [元宝 App](../platforms/yuanbao.app.md) · [千问 App](../platforms/qwen.app.md) · [计费规则](https://www.askcrawl.com/zh/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-app-product-cards#topup)
