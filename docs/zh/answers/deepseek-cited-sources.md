# 怎么批量抓取 DeepSeek 联网搜索回答里引用了哪些网页？

用 AskCrawl 的 `deepseek.app` 或 `deepseek.api`：给一组问题，返回每条回答和它的来源，每条来源标明用进了回答（`cited: true`）还是只搜到（`false`）。App 每条 $0.0221（约 ¥0.148），官方接口每条 $0.0064（约 ¥0.043）。

## 跑起来

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="你的 Key"   # https://www.askcrawl.com/zh/console/keys/
```

```python
from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many(["小户型适合买什么扫地机器人？", "敏感肌用什么防晒霜比较好？", "小团队做项目管理用什么软件？"],
                      ["deepseek.app", "deepseek.api"], max_price="0.12", idempotency_key="docs-deepseek-sources-1")
used = [c for c in run.citations() if c["cited"]]   # 只要用进回答的；cited 为 False 的只是搜到
print(len(run.answered), "条回答，搜到", len(run.citations()), "个来源，用进回答", len(used), "个，花费 $" + run.charged)
for site, n in Counter(urlsplit(c["url"]).netloc.removeprefix("www.") for c in used).most_common(8):
    print(n, site)
for c in used[:3]:
    print(c["engine"], c["title"], c["url"])
```

2026-12-23 实跑的输出：

```text
6 条回答，搜到 72 个来源，用进回答 45 个，花费 $0.0855
3 ubeauty.com.hk
3 softwareadvice.com
2 notebookcheck-cn.com
2 electrolux.com.tw
2 health.clevelandclinic.org
2 bella.tw
2 au.pcmag.com
2 51testing.com
deepseek.app 上下水版 2999 → 799 元：科沃斯全能基站扫拖机器人“地宝 mini2”直降 https://m.ithome.com/html/1035352.htm#1
deepseek.app 几乎能扫到每个角落的超紧凑扫拖机器人：Lefant L12 Pro 评测 https://www.notebookcheck-cn.com/Lefant-L12-Pro.1461399.0.html#1
deepseek.app 科沃斯 ECOVACS mini 全能掃拖機器人-藍色 燦坤線上購物 http://www.cdn-tkec.tw/product/270448?aid=23940&cid=124485&hid=127260#1
```

把问题换成你这一行的 30 到 50 道，排在前面的网站就是 DeepSeek 在你这一行爱用的地方。

## App 和官方接口选哪个

| | `deepseek.app` | `deepseek.api` |
|---|---|---|
| 是谁看到的 | 手机上的用户 | 调接口的程序 |
| 来源标用没用 | 标 | 标 |
| 搜索词 | 打开深度思考才有 | 有 |
| 截图和官方分享链接 | 有 | — |
| 每条 | $0.0221 | $0.0064 |

2026 年 12 月 10 日我们拿 24 道题同时问两边：引用的网址重合 16%，App 自己问两次重合 24%。所以看用户看到什么采 App，每题至少问两次再合并；自己产品接的是 DeepSeek 接口，就采 `deepseek.api`。

## 查自己的文章有没有被引用

`client.check_citations([run.job_id], ["https://你的网址"])` 直接返回哪些回答用了这篇，不另收费。

相关：[DeepSeek App](../platforms/deepseek.app.md) · [DeepSeek 官方接口](../platforms/deepseek.api.md) · [数竞品被推荐几次](count-competitor-recommendations.md)
