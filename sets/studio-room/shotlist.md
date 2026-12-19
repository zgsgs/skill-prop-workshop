# 机位表 · 文创工作室

坐标系：Z 轴向上，单位 mm，原点在房间地面中心。房间 6000 × 4500 × 3000，前侧（−Y）敞开供机位进退。

| 机位 | 景别/用途 | eye (mm) | target (mm) | fov_y | 出图 |
| --- | --- | --- | --- | --- | --- |
| `wide` | 全景，交代空间关系 | 2600, −3900, 1700 | −200, 600, 950 | 42° | `shots/shot_wide.png` |
| `front` | 正面中景，对称构图基准 | −300, −3400, 1500 | −300, 900, 950 | 40° | `shots/shot_front.png` |
| `desk` | 工作台过肩，右手进画 | 500, −1250, 1150 | −350, 1500, 800 | 45° | `shots/shot_desk.png` |
| `reverse` | 反打，从窗侧回望入口 | 1700, −1900, 1650 | −1000, 1900, 1100 | 44° | `shots/shot_reverse.png` |
| `detail` | 台灯特写，贴面压近 | −320, −500, 1120 | −780, 1830, 1030 | 38° | `shots/shot_detail.png` |
| `top` | 俯视总览，走位/道具摆位核对 | 600, −1400, 3300 | 0, 300, 300 | 45° | `shots/shot_top.png` |

## 改机位

拷一份 `cam_xxx.json`，改 `eye` / `target` / `fov_y_degrees` 即可（`width`/`height` 决定构图比，分镜建议 1280×720）。
`up` 固定 `[0,0,1]`，不要改成水平，否则画面会翻滚。

## 出图

```bash
./render-shots.sh          # 全部机位重出
sculta render --scene --camera cam_wide.json --out /tmp/t.png set.sculta
```
