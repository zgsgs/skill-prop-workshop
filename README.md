# 道具工坊 · prop-workshop

用 [Sculta](https://github.com/wrong-nebula/sculta)（纯 Rust 无头建模内核，~3 MB）批量生产**结构类道具**：
机械件、器皿、展陈、包装、标识。每个道具是一段参数化脚本，改数字就出同款变体；
一条命令同时产出 GLB / STEP / STL / 3MF / 四人视图预览 / 带尺寸矢量蓝图 / 资产台账。

![12 件道具总览](docs/preview.png)

## 为什么用它而不是 Blender

| | 道具工坊 + Sculta | Blender 桌面版 |
| --- | --- | --- |
| 批量出 12 件 + 导出 + 预览 | **3.9 s**（实测） | 每件都要人开 GUI 或写 bpy |
| 单件冷启动 | 0.2–45 ms | 1.3 s 起（无头 bpy） |
| 安装体积 | 3.1 MB | 953 MB |
| 输出 | 水密实体 + 解析 B-rep STEP + 3MF | 以 .blend 为主 |
| 交互雕刻/绑定/动画/光追 | ❌ 不做 | ✅ |

**结论**：它替代的是「AI/脚本去驱动 Blender 做结构件」这段链路，不是 Blender 桌面版本身。

## 安装

```bash
# 方式 A：官方二进制（推荐，macOS arm64 实测 3.08 MB）
curl -fsSL https://raw.githubusercontent.com/wrong-nebula/sculta/main/scripts/install.sh | sh

# 方式 B：npm（WASM，零依赖）
npx -y sculta-3d eval --strict --out part.glb script.sculta

# 方式 C：从 fork 自己编（需要 Rust）
git clone https://github.com/zgsgs/sculta.git && cd sculta && cargo build --release
```

> 国内网络下 `raw.githubusercontent.com` 可能被重置；直接取 release 资产更稳：
> `curl -L --http1.1 -O https://github.com/wrong-nebula/sculta/releases/download/v0.4.7/sculta-macos-aarch64.tar.gz`
> 解压后把 `sculta`、`sculta-mcp` 放进 `~/.local/bin` 即可。

## 用法

```bash
./build.sh                  # 全量：12 个资产约 4 秒
./build.sh pw-mec-gear      # 只跑某个 id（支持片段匹配）
```

产物结构：

```
out/
├── pw-mec-gear/
│   ├── pw-mec-gear.glb      # 通用交换（glTF 2.0，带材质）
│   ├── pw-mec-gear.step     # 解析 B-rep，可进 CAD
│   ├── pw-mec-gear.stl      # 3D 打印
│   ├── pw-mec-gear-quad.png # 四人视图预览
│   └── pw-mec-gear.svg      # 带尺寸标注的矢量蓝图
├── index.json               # 机器读台账
├── INDEX.md                 # 人读台账（体积/包围盒/水密/耗时）
└── CONTACT-SHEET.png        # 总览图
```

## 场景白模（sets/）

`sets/studio-room/` 是一个 6×4.5×3 m 的室内场景，带六个机位与一键出图脚本——
用来给分镜锁空间一致性：改一处家具位置，六个机位的参考板同时跟着变。

```bash
cd sets/studio-room && ./render-shots.sh
```

## 目录

```
props/            参数化真源（唯一入库的建模资产）
  mechanical/     机械件  flange bracket bolt gear
  vessel/         器皿    mug tumbler
  display/        展陈    plinth frame
  packaging/      包装    giftbox tube
  signage/        标识    plate tag
sets/             场景白模（studio-room：室内场景 + 机位表）
tools/            record.py index_md.py contact_sheet.py
integrations/     MCP 配置片段（Cursor / Claude Desktop / Toonflow）
RULES.md          命名、布局、门禁、归档规则
SKILL.md          Agent 使用说明
```

## 现状

- 12 个资产全部**水密、无布尔近似、零 warning**，单件 0.2–45 ms。
- 依赖 Sculta **0.4.7**；上游 API 还在高频变动，升级前先跑 `./build.sh` 过门禁。
- 许可证：本仓库 MIT。Sculta 本体是 **GPL-3.0-or-later**——自用、内部工具、CLI 无碍，对外分发闭源产品需评估开源义务。
