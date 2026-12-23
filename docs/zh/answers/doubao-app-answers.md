# 怎么用代码批量拿到豆包 App 的真实回答和引用来源？

用 AskCrawl 的 `doubao.app`：给它问题，返回豆包 App 里用户看到的回答原文、引用来源、AI 搜过的词和商品卡（JSON 或 CSV）。提问在真机 App 里进行，不用登录你自己的豆包账号，每条 $0.0191（约 ¥0.128），没采到不收费。元宝 App、千问 App 写法一样，换个编号就行。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # 在 https://www.askcrawl.com/zh/console/keys/ 建，新账户送 $0.20
```

```python
from askcrawl import AskCrawl

client = AskCrawl()  # 读环境变量 ASKCRAWL_API_KEY
run = client.ask_many("300 元以内的机械键盘推荐", ["doubao.app", "yuanbao.app", "qwen.app"],
                      max_price="0.12", idempotency_key="docs-app-answers-1")
for a in run.answered:
    print("==", a["engine"], a["evidence"]["captured_at"])
    print(a["text"][:120].replace("\n", " "))
    print("来源", len(a["citations"] or []), "条，用进回答的", sum(bool(c["cited"]) for c in a["citations"] or []), "条")
    print("搜索词", a["search_queries"])
    for p in (a["products"] or [])[:2]:
        print("商品卡", p["title"], p["price_text"], p["seller"], p["platform"])
run.to_csv("answers.csv")
print("一共", len(run), "条，花费 $" + run.charged)
```

2026-12-23 实跑的输出：

```text
== doubao.app 2026-12-23T12:14:01.000Z
先给结论：300元内优先选**三模无线+热插拔+Gasket麻将音**，分3档给你挑好，全部在预算内。  ### 一、轴体怎么选（新手必看） - **红轴/线性轴**：直上直下，游戏+打字两不误，首选 - **茶轴**：轻微段落感，打字手感
来源 10 条，用进回答的 0 条
搜索词 ['300元以内机械键盘推荐', '300元机械键盘选购指南', '机械键盘 300元以内', '300元内机械键盘直播', '凌豹K98Pro', '前行者X87S', '迈从G87', 'RK R87']
商品卡 凌豹K98Pro机械键盘无线蓝牙三模电竞旋钮屏幕客制化女生高颜值 1?? 凌豹官方旗舰店 douyin
商品卡 前行者X87S机械键盘无线蓝牙三模客制化台式电脑办公电竞游戏专用 1?? EWEADN前行者江西省日同数码专卖店 douyin
== yuanbao.app 2026-12-23T12:14:19.000Z
300元内先按**是否需要数字区**分：常做表格选98配列三模；桌面紧凑、多设备切换选87配列三模；只求便宜稳定选104键有线。  ## 一、需要数字区，又想无线、可换轴  ### 1. VGN V98Pro V4 奶牛轴（数字录入首选） 
来源 31 条，用进回答的 10 条
搜索词 None
商品卡 迈从 G87 V3 299 MCHOSE 迈从官方旗舰店 jd
商品卡 狼蛛 F87 Pro 199 狼蛛外设京东自营旗舰店 jd
== qwen.app 2026-12-23T12:15:03.000Z
我来帮你挑几款300元内值得入手的机械键盘。  300 元内是机械键盘的"甜点价位"——三模、热插拔、Gasket 结构这些客制化配置都能拿下，挑对了体验不输五六百的。先说怎么挑： 轴体定手感：打字多选线性轴（红轴/麻将轴），声音闷、不吵人
来源 0 条，用进回答的 0 条
搜索词 None
商品卡 VGN S99单键开槽无线机械键盘 279.00 VGN数码旗舰店 taobao
商品卡 【官方旗舰店】罗技K868无线三模客制化机械键盘游戏办公电竞蓝牙 299.00 罗技官方旗舰店 taobao
一共 3 条，花费 $0.0573
```

三个 App 给的东西不一样：豆包 App 列了 10 条来源、8 个搜索词和商品卡；元宝 App 列了 31 条来源，10 条用进了回答；千问 App 这一题主要给商品卡。

## 批量跑

`ask_many` 的第一个参数放一组问题，一次最多 100 题、500 条回答。它自己提交、等待，把没采到的再补一次。脚本断了，用同一个 `idempotency_key` 再跑，拿回的是同一批，不会重复收费。

| 要跑多少 | 花多少 |
|---|--:|
| 10 个问题各 1 次 | $0.19（约 ¥1.3） |
| 100 个问题各 3 次 | $5.73（约 ¥38） |
| 100 个问题各 1 次，每周跑，一个月 4 次 | $7.64（约 ¥51） |

## 要看清的三件事

- **列出来源不等于用进回答。** `cited` 是 `true` 的才用进了正文，`false` 的只是搜到。算引用只数 `true` 的。
- **商品价格照 App 原样给。** 豆包 App 里打码显示的价格，返回的也是 `1??`。
- **同一题要多问几次。** 加 `samples=5`，再看几条里出现。

## 官方接口、网页和 App 怎么选

要看用户在手机上看到什么，采 `doubao.app`；要看网页，采 [`doubao.web`](../platforms/doubao.web.md) 或更便宜的 [`doubao.web_signed_out`](../platforms/doubao.web_signed_out.md)。火山方舟的官方接口给的是模型对一次调用的回答，适合接进自己的产品。

相关：[豆包 App 入口说明](../platforms/doubao.app.md) · [数竞品被推荐几次](count-competitor-recommendations.md) · [核对回答是真的](verify-ai-answers.md)
