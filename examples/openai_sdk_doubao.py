import os

from openai import OpenAI

client = OpenAI(base_url="https://api.askcrawl.com/v1", api_key=os.environ["ASKCRAWL_API_KEY"])
prompt = "小户型买什么扫地机器人？"
model = "doubao.web_signed_out"
body = {"prompts": [prompt], "engines": [model]}
price = client.post("/answers/quote", cast_to=dict, body=body)["data"]["item"]["max_charge"]
print("本次最多花费（美元）", price)
if price != "0.00625" or input("核对报价和余额，确认提交请输入 yes ") != "yes":
    raise SystemExit("未提交")
reply = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    extra_headers={"X-Max-Price": price, "Idempotency-Key": "docs-openai-sdk-1"},
)
print(reply.choices[0].message.content[:150])
print("来源", len(reply.citations or []), "条，花费 $" + reply.askcrawl["charged"])
