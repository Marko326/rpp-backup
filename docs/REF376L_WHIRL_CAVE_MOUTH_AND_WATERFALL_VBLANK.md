# REF-376L@ — Whirl Islands 洞口到达与 B2F 瀑布动画修复

## 本轮范围

只修复 Gold 原版八张漩涡列岛地图的洞口到达步出和 B2F 瀑布 VBlank 调度；不新增地图、不改事件、不改原始 `.blk`/`.bst`/Gold collision role 资源，不改 SRAM/WRAM 布局。

## 1. 34 个方向 Warp 全量分类

逐一解析 Gold 1.01 目标 Warp 的 `source_role`，并用 `trace_arrival` 检查实际到达行为：

- `CAVE`：到达后模拟一次 `D_DOWN`，复用 `PlayerStepOutFromDoor`。
- `LADDER`：保持原地站立，保留 Gold 内部楼梯。
- `WARP_CARPET_DOWN`：保持原地站立，玩家主动按 DOWN 才触发出口；其下方是 WALL，不能自动走。

本轮补齐两个遗漏的 CAVE 目标：

| 目标地图 | Gold 到达坐标 | 目标角色 | 自动步出后坐标 | 下方角色 |
|---|---:|---|---:|---|
| B1F | `(17,21)` | CAVE `$07` | `(17,22)` | HOP_DOWN |
| B2F | `(7,25)` | CAVE `$07` | `(7,26)` | FLOOR |

Route41 的四个 CAVE 洞口原有 `D_DOWN` profile 保留。NW/NE/SW/SE、连接洞穴、Lugia Chamber 的 DOWN carpet 和全部真实 LADDER 到达继续原地站立。

## 2. B2F waterfall 动画

- Gold B2F waterfall block `$2C` 的16个 tile 引用 `$40`；原版 tileset 的 `$40` 缓冲式 `Read → Scroll ×3 → Write` 算法保留。
- `JohtoMtMortarAnimateCaveWater374M` 已有 Whirl B2F map ID 分支；本轮修复其调度时序：在 `GbcVBlankHook` 的其他移动图块 writer 之前调用。
- 安全门槛从 `LY<$96` 放宽到 `LY<$98`，仍要求 LCD mode 1、VRAM bank 0，并受 `hMapLoadVRAMSafeFlag` 保护；每次只执行一个16字节读/写阶段。
- `JOHTO_DARK_CAVE` tileset header 仍保持 INDOOR，不全局改变暗洞动画模式。

## 3. 验收边界

源码审计验证34个 Warp 方向、CAVE/LADDER/CARPET 到达行为和 VBlank 调度顺序；静态审计不能证明实际 ROM 的扫描线时序。需要用户编译 Red 并提供最新 MAP，手机录像确认 B1F/B2F 洞口自动步出、B1F HOP_DOWN 行为、B2F waterfall 连续动画、菜单/战斗/地图重载后的动画恢复。

本轮未编译 ROM、未生成 MAP、未 Commit/Push。`SURF-SPEED-01` 按住 B 加速冲浪仍留在 TODO。
