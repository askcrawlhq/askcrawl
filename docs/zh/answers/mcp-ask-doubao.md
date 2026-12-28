# 有没有 MCP，让 Claude 或 Cursor 直接查豆包、DeepSeek 怎么回答我的品牌？

有。AskCrawl 的 MCP 地址是 `https://api.askcrawl.com/mcp`，接上以后直接说“去豆包和 DeepSeek 问这道题，看看推荐了谁”，它先报价，你同意后再问，回答、来源和推荐名单都在对话里给你。

## 接上

Claude Code：

```bash
claude mcp add --transport http askcrawl https://api.askcrawl.com/mcp
```

然后输入 `/mcp`，选 askcrawl，按提示登录。Cursor 写进 `.cursor/mcp.json`：

```json
{
  "mcpServers": {
    "askcrawl": { "url": "https://api.askcrawl.com/mcp" }
  }
}
```

VS Code、Claude 网页版和桌面版、ChatGPT 的接法见[连接 AI 助手](https://www.askcrawl.com/zh/docs/mcp/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-mcp-ask-doubao)。不能弹登录页的客户端，在请求头里放 `Authorization: Bearer 你的 Key`。

## 这样说

> 用 AskCrawl 在豆包未登录网页 `doubao.web_signed_out` 和 DeepSeek 官方接口 `deepseek.api` 各问 3 次“适合小公司的 CRM 有哪些？”。先报价，我同意后再开始。做完告诉我各推荐了谁、几次，纷享销客有没有被推荐，附原句。

豆包网页（未登录）每条 `$0.00625`，DeepSeek 官方接口每条 `$0.0064`，这一句 6 条，约 `$0.038`（约 ¥0.25）。

## 它能做什么

| 工具 | 做什么 |
|---|---|
| `ask` | 去 AI 平台提问；`quote_only` 只报价 |
| `brands` | 回答推荐了谁，附原句 |
| `report` | 指定两批任务编号，对照品牌提及率与引用率。区间重叠时保留两组数值，暂不判断升降 |
| `answer` | 一条回答的全文、来源和证据 |
| `monitor` | 每天或每周自动问，自己设上限 |

未登录时，让助手用 `find` 找出豆包的入口，再用 `describe` 查对应单价。

相关：[数竞品被推荐几次](count-competitor-recommendations.md) · [兼容 OpenAI 的写法](openai-compatible-doubao.md)
