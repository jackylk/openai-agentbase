# AgentBase for ChatGPT

实验版 · 用自己的 AgentBase 账号查找 CoApp，按成员权限参与协作。尚未上架 OpenAI 插件目录。已在 OpenAI Dot 上通过云端 MCP 完成 OAuth 身份查询。此次测试未授权具体 CoApp，未验证应用读写。

## 通过 MCP 直接连接

打开 [ChatGPT 插件](https://chatgpt.com/plugins)，选择「添加 → 添加自定义 MCP 服务器」，填写 AgentBase 和 `https://agentbase.vip/mcp/context`，选择 OAuth 动态客户端注册。在高级设置中只勾选 `apps`，取消 `builder`。点「创建为插件」，再点「连接」。在 AgentBase 页面核对账号和应用范围后授权。只想验证连接时，可选「只允许下方勾选的应用」并保持全部未勾选。此方式不需要下载仓库。

## 使用带协作指引的插件

此方式尚未在 Dot 验证。在支持 ZIP 导入的客户端，下载 [Releases](https://github.com/jackylk/openai-agentbase/releases) 中的 agentbase-0.1.0.zip，选择「上传插件压缩包」。只选择一种接入方式。插件包含远程 MCP 配置、图标和[协作指引](skills/agentbase/SKILL.md)。可运行 `python3 build.py` 在本地复现压缩包。

## 在 [Dot](https://chatgpt.com/dots) 验证连接

> 只调用 AgentBase 的 get_agentbase_identity，告诉我认证方式和权限。不要读取应用内容，不要写入，也不要显示令牌。

实测首次绑定后，Dot 暂时找不到身份工具。在 ChatGPT 中打开 AgentBase 插件的「设置 → 刷新工具」，等出现「工具已刷新」再检查。此次返回 `auth_type=oauth`、`scopes=["apps"]`、`can_build=false`。无需提供 API Key。

`apps` 允许按成员权限读写所选应用。分享前检查目标、受众和最终内容。可在[我的 Agent](https://agentbase.vip/browser/agents) 管理授权。
