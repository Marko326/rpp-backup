# REF-375F@｜Party Waterfall 异常跳图路径收敛（开发候选）

## 实测证据和边界

用户上传 `375E.mp4`：从 Mt.Mortar 1F Outside 的 Surf 状态经 START → Pokémon → Waterfall，显示“Seaking used WATERFALL!”后出现白屏及 Vermilion City / 室内外错图；此前用户确认面对同一瀑布按 A 能正常攀瀑。**这是用户实机复现，不是 ROM 模拟器静态测试结果。**当前没有 `wCurMap`、`wd732`、目的地变量的同时段 RAM 记录，因此不能宣布已经证明唯一根因。

## 已确认的源代码路径差异

- A 键：`TryWaterfall` → `Text2_EnterTheText` → 询问 → 使用文本 → `Text3_DrakesDeception` → `JohtoMortarWaterfallStart375B`。
- REF-375E Party：`StartMenu_Pokemon.waterfall` → `JohtoMortarWaterfallMenu375B`，额外再跑 `Text2_EnterTheText`，在菜单尚未释放的情况下立即设置攀瀑状态；随后返回 Bank $04 再走 `RestoreScreenTilesAndReloadTilePatterns` → `ReloadMapData` → `CloseTextDisplay`。
- 正常的 Party Surf、Strength、Flash 直接在 START 已有的文本上下文显示文本，不会嵌套 `Text2_EnterTheText`。这是一处实质性的流程不一致；与“375E 只修双重关闭”的旧假设不同。

## 本轮代码改动

1. Party 的 Waterfall 成功和失败分支只使用已存在的 START 文本环境，失败直接返回 Party；不再次初始化地图精灵/对话 Window，也不提前关闭对话。
2. Bank $04 只保留简短的 ROMX 入口（并缩小调用者）；新 `JohtoMortarWaterfallPartyAction375F` 在 ROMX 完成提示、白屏、完整地图/图形恢复及一次 CloseTextDisplay，**之后**才播放水声并激活攀瀑状态。无写入任何 Fly、Teleport、Dig、目的地或 Warp 标志的代码。
3. A 键正常入口的攀登/碰撞/状态控制、Gold 48 格地形完全不动；A 键确认文本与 Surf/Cut/Strength 风格统一为 `Want to use` / `Waterfall?`，保留 `Wow, it's a huge waterfall.`。
4. 不引入新 WRAM 存储，不改 ROM0 运行代码，不添加场景 Warp。当前仍依赖 `$CD3A` 的既有别名状态，须在 ROM 端跟踪。

## 静态检验与设备验收边界

专项 pytest、Gold 瀑布地形及负向变异检查覆盖当前文本生命周期、调用入口、延迟 arm、回归的 Johto-only/Surf-only 地形限制。本轮已执行 76/76 项 REF-375 A～E/F 专项测试通过（运行当时结果）；这些检查无法跟踪真实游戏 CPU/RAM 或验证 `REF-375E` 跳图根因已消除。继续由用户在独立 SAV 副本上构建 ROM 并手机复验：A 键正常上行、Party 成功上行、Party 非法位置返回菜单不传送、顶部停下、自然下流、切换地图和打开其他菜单。若仍跳城市，记录 `wd732/wDestinationMap/wCurMap/wCurRegion/wCurLocalMapID/wWaterfallClimbing` 在菜单退出前后和第一帧 overworld 的值，切勿覆盖重要存档。

## 自动 Flash 下一阶段评估（本轮未接线）

用户希望关东需队伍已学 Flash + Boulder Badge，城都先只检查队伍是否有人会 Flash，进入暗洞即自动点亮且优先于地名牌弹窗。已确认 `JohtoFlashEligibility349` 的主动菜单入口检查 `wMapPalOffset=6/12`，`JohtoDarkCavePreLCDPalette349` 和 `engine/johto_pilot_runtime.asm` 在地图载入阶段设置暗调色；普通地点牌每帧 `OverworldLoop` 的 `UpdateMapNameSign` 更新，但 Fly/洞内 Warp 可能提前 `PrimeMapNameSignForWarpPad`。因此不能只在 `OverworldLoop` 的地点牌调用前补单一自动检测，必须接到*所有*地图载入/抵达路径并保证 `PrimeMapNameSignForWarpPad` 之前已经完成自动点亮；暗调色与地图画面要在正确 CGB LCD/调色阶段同步，避免开屏闪黑或地点牌后出现 Flash 文字。需单独审计洞内跨楼层继承、进洞和离洞、徽章兼容旧存档、无 Flash 或已亮区域的负向分支。本轮**仅评估，不修改自动 Flash**。

## 项目规范

本轮无 ROM 构建、MAP 与空间余量数据，没有实机动态验收，不执行 Git Commit/Push。两个开发补丁互斥，使用前必须检查本机实际 Git HEAD、工作区及 `git apply --check`；从上传 ZIP 重建的 Git 基线只能证明**文件级**兼容，不等于本地 `.git` commit 对象已经独立验明。
