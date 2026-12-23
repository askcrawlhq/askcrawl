import os

from openai import OpenAI

client = OpenAI(base_url="https://api.askcrawl.com/v1", api_key=os.environ["ASKCRAWL_API_KEY"])
reply = client.chat.completions.create(
    model="doubao.web_signed_out",  # 平台编号就是模型名：chatgpt.web、deepseek.api、yuanbao.web……
    messages=[{"role": "user", "content": "小户型买什么扫地机器人？"}],
    extra_headers={"Idempotency-Key": "docs-openai-sdk-1"},
)
print(reply.choices[0].message.content[:150])
print("来源", len(reply.citations or []), "条，花费 $" + reply.askcrawl["charged"])
