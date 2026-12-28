from askcrawl import AskCrawl

client = AskCrawl()
job = dict(prompts=["海外品牌的项目管理软件有哪些值得用？"],
           engines=["chatgpt.web", "gemini.web", "doubao.web_signed_out", "deepseek.api"])
price = client.quote(**job)["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.0167" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
run = client.ask_many(**job, max_price="0.0167", idempotency_key="docs-cn-global-2")
for each in run.recommendations()[:8]:  # 谁被推荐，在哪几家里
    print(each["name"], each["count"], each["engines"])
run.to_csv("answers.csv")
print("花费 $" + run.charged)
