---
name: prop-workshop
description: >
  道具工坊：用 Sculta（纯 Rust 无头建模内核）批量生产结构类 3D 道具资产——机械件、器皿、展陈、包装、标识，
  一条命令从 .sculta 脚本出 GLB/STEP/STL/3MF + 四人视图预览 + 带尺寸矢量蓝图 + 资产台账。
  当用户要「出一批道具/展品/包装/铭牌模型」「要能进 CAD 或 3D 打印的零件」「给短剧或展陈做实体道具」「把某个物件参数化批量变体」时使用。
  不负责角色、绑定、动画、光追渲染——那些仍走 Blender/其他引擎。
metadata:
  version: v1
  requires:
    bins: ["sculta"]
  cliHelp: "sculta --help; sculta spec"
---

# 道具工坊（prop-workshop）

## 这是什么

Sculta 是纯 Rust 的无头几何内核（CLI + WASM + MCP），替代「无头 Blender + bpy 脚本」这条路。
本工坊在它之上沉淀了**道具资产的真源库 + 批量出片产线 + 命名归档规则 + 门禁**。
所有资产都是**参数化脚本**：改一个数字就能出「同款不同尺寸」的变体，不需要重新建模。

## 快速开始

```bash
cd ~/DoubaoWork/skills/prop-workshop
./build.sh                 # 全量重出，约 4 秒出 12 个资产
./build.sh pw-mec-gear     # 只跑某个 id
sculta eval --scene --critique --out /tmp/x.glb --render /tmp/x.png props/mechanical/pw-mec-flange.sculta
```

产物：`out/<id>/<id>.glb|.step|.stl|.3mf`、`<id>-quad.png`（四人视图）、`<id>.svg`（带尺寸蓝图），
外加 `out/index.json`、`out/INDEX.md`（台账）、`out/CONTACT-SHEET.png`（总览图）。

## 新增一个道具

1. 在 `props/<类别>/` 下建 `<id>.sculta`，`<id>` 命名见 `RULES.md`；
2. 首行 `units("mm")`，头两行写 `# <id> | 尺寸/特征 | 用途`；
3. 辅助件变量一律以 `_` 开头（`--scene` 导出时会自动排除）；
4. 最后一个表达式是要导出的主件（多件套就把每件都写成正式变量名并各占一行）；
5. `./build.sh <id>` 跑通 → 台账自动更新。**必须 0 失败、全水密、无 warning 才算过关。**

## 导出矩阵

| 类别 | 默认导出 | 追加 | profile |
| --- | --- | --- | --- |
| mechanical 机械件 | glb + quad png | step stl svg | mechanical |
| vessel 器皿 | glb + quad png | stl 3mf | general |
| display 展陈 | glb + quad png | step 3mf svg | general |
| packaging 包装 | glb + quad png | 3mf stl | print |
| signage 标识 | glb + quad png | svg step | general |

## Sculta 0.4.7 的已知坑（踩过，别再踩）

- **`--view quad` 的左上 FRONT 格在扁平板件上会退化成镜像 ISO 视图**（标签文字左右翻转）。要正经前视图就单独 `--view front`，或直接用 `--draw` 的 SVG 蓝图。
- **列表推导只支持单层 `for`**：`[(x,y,0) for x in xs for y in ys]` 会报 `expected ']'`。坐标网格在外面（Python）生成后贴进来。
- **细分曲面有 20 万面硬上限**，超限先算几秒才报错，别对高密度网格叠 `subsurf`。
- **倒角宽度会被静默夹紧**（如齿轮齿根）并给一行 WARN；想要零警告就把宽度压到夹紧值以下，或者干脆不倒。
- **`cut()/add()` 只认 `at=`**，方向靠先把刀具体 `| rot()` 转好。
- 长螺纹末端收尾略钝，需要干净端面就再 `cut` 一刀平端。

## 与其他环节衔接

- **预览/包装镜头**：`<id>-quad.png` 可直接进剪辑时间线；需要单角度就 `--view iso --size 1024`。
- **3D 打印**：`packaging`/`vessel` 已按 `--profile print` 出 3MF/STL，单位随文件走。
- **CAD/工程**：`mechanical` 出的 STEP 是解析 B-rep（真 CYLINDRICAL_SURFACE + 精确圆），可直接进 Fusion/SolidWorks/FreeCAD。
- **Agent 调用**：`sculta-mcp`（stdio，4 个工具 eval/inspect/tx/export）配置见 `integrations/`。
