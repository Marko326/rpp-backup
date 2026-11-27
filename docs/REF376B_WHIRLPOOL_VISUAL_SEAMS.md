# REF-376B@ — 潮旋动画与城都连接预览修复（开发候选）

输入为用户实际 REF-376A Worktree，正式基线 `fccc6d636eb66c309aa4d817f42cbebc16d1bb00` (REF-375@)。Gold 对照为用户提供的 pokegold_1.01(2)。本轮不开发任何事件、不开放新图、不更改存档布局，不做正式清理/提交或 ROM 编译。截图最符合 Route41 北端，但未证明截图异常一定源于接缝；以下修复为独立源码证据。

## 潮旋
- Gold 原版 1–4.png 原样复制，四个 quadrant `$32/$33/$42/$43` 各四帧。13-slot 周期第 6–9 slot 分别更新一个 quadrant，52 个有效 tick 循环；不是每帧一次性写 64 字节。
- 限制共享 Johto outdoor atlas 的 Route40/41/Cianwood 环境，复用现有 VBlank/VRAM 安全窗口，地图载入、战斗、菜单传输时不写。WRAM bank2 `$D7A2` 仅存暂态相位，atlas 重载复位；不是 bank1 同地址。ROMX bank $2C；实际链接容量、动画速度与可见连续性待用户编译实测。
- 保留水纹、花、瀑布、A/Party 潮旋功能、$07→$36、浮标、闭合洞口。

## 九条方向连接
Gold connection 预览沿连接轴的源起点 `max(0,-offset-3)`，目标起点 `max(0,offset+3)`，长度 `min(current_axis+3-offset,target_axis)-source_start`。同步调整源、目标和长度，不更改过图坐标/碰撞/warp。地块本身不改。

| 来源 | 方向 | 目标 | 原→新长度 |
|---|---|---|---|
| Route40 | S | Route41 | 10→13 |
| Route40 | E | OlivineCity | 9→12 |
| OlivineCity | W | Route40 | 9→12 |
| Route30 | S | CherrygroveCity | 10→16 |
| Route34 | N | GoldenrodCity | 10→16 |
| Route44 | E | BlackthornCity | 9→12 |
| Route45 | N | BlackthornCity | 10→13 |
| Route45 | W | Route46 | 9→12 |
| Route46 | E | Route45 | 9→12 |

## 全局审计边界
52 条登记方向连接按 Gold offset、实际尺寸、源/目标条带范围及过图 ABI 核对。11 条保留历史裁剪：Route30 N、Route31 W、Route36 E、Route37 N/S、Route38 E/W、Route39 S、Route42 W、Route43 N、Route46 S。当前静态 Gold FLOOR/WATER 可视格模型未发现遗漏非边框地块，不代表实机或未登记 preview-only/corner 全覆盖；不盲目改变过去验收的连接。74 图边框解析恢复，26 张 JOHTO_PILOT 与 Gold 边框一致；48 专用图块集按重映射区分，27 条需人工复核提示并非已证实错误。

## 验证与设备验收
`python tools/validate_current_project.py --gold-root /path/to/pokegold_1.01`，`python tools/johto_active_seam_coverage_gate_291.py --geometry --gold-root /path/to/pokegold_1.01`。源码门禁包含动画素材、guard、相位地址、边界算式与负向回归。实际编译、BANK0/MAP、VRAM 时序、DMG/CGB 及手机未验证。测试四处潮旋的循环、消除、重载，水纹/瀑布、菜单、战斗返回、40/41/浅葱接缝与其余六方向，不新增事件。正式收口等待用户验收。增量与全量补丁二选一。
