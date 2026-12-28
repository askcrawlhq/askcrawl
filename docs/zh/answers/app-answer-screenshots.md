# 怎么自动截豆包、千问、DeepSeek、元宝 App 的回答？

用 AskCrawl，提交问题时加 `screenshot=True`：它在手机 App 里提问，回答原文和截图一起返回，不用自己准备手机、账号或写自动化脚本。豆包和千问给整屏长截图，DeepSeek 给官方分享页截图，元宝给官方分享长图，四家都带可以点开的官方分享链接。日报里只想留提到自己品牌的，再加一个参数，命中才截。

## 每家给的是什么图

| App | 图里是什么 | 官方分享链接 |
|---|---|---|
| 豆包 `doubao.app` | App 整屏长截图，有来源角标和商品卡 | 有 |
| 千问 `qwen.app` | App 整屏长截图，有淘宝商品卡 | 有 |
| DeepSeek `deepseek.app` | 官方分享页截图，有“搜索到几个网页”和来源角标 | 有 |
| 元宝 `yuanbao.app` | 官方分享长图 | 有 |

2026-12-29 凌晨拿两道购物题问这四个 App，8 条回答都截到了图，也都有分享链接。没截到的不收截图费。

## 只截提到自己品牌的回答

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-app-answer-screenshots
```

```python
import urllib.request
from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["孩子写作业用的台灯买哪个牌子？", "上班族早餐麦片推荐哪种？"],
           engines=["doubao.app", "qwen.app", "yuanbao.app"],
           brands=[{"brand": "欧普照明", "aliases": ["欧普"]}, {"brand": "桂格"}],
           screenshot=True, screenshot_if_mentioned=True)   # 去掉后一个参数就是每条都截
price = client.quote(**job)["max_charge"]
if input(f"最多花 {price} 美元，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price=price, idempotency_key="daily-shots-1")
for a in run.answered:
    proof = client.evidence(a["id"])
    if not proof["screenshot_url"]:
        print("没提到，没截", a["engine"], a["prompt"])
        continue
    name = f"{a['prompt_index']}-{a['engine']}"
    data = urllib.request.urlopen(proof["screenshot_url"], timeout=60).read()
    ext = "png" if data[:4] == b"\x89PNG" else "jpg" if data[:2] == b"\xff\xd8" else "webp"
    open(f"{name}.{ext}", "wb").write(data)
    print("已存", f"{name}.{ext}", proof["share_url"])
```

2026-12-29 凌晨这两道题的结果，分享链接略去：

```text
已存 1-doubao.app.png
没提到，没截 qwen.app 孩子写作业用的台灯买哪个牌子？
已存 1-yuanbao.app.jpg
已存 2-doubao.app.png
已存 2-qwen.app.png
已存 2-yuanbao.app.jpg
```

同一批另外两道题（“客厅灯怎么选才不伤眼？”“无糖燕麦片哪个牌子好？”）6 条回答里只有 1 条提到这两个品牌。12 条一共截了 6 张，截图费只收 6 张的。

## 放进日报前要知道

- **截图下载地址 15 分钟内有效。** 拿到就存成自己的文件，别把 `screenshot_url` 直接贴进日报。原件保留 12 个月，期间再调一次 `evidence` 就有新地址。
- **别名要写全。** 只写“欧普照明”，回答里写“欧普”的就可能漏掉。
- **没提到也是结果。** 没截图的那几条照样返回原文，日报里要写“问了 12 条，提到 6 条”，只贴 6 张图会让人以为条条都提到。
- **分享链接给客户点，截图留底。** 平台可能让旧链接失效，两样都存。

## 自己用 Playwright 或手机截行不行

几道题可以。做成日报就要自己管账号登录、长图拼接和 App 改版，网页截图也不等于 App 里的画面。[自己搭还是买现成，按量算一遍](build-or-buy.md)

[各平台单价和截图加价](../platforms/README.md) · [怎么核对采来的回答](verify-ai-answers.md) · [给多个客户定期采](monitor-many-clients.md) · [开源的 GEO 监测系统](open-source-geo-monitor.md)
