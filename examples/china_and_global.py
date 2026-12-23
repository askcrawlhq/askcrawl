from askcrawl import AskCrawl

client = AskCrawl()
run = client.ask_many("海外品牌的项目管理软件有哪些值得用？", ["chatgpt.web", "gemini.web", "doubao.web_signed_out", "deepseek.api"],
                      max_price="0.04", idempotency_key="docs-cn-global-2")
for each in run.recommendations()[:8]:  # 谁被推荐，在哪几家里
    print(each["name"], each["count"], each["engines"])
run.to_csv("answers.csv")
print("花费 $" + run.charged)
