# 豆包 App、千问 App、元宝 App 回答里的商品卡，能用接口拿到吗？

能。用 AskCrawl 在这三个 App 里提问，返回的 `products` 就是商品卡：商品名、价格、店铺、平台和链接。编号是 `doubao.app`、`qwen.app`、`yuanbao.app`，每条都是 $0.0191（约 ¥0.128）。

## 真实结果

2026-12-23 问“300 元以内的机械键盘推荐”，每家取前两张卡：

| App | 商品 | 价格 | 店铺 | 卖在哪 |
|---|---|--:|---|---|
| 豆包 | 凌豹K98Pro机械键盘无线蓝牙三模电竞旋钮屏幕… | ¥1?? | 凌豹官方旗舰店 | 抖音 |
| 豆包 | 前行者X87S机械键盘无线蓝牙三模客制化台式电脑… | ¥1?? | EWEADN前行者江西省日同数码专卖店 | 抖音 |
| 元宝 | 迈从 G87 V3 | ¥299 | MCHOSE 迈从官方旗舰店 | 京东 |
| 元宝 | 狼蛛 F87 Pro | ¥199 | 狼蛛外设京东自营旗舰店 | 京东 |
| 千问 | VGN S99单键开槽无线机械键盘 | ¥279.00 | VGN数码旗舰店 | 淘宝 |
| 千问 | 【官方旗舰店】罗技K868无线三模客制化机械键盘… | ¥299.00 | 罗技官方旗舰店 | 淘宝 |

豆包 App 自己就把价格打码显示，返回的也是 `1??`。这一题里三家给的店不一样：豆包是抖音的店，元宝是京东，千问是淘宝。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("300 元以内的机械键盘推荐", ["doubao.app", "yuanbao.app", "qwen.app"],
                      max_price="0.12", idempotency_key="docs-app-answers-1")
for card in run.products():
    print(card["engine"], card["position"], card["title"][:20], card["price_text"], card["seller"])
```

2026-12-23 实跑的输出：

```text
doubao.app 1 凌豹K98Pro机械键盘无线蓝牙三模电竞 1?? 凌豹官方旗舰店
doubao.app 2 前行者X87S机械键盘无线蓝牙三模客制化 1?? EWEADN前行者江西省日同数码专卖店
doubao.app 3 RKR87机械键盘有线单模青轴茶轴电竞游 9? RK官方旗舰店
yuanbao.app 1 迈从 G87 V3 299 MCHOSE 迈从官方旗舰店
yuanbao.app 2 狼蛛 F87 Pro 199 狼蛛外设京东自营旗舰店
yuanbao.app 3 VGN V98Pro V4 276 VGN京东自营旗舰店
yuanbao.app 4 雷柏 V500PRO 110 雷柏京东自营旗舰店
qwen.app 1 VGN S99单键开槽无线机械键盘 279.00 VGN数码旗舰店
qwen.app 2 【官方旗舰店】罗技K868无线三模客制化 299.00 罗技官方旗舰店
qwen.app 3 小方糖z82pro三模机械键盘无线蓝牙女 259.00 达尔优旗舰店
qwen.app 4 ikbc 答案98三模客制化机械键盘 190.00 ikbc旗舰店
qwen.app 5 黑峡谷全配列108键三模无线键盘 299.00 黑峡谷旗舰店
```

`run.products()` 把所有回答里的卡片摊成一行一张。不写代码：`askcrawl ask "300 元以内的机械键盘推荐" --engine doubao.app --json`。

## 能拿来做什么

- 看自家商品有没有被推荐、排第几张、挂的是哪家店。
- 看竞品上了哪些卡，价格多少。
- 豆包 App 的回答里还会有直播间（`live_rooms`）和团购套餐（`local_deals`）。

相关：[豆包 App](../platforms/doubao.app.md) · [元宝 App](../platforms/yuanbao.app.md) · [千问 App](../platforms/qwen.app.md)
