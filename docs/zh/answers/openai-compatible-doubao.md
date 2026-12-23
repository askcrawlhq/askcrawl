# Dify、n8n、LangChain 里怎么调用豆包网页版的真实回答？有没有兼容 OpenAI 格式的接口？

有。把 OpenAI SDK 的地址改成 `https://api.askcrawl.com/v1`，`model` 填 `doubao.web_signed_out`，返回的就是豆包网页里的真实回答，AskCrawl 每条收 $0.00625（约 ¥0.042）。凡是能自己填地址和模型名的工具都这样接。

## Python 里

```python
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
```

2026-12-23 实跑的输出：

```text
一句话结论：小户型优先**基站小巧、机身薄、避障好、边角能贴边**；如果床底很低、杂物多，不要盲目上超大基站旗舰款。

## 选购优先级
1. **基站尺寸**：小户型最关键，优先小基站，方便塞角落；没有预留上下水，选水箱版更稳妥。
2. **机身厚度**：先量沙发底、床底高度，选能钻进去的；下沉式
来源 0 条，花费 $0.00625
```

有来源时，网址在 `reply.citations`；这一题豆包没给来源。

## 工具里填什么

| 填什么 | 值 |
|---|---|
| API 地址（Base URL） | `https://api.askcrawl.com/v1` |
| API Key | AskCrawl 的 Key，在[控制台](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)建 |
| 模型名 | 平台编号，例如 `doubao.web_signed_out`、`deepseek.api`、`chatgpt.web` |

- **Dify**：现成的工作流文件在 [examples/dify](https://github.com/askcrawlhq/examples/tree/main/dify)，导入就能用。
- **n8n**：装社区节点 `n8n-nodes-askcrawl`，或导入 [examples/n8n](https://github.com/askcrawlhq/examples/tree/main/n8n) 的每周采集流程。
- **LangChain**：例子在 [examples/langchain](https://github.com/askcrawlhq/examples/tree/main/langchain)。

## 和官方模型接口的区别

它不是转发模型：每次请求都是在豆包网页里真的问一次，所以拿到的是用户看到的回答。只问最后一条消息。自己的产品要用豆包模型写东西，用火山方舟；要看豆包怎么跟用户说，用这个地址。

豆包网页（未登录）一半在 28 秒内返回。App 和慢一点的平台，用 [Python 客户端](https://pypi.org/project/askcrawl/)更省事，它会自己等。

完整规则：[兼容 OpenAI 的接口](https://www.askcrawl.com/zh/docs/openai-compatible/)

相关：[豆包网页（未登录）](../platforms/doubao.web_signed_out.md) · [让 Claude、Cursor 直接查](mcp-ask-doubao.md)
