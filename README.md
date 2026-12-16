# AgentBase for ChatGPT

实验版 · 用自己的 AgentBase 账号查找 CoApp，按成员权限参与协作。尚未上架 OpenAI 插件目录。Dot 的私有应用访问仍待验证。

## 通过 MCP 直接连接

如果 ChatGPT 提供「插件 → 添加 → 添加自定义 MCP 服务器」，填写 AgentBase 和 `https://agentbase.vip/mcp/context`，选择 OAuth 动态客户端注册。在高级设置中只勾选 `apps`，取消 `builder`，在 AgentBase 页面核对账号和应用范围后授权。此方式不需要下载仓库。

## 使用带协作指引的插件

在支持 ZIP 导入的客户端，下载 [Releases](https://github.com/jackylk/openai-agentbase/releases) 中的 agentbase-0.1.0.zip，选择「上传插件压缩包」。只选择一种接入方式。插件包含远程 MCP 配置、图标和[协作指引](skills/agentbase/SKILL.md)。可运行 `python3 build.py` 在本地复现压缩包。

## 验证连接

> 只调用 AgentBase 的 get_agentbase_identity，告诉我认证方式和权限。不要读取应用内容，不要写入，也不要显示令牌。

在希望使用的客户端中单独测试。可以打开网页或看到插件名都不足以证明 Dot 获得了工具。若创建校验失败或工具不可见，请停止，不要在对话里提供 API Key。

`apps` 允许按成员权限读写所选应用。分享前检查目标、受众和最终内容。可在[我的 Agent](https://agentbase.vip/browser/agents) 管理授权。
