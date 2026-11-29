# 接入与接口（当前可用契约）

## 接入一次，按需调用

在 Inflow 登录后，打开“存储与同步”中的 Agent 访问，创建专用只读令牌。令牌仅显示一次、30 天过期、可撤销。由客户端的密钥/环境管理机制提供 `INFLOW_TOKEN`；`INFLOW_URL` 为 `https://inflow.vivid-dream.online`。不要要求用户把令牌发到聊天，也不要从应用数据库、系统钥匙串或其他配置搜集登录会话。缺少凭据时请用户在本机安全配置。

MCP 客户端启动命令为 `python3 <skill-dir>/scripts/inflow.py mcp`，工作环境注入上述两个变量。它是本地 stdio 桥，数据和检索始终在云端，不是本地数据库。旧入口 `tools/cloud_mcp/server.py` 仍可用。当前没有可直接填写的远程 `/mcp` URL；不要臆造地址或自动改用户全局 MCP 配置。具体客户端的密钥配置方式按其实际支持处理。

没有 MCP 时可以运行 `scripts/inflow.py folders|find|search|read`。命令读取相同的环境变量；CLI 额外拒绝普通登录会话（要求 `inflow_agent_` 前缀）。不接受 token/密码参数。HTTPS 是默认要求，仅隔离测试允许 loopback HTTP。HTTP 重定向被拒绝，防止把授权转交其他地址。

## 四个只读工具

参数与机器可读输入 schema 见[tools.schema.json](tools.schema.json)（同时导出到项目 `docs/agent-tools.schema.json`），以所连接工具的 schema 为准；本表描述现有实现，不承诺额外参数。

| 工具 | 参数 | 返回要点 |
| --- | --- | --- |
| `list_folders` | 无 | `folders[]`：id、name、parent_id、created_at、updated_at |
| `find_entries` | query?、folder_id?、offset?、before?、limit? | entries[] 元数据/摘要、has_more、next_offset、next_before、search_scope |
| `search_text` | query 必填非空；其余同上 | 与列表相同的返回，使用字面短语检索 |
| `read_entry` | id 必填、start_line?、line_count? | id、folder_id、version、tags、updated_at、ocr_status、source、带行号 text、attachments、total_lines、truncated、next_line |

工具 limit 默认30、范围1–100；CLI 默认5。read_entry 默认从1开始读100行、上限200；CLI默认40行。工具不支持 tags 参数（原始 HTTP 列表支持）；不应额外发明 `recursive`、`semantic`、`regex`、`path`、`sort` 等参数。CLI 输出超过24,000字符时返回错误而非静默截断；MCP目前没有同等整体字符预算，调用方应主动缩小页数。读取选中行超过20,000字符会报错，当前没有字符级续读游标。

分页优先：相同 query/folder_id/limit + `offset=next_offset`。不要同时推进 next_before 和 next_offset。旧 next_before 只有 created_at，可能漏掉相同时间戳的记录，不作为可靠完整遍历依据；offset也不是并发快照。`has_more=true` 可能只是本页刚好满，允许下一页为空。read_entry 每页重新读取记录，若 version 改变，重新核对原文再引用。

`folder_id` 省略=全部，空字符串=收件箱，ID=仅该目录，不含子目录。目录名可能重复，使用父子关系消歧，不能随便选同名目录。当前令牌覆盖整个账号；客户端选某目录不会变成服务端授权范围。

## 直接 HTTP 接口

所有请求通过 HTTPS，`Authorization: Bearer <agent-token>`；不把 token 加到 query 或 source 链接中。账号由令牌确定，不接受调用方传 user_id。只读令牌在服务器拒绝写方法及账号/令牌管理。

| HTTP | 用途 |
| --- | --- |
| `GET /api/folders` | 目录层级 |
| `GET /api/entries?query=…&folder_id=…&offset=0&limit=5` | 原始记录列表/检索；不传 query 则浏览 |
| `GET /api/entries/{id}` | 完整记录（不是 MCP 的行分页格式） |
| `GET /api/entries/{id}/attachments/{block}` | 需鉴权的原始附件二进制；不是公开分享地址 |

HTTP 的 query/folder_id 语义同上；tags 使用重复查询参数，语义 AND；limit范围1–200。HTTP列表返回完整 Entry，响应较大；MCP/CLI才转换为摘要。HTTP raw Entry中的 document 是结构化有序 blocks，旧记录可能为空；MCP按文本/附件顺序生成虚拟行号，再附服务端 OCR 文字。

HTTP 401=凭据无效/过期/撤销；403=权限不允许；404=不可访问或不存在，不能探测其他用户；422=参数错误；5xx/网络故障=暂时失败。当前 API JSON 错误体为 `{"detail":"…"}`，不是设计中的统一业务错误码。CLI/MCP只返回脱敏错误，不应回显服务器原始错误体、凭据或重定向目标。失败与“没有结果”必须区分。

CLI/MCP只读，不提供附件下载、写记录、目录管理、OCR重试或授权管理。要查看原始附件，须由具备鉴权下载能力的调用方访问上面的附件 GET，并按实际文件类型解析；不能把任意 URL 当成附件跳转。
