# 接入说明

`sculta-mcp` 是 stdio MCP 服务，暴露 4 个工具：

| 工具 | 作用 |
| --- | --- |
| `eval` | 跑 Sculta-Pipe，严格模式自动回滚近似布尔，可顺手出 PNG/GLB |
| `inspect` | 体检：拓扑不变量、特征提取、lint、接触图 |
| `tx` | CoW 快照（事务式建模，错了回滚） |
| `export` | 把会话里的零件导成 glb/step/3mf/stl/obj/svg/blend/png |

## Cursor

`~/.cursor/mcp.json` 里加 `integrations/cursor-mcp.json` 的 `sculta` 条目（本机已配好）。
改完重启 Cursor，在 MCP 面板里应看到 `sculta` 四个工具。

## Claude Desktop

合并 `integrations/claude-desktop.json` 到
`~/Library/Application Support/Claude/claude_desktop_config.json`，重启 App。

## Toonflow / 其他画布类宿主

在宿主的「MCP 服务器」设置里新增一条 stdio 服务：

- 名称：`sculta`
- 命令：`/Users/pin/.local/bin/sculta-mcp`（或 `npx -y -p sculta-3d sculta-mcp`）
- 参数：无

典型用法：让 Agent 先 `eval` 出零件 → `export` 落 `out/<id>/` → 画布引用同一路径的 GLB/PNG。

## 与剪映的关系

剪映 MCP 是**剪映自己暴露给 Agent 的服务端**，`sculta-mcp` 是另一个独立服务端；
两者不能互相注册，只能是**同一个 MCP 客户端同时挂两边**（Cursor / Toonflow / 你自己的 Agent 宿主）。
所以流水线是：Sculta 出 GLB+PNG → 落盘 → 剪映侧当作素材导入；不是 Sculta 直接往剪映里塞节点。
