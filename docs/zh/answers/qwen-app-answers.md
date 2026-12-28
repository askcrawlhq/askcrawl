# 怎么批量采集千问 App 的回答、引用来源和商品卡？

用 AskCrawl 的 `qwen.app`：给它问题，它在手机上的千问 App 里提问，返回回答原文、引用的网页和淘宝商品卡（JSON 或 CSV），不用提供你自己的千问账号。查资料、问办法的题列来源，每条标明有没有用进回答；问实物商品的题给商品卡，带价格和店铺。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen-app-answers
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["飞书多维表格怎么设置只有指定的人能编辑？", "给爸妈买血压计选哪种好？"],
           engines=["qwen.app"])
price = client.quote(**job)["max_charge"]          # 免费报价
if input(f"最多花 {price} 美元，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price=price, idempotency_key="qwen-app-1")
for a in run.answered:
    print("==", a["prompt"])
    for c in a["citations"] or []:
        print("用进回答" if c["cited"] else "只列出", c["site_name"], c["title"])
    for p in a["products"] or []:
        print("商品卡", p["price_text"], p["seller"], p["title"])
run.to_csv("qwen-app.csv")
```

2026-12-29 凌晨采到的结果，来源只列前 6 条，商品标题截短：

```text
== 飞书多维表格怎么设置只有指定的人能编辑？
用进回答 Feishu 如何使用多维表格高级权限？ - 飞书云文档
用进回答 飞书 使用多维表格高级权限 - 飞书云文档
用进回答 飞书多维表格研究所 使用多维表格高级权限 - 帮助中心 wiki 手册 - 飞书多维表格帮助中心
用进回答 飞书 使用高级权限进行精细化权限管理 - 飞书云文档
只列出 抖音 多维表格管理者或拥有可管理权限的协作者可开启高级权限。…
只列出 Feishu 看多维表格如何助力绩效考评
== 给爸妈买血压计选哪种好？
商品卡 379.00 天猫国际自营全球超级店 欧姆龙充电语音血压计7524加长款
商品卡 136.80 鱼跃亦乐专卖店 鱼跃高精准语音血压计 医院同款
商品卡 599.00 鱼跃亦乐专卖店 鱼跃YE692臂式电子血压计家用
商品卡 331.00 正大医疗器械 欧姆龙大屏血压计配胳膊粗长袖带
```

飞书那题列了 9 条来源，用进回答的 4 条全是飞书自己的帮助文档。

## 哪种题给来源，哪种题给商品卡

2026 年 12 月 2 日至 28 日，我们自己采了 109 条千问 App 回答，一共 66 道题：

| 回答里有什么 | 条数 | 常见的题 |
|---|---:|---|
| 网页来源 | 45 | 软件、操作办法、景点、门店、交通 |
| 淘宝商品卡 | 59 | 实物商品，“怎么选”“推荐哪款”也算 |
| 两样都有 | 1 | |

列了来源，也不一定标明用进回答。问软件和操作办法的 24 条里，18 条标了；问景点、门店、交通的 21 条里只有 1 条标了，其余只能当“搜到过”。

所以想看千问引用了哪些网站，题目要问软件或办法。卖实物的品牌，看商品卡里有没有自己的店和款，比看引用更有用。

## 读结果时注意

- **列出不等于用上。** `cited` 是 `true` 才用进了回答。同一批问“上海博物馆东馆周一开门吗，要不要预约？”，列了 16 条来源，一条都没标用上。
- **商品按 `product_id` 去重。** 同一件商品每次的链接参数都不同，按网址会数成两件。
- **品牌名要查正文。** 只看商品卡会漏掉正文里点名、却没给卡的牌子。
- **App 不返回搜索词。** 要看千问搜了哪些词，用千问网页 [`qwen.web`](../platforms/qwen.web.md)。
- **要给客户看证据，** 加 `screenshot=True`，拿整屏长截图和千问官方分享链接，见[各家 App 的回答截图](app-answer-screenshots.md)。

## 用百炼的千问接口代替行不行

看用户看到什么，不行。百炼是模型接口，适合接进自己的产品；淘宝商品卡和 App 里那份回答，只有在 App 里提问才有。

[单价和选项](../platforms/qwen.app.md) · [千问三个入口怎么选](qwen-answers.md) · [商品卡怎么读](app-product-cards.md) · [豆包 App 回答怎么采](doubao-app-answers.md)
