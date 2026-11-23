# REF-375G@｜Party Waterfall 死机：START 尾调用与 ROM Bank 栈修复（开发候选）

## 用户提供的证据

用户的 `375F.mp4` 展示：A 键 Waterfall 可以返回世界；经 START → Pokémon → Seaking → Waterfall 成功打印 `used WATERFALL!` 后，返回 Overworld 时卡住不继续移动。与 `375E.mp4` 的异常传送不同，不应把静态测试 PASS 等同于该问题已在手机修好。

## 这次源码确认的根因

375F `engine/overworld/field_moves.asm` 的 `JohtoMortarWaterfallPartyAction375F` 在 ROMX 里执行 `call CloseTextDisplay`，随后还尝试播放音效、arm 攀瀑并 `ret`。然而 `home.asm::CloseTextDisplayAfterWindowHide` 内部 `pop af` 用于弹出 `DisplayTextID::` 入栈的**旧 ROM Bank**，然后 `jp UpdateSprites` 而不返回。`call CloseTextDisplay` 新压入的**返回地址**会被错误地弹入 AF，其中低字节被用来选择 ROM Bank，导致原返回栈/Bank 关系损坏。这是 375F 的真实 ABI 错误（无需假设 Warp 目标错）。

旧 375F 的静态测试错误地要求出现 `call CloseTextDisplay` 并把它当成安全流程；因此它“全通过”也无法拦截本次死机。该约束现已撤销并改成负向拦截。

## 375G 最小修复

- `engine/menu/start_sub_menus.asm` 的 `.waterfall` 成功路径不再 `ret`，在 `jp nc,.loop` 失败分支之后直接 **fall through** 到现存的 `.goBackToMap`；该入口原本就被 Party Surf/Strength/Flash/Dig/Teleport 共用。失败仍回 Party。
- `engine/overworld/field_moves.asm` 的 ROMX Helper 仅验证当前场景、显示 `used WATERFALL!` 并等待确认，然后播放音效并设置原本的 `wWaterfallClimbing` armed 状态，正常 `ret` 返回 BANK $04。不再在 ROMX 里调用 `RestoreScreenTilesAndReloadTilePatterns`、`ReloadMapData` 或 `CloseTextDisplay`。
- `Bank $04` 保留原始 `.goBackToMap`：`call RestoreScreenTilesAndReloadTilePatterns` → `call ReloadMapData` → `jp CloseTextDisplay`。该 `jp` 精确保留原 `DisplayTextID` 的 Bank 保存/弹栈契约，避免 375F `call` 导致的栈错位。此改动移除一个 `ret` 指令，**不增加** BANK $04 执行代码容量；ROMX Helper 则缩短。
- Waterfall 原 A 键路径、Gold 48 格角色、自然向下水流、碰撞门槛、其他 Field Moves、文字 `Want to use / Waterfall?` 均不修改。没有新增 Warp 或目的地变量写入。

## 回归检查与故障注入

运行原 375A/B/C/D/E 套件（更新至接受开发版本 G），对旧 375D/E 检查器错误约束进行修正，要求 ROMX Helper 不得再直接调用任何 CloseTextDisplay/地图恢复，且 BANK $04 `.waterfall` 必须无多余 `ret` 地落入 `.goBackToMap`。负向注入 `call CloseTextDisplay` 回到 Helper、尾 `jp` 改 `call`、成功路径额外 `ret`、移除 arm、重复 Text2 等必须触发 FAIL。

源码级检查仅验证调用形态及跨 Bank ABI，**不是 ROM 构建、LCD/硬件模拟或手机真机验证**。`wWaterfallClimbing` 仍复用 `$CD3A`（NPC 脚本和图鉴也写过该地址），暂未证明生命周期在所有路径安全。对于此前 375E 的 Vermilion City 异常是否完全消失，仍需要独立 SAV 实机复验和必要时记录 `wd732/wDestinationMap/wCurMap/wCurRegion/wCurLocalMapID/wWaterfallClimbing`。

## 设备验收重点

以 SAV 副本验证：（1）A 键成功、取消；（2）Party 在合法瀑布前使用成功，确认后返回当前 Mt.Mortar 地图、自动向上、顶部停止；（3）不合法位置的 Party 失败返回不关闭 Party；（4）其他 Surf/Strength/Cut/Flash/Dig/Fly 菜单退出无回归；（5）自然向下水流、换图和再次进洞；（6）多次重复使用时无卡死、异常城镇跳转或花屏。未获用户实测结果前仍是开发候选。

本轮不进行 ROM 编译、链接、提交或推送；自动 Flash 仅保留先前评估，不纳入本补丁。
