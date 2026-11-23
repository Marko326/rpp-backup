# REF-375C@ — 擂钵山 Gold 瀑布水流反馈、城都专用 Party Waterfall

## 本轮基线／范围

- 以 REF-375B@ 已交付的开发候选为增量前置状态。没有新的手机工作区 ZIP，用户当前源码可能另有修改，应用前须在其仓库先 `git apply --check`。
- 既有已核实正式 Git HEAD：REF-373 `c05a4fc9714195983a3c0575c961081e80487ad2`。全量补丁由已恢复的干净 HEAD 生成；除非用户提供新提交记录，不擅自推定 HEAD 发生变化。
- 这版只补 Gold 的瀑布自然下行水流反馈、Party 菜单仅在城都显示 Waterfall，以及必要静态回归。不实现 HM07 道具、地图物品、NPC、剧情、地标索引等其他项目。

## 视频与 Gold ASM 比对

- `375B.mp4`：0.686–2.193 秒按住 UP、约 3 秒显示 `Wow, it's a huge waterfall.`。角色在瀑布边缘的反馈与 Gold 对照视频不完全一致。
- `GOLD版攀瀑.mp4`：多次 UP（约 0.803–3.867 秒）；约 9 秒显示相同瀑布提示。两个录像的开始位置与按键时间不完全一致，不能凭出现字幕的秒数证明一处具体的地图碰撞错误。
- Gold `engine/overworld/player_movement.asm` 的 `CheckTile` 将原版 `COLL_WATERFALL` 作为 `HI_NYBBLE_CURRENT`，默认强制 DOWN。Gold `engine/events/overworld.asm` 的 `TryWaterfallOW` 另外处理有 Waterfall 招式与 Rising Badge 时向 UP 的技能攀登。
- REF-375B 仅做专用向上攀登，并将其他普通进入 WATERFALL 的动作视为阻挡；REF-375C 在不修改碰撞资源的情况下让合法 Surf 玩家可以步入 Gold WATERFALL 角色格并被自然水流推下，保留有资格向上攀登的优先级。

## 运行时改动

1. 在擂钵山 1F Outside 的 `LandDecision` 与 `SurfDecision` 中，只有 Surf 状态、前方原版 WATERFALL=9、移动方向 UP/DOWN、玩家当前格为原版 WATER=2 或 WATERFALL=9 才按水面通行。这不放开左右侧向穿越、墙、其他地图或普通陆地。
2. `JohtoMortarWaterfallInjectInput375B` 在 `wWaterfallClimbing` 非 `ARMED/MOVING` 时，只有玩家已经处于原版 WATERFALL=9 且仍在该地图合法 Surf 状态时才覆盖方向为 DOWN；自动攀瀑已启动则仍优先强制 UP。使用已有碰撞／连续移动流程，在非瀑布水格结束强制方向。
3. 防止抢占脚本、跳崖、战斗等输入所有权；不写入新的 SRAM/WRAM；不修改 BANK0 文件；不调整 Gold `.blk`、`.gold_roles.bin` 或其它洞穴。
4. `GetMonFieldMoves` 只在扫描到队伍中确有 `WATERFALL` 时额外检查 `wCurRegion == MAP_REGION_JOHTO`；其他 Field Moves 在关都／城都沿用已有菜单行为。若没学这招，队伍菜单本来就不出现此项。

## 获取招式和验收缺口

当前项目机器表只有 HM01–HM05，**未实现 HM07 Waterfall 教学道具**。已有升级招式：角金鱼／金鱼王等级 32、海星星等级 28；暴鲤龙升级表有 level 1 Waterfall，但已进化的个体不代表必然已有该招。为了测试，应使用确实学会 Waterfall 的有效宝可梦及 Rising Badge，不给玩家直接新增/解锁招式，不绕过徽章资格。

## 建议设备验证

- 1F Outside 原版 WATERFALL 48 格，x=16..23、y=18..23；下方 `(x,24)`、上方 `(x,17)` 都是 Gold WATER。
- **不需要会 Waterfall**：冲浪从 `(x,24)` 向 UP 进入瀑布，随后被水流向下带回；从 `(x,17)` 向 DOWN 进入并向下随流走出；在非 Surf 状态和侧向、墙体／地图外不得穿行。
- **有技能且 Rising Badge**：从 `(x,24)` 面向 UP 按 A 发动技能或通过该宝可梦的 Party 菜单选择 Waterfall，向 UP 攀登并在 `(x,17)` 普通水面停止。
- 无资格时 A 键原版提示 `Wow, it's a huge waterfall.`；仅当**持有已学技能的宝可梦**才会出现使用询问。
- 关都地区，即使宝可梦会 Waterfall，其 Party 菜单也不展示 Waterfall；返回城都后展示。其他 Field Move 的显示、Dig/绳、Flash、楼梯、冰面、Surf 应保持原样。

测试为源码／Gold 网格／故障注入层，非 ROM 帧级；未进行项目要求禁止的 RGBDS ROM 构建或 Git 提交。新版本的自然下行与上行优先级尤其需要用户手机复测。
