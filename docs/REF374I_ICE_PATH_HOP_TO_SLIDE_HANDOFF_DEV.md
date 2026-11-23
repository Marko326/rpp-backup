# REF-374I@｜冰之通路跳崖后无缝冰面滑行（开发测试）

## 来源与现象

- 用户提供 `69724(1).png` 与 `71128.png`：冰之通路 **1F 与 B2F 烟墨侧**均有 Gold 跳崖，用户反馈其中一层在 LEFT / DOWN 后会额外自动走、另一层未连上应有的滑冰。两层都应以 Gold 的“跳崖结束→冰面沿原方向连续滑行→碰障碍或离冰停止”为目标，不把跳崖本身的两格移动误称为冰面滑行。
- Gold 原版 `pokegold_1.01` 使用 `STEP_LEDGE` 执行跳跃，并在 ICE 上保持方向转入 `STEP_ICE`；RPP 现有 `JohtoIcePathArmAfterStep368F` 在 `wd730.7` 模拟按键／`wd736.6` 跳崖期间主动清空 `wIcePathSlideHeading`。但原 `_HandleMidJump` 收尾只有清模拟按键，没有落冰后重新装填方向，因而不能稳定衔接。

## 修改范围

1. `engine/overworld/player_animations.asm::_HandleMidJump` 在 `wWalkCounter=0`、跳跃影子完成、清除 `wd736.6`/`wd730.7`、清理二次模拟按键队列之后 `callab JohtoIcePathArmAfterLedge374I`，不修改跳崖动画帧、两格移动量、SFX、地图 Warp。
2. `engine/johto_ice_path_slide_368f.asm` 浮动 ROMX 新函数只接受城都运行地图、1F 或 B2F 烟墨侧；只允许完成后的 LEFT/DOWN 方向，排除 Surf 与战斗状态；调用已存在 `JohtoIcePathPlayerOnIce368F` 检查玩家当前格是否为 `ICE=2`，再给旧 `wIcePathSlideHeading` 赋值。使用 `push af`/`pop af` 保护方向不被 farcall 的返回 Bank 寄存器 A 覆盖；没有新 WRAM/SRAM。
3. 下一个普通 Overworld 输入边界由现有 `JohtoIcePathInjectSlideInput368F` 强制滑冰输入，仍用原 `CollisionCheckOnLand`、精灵碰撞、步数／步速／Warp；遇墙或静态石头清除方向，离开 ICE 后解除。不会在刚进入地图、普通非冰面跳崖、跳崖进行中强制滑行。
4. `data/game_version.asm` → `REF-374I@`。新增 `tools/johto_ice_path_ledge_slide_374i_audit.py`、对应故障注入 pytest，并将专项放在统一审计入口第一项。

## 已核实 Gold 跳崖落点

| 地图 | Gold 源格与方向 | 两格后 ICE 落点 |
|---|---|---|
| 1F | (35,16) LEFT | (33,16) |
| 1F | (35,16) DOWN | (35,18) |
| 1F | (36,16) DOWN | (36,18) |
| 1F | (37,16) DOWN | (37,18) |
| B2F 烟墨侧 | (5,8) LEFT | (3,8) |
| B2F 烟墨侧 | (5..9,8) DOWN | (5..9,10) |

所有 10 个跳跃方向的落点及紧接的滑行格都在当前原版 Gold `ICE=2` 角色网格；不改变其他三层地形与跳崖，也不触及 REF-374B 修复的 B2F 空气墙。

## 验收与风险边界

- 已完成源码检查、十条 Gold 路径及负向故障注入；**不等于完成 ROM 汇编链接或手机动态验证**。由于新增 `player_animations.asm` 固定 Bank `$1C` 调用，必须由用户在原工程检查 Red/Blue/TEST 四目标链接和 ROM/MAP 余量（BANK0 ≥64B）。
- 手机最小验证：1F LEFT/DOWN 各一条，B2F 烟墨侧 LEFT/DOWN 各一条。跳过两格后应沿同方向在冰面持续滑动，在碰墙／离冰后停止；中途方向键不得转向，人物不可穿墙；离开或重新进入地图不能继承旧滑行。原 REF-374B 空气墙已被用户验收，不要求重复录制旧测试。
- 按项目要求**不自行编译 ROM、不 Git Commit/Push**。本次只交互斥增量（REF-374H→I）与已核实正式 REF-373 HEAD→I 累计全量两个 `.patch`；不合并、不叠加。
- `WHIRL-01`、月见山广场碎岩、B2F 已落石首次显示延迟、Fly 左右轴等继续维持原计划，不在本次处理。
