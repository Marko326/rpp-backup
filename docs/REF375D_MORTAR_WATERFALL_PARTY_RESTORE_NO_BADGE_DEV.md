# REF-375D 开发修复：Waterfall Party 花屏与徽章门槛

## 问题和依据

用户 375C 手机截图显示：Party 菜单对已学 Waterfall 的宝可梦选择 Field Move 后，擂钵山瀑布/陆地图块异常；此前 REF-375C 测试表明自然水流向下可用。旧 `engine/menu/start_sub_menus.asm` 的 `.waterfall` 成功返回直接执行 `CloseTextDisplay`，但 Party 菜单覆盖的 overworld VRAM 需要经 `.goBackToMap` 的 `RestoreScreenTilesAndReloadTilePatterns` 及 `ReloadMapData` 全量恢复。该路径与 Surf、Strength 相同，且调用后仍保留 `wWaterfallClimbing`。图像恢复是源码层根因假设，待 ROM 手机验证。

## 本轮改动

1. Party Waterfall 成功后白屏再走 `.goBackToMap`，失败继续 `.loop`，避免跳过完整恢复；保留向上移动标记。
2. A 键 `TryWaterfall` 和 Party `JohtoMortarWaterfallMenu375B` 删除 Rising Badge 检查；删除仅供该技能使用的 Badge 提示及 `JohtoMortarWaterfallBadgeAllowed375B`。**不改变 Surf/Flash/Strength 等其他招式现有门槛。**
3. Waterfall 仍要求选中的宝可梦确实学过技能（Party 原有扫描，A 键 `HasPartyMove`）、当前为城都 1F Outside、Surf 状态、向上面对原版 WATERFALL 角色格；Party 中仅城都列出 Waterfall。普通冲浪向下顺流的 REF-375C 行为保留。
4. 不动 Gold 原版地图及碰撞，地标索引、HM07 发放、NPC/道具/剧情继续等待独立版本；不改变 BANK0 文件。

## 验证边界

新增源码路径／负向故障注入检查，不代表 ROM 链接、VRAM 时序和真机问题已被证明解决。下一次重点实测：Party 已会技能且无 Rising Badge 时，瀑布底部发技能、图块正确恢复并向上到顶；A 键同样无需徽章；无技能不会成功；自然下流不受影响；关都隐藏 Waterfall，其他 Field Moves 不受影响。
