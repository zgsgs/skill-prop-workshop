# 命名与归档规则

这套规则是**可执行的**：`build.sh` 按目录和 ID 自动决定导出矩阵，`tools/` 按 ID 生成台账。
不符合规则的资产不会被 `build.sh` 收进来（`props/<类别>/<id>.sculta` 是唯一入口）。

## 1. 资产 ID

```
pw-<cat>-<slug>
```

- `pw` 固定前缀（prop-workshop），保证跨项目不撞名。
- `cat` 只有五类，目录名与 ID 里的缩写必须一致：

| 缩写 | 目录 | 典型物件 |
| --- | --- | --- |
| `mec` | `props/mechanical/` | 法兰、支架、螺栓、齿轮、铰链 |
| `ves` | `props/vessel/` | 杯、瓶、罐、碗、托盘 |
| `dis` | `props/display/` | 展台、画框、层架、铭座 |
| `pac` | `props/packaging/` | 礼盒、圆筒、天地盖、内衬 |
| `sig` | `props/signage/` | 铭牌、吊牌、标识牌 |

- `slug` 用小写英文短词，多词用连字符：`pw-mec-lamp-arm`、`pw-pac-tea-tube`。
- **ID 不带版本号**，版本交给 git tag（`v1.0.0`）。同款变体用参数区分，不开新 ID。

## 2. 文件布局

```
props/<cat>/<id>.sculta      # 唯一真源，进 git
out/<id>/<id>.*              # 导出物，不进 git（.gitignore）
out/index.json / INDEX.md    # 台账，由 build.sh 重算
```

- 导出物**永远**只落 `out/`，不手放到 props 或仓库根目录。
- 一个资产 = 一个 `.sculta` 文件；需要多件套（盒身+盒盖）就在同一文件里写多个正式变量名。

## 3. 脚本约定

1. 首行必须是 `units("mm")`——全库统一毫米，3MF/STEP 会带走单位。
2. 文件头两行注释：`# <id> | 尺寸与关键特征 | 用途/出现场景`。
3. 辅助件（刀具体、截面点集、中间布尔结果）变量名以 `_` 开头，`--scene` 导出时自动排除。
4. 最后一个正式变量是主件，放在最后一行；多件套按「由下到上、由内到外」顺序排列。
5. 材质用语义化英文名（`brushed_steel`、`kraft`、`walnut`），不要用 `mat1`/`a`。
6. 所有布尔切割的孔径须与被切件留 0.1–0.2 mm 余量，否则 `--critique` 会报 `PART_INTERSECTION`。

## 4. 门禁（不过就不入库）

- `./build.sh` **0 失败**；
- `out/INDEX.md` 里「全部水密」为 ✅；
- 无 `warnings`（倒角夹紧、布尔近似都算失败）；
- `boolean_approximate` 必须为 false（严格模式会自动回滚近似布尔）。

## 5. 归档

- **项目定稿**：整套 `props/` + `out/<id>/` 按原结构整体打包，归档到网盘 `/NAS/项目/<项目名>/props/`，**不要按文件类型拆开**。
- **资产台账与经验**：`out/INDEX.md` 与踩坑记录同步到本地 Obsidian 知识库的「道具工坊」目录，便于检索复用。
- **代码与历史**：GitHub 仓库 `skill-prop-workshop`，分支即工作区，tag 即定稿版本。
