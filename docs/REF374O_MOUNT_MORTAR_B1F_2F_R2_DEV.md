# REF-374O — 擂钵山 B1F / 2F 原版地形与安全往返（开发候选）

## 范围与游戏基线

从 `REF-374N@` 扩展到 `REF-374O@`；原已开放的 72 张地图保持稳定 slot/ID，新追加 ID93/slot72 的 `MountMortar2FInside`、ID94/slot73 的 `MountMortarB1F`，共 74 张地图。用户当前阶段只开发物理洞穴地形、碰撞、双向 Warp 和现有必要 Field Moves；不添加道具、NPC、训练师、宝可梦遭遇或剧情。不修改之前决定保留的跳崖动画等待，暂不做 Waterfall、Whirlpool。

## Gold 原始地图

- 两张地图均为 20×18 blocks、40×36 角色格，`.gold.blk` 和 `.gold_roles.bin` 依 `pokegold_1.01` 原版提取，SHA-256 及角色位置由 `REF374O_deep_floors_contract.json` 冻结。
- **2F**：Gold #1 `(17,33)` 是向下离开的出口地毯，回 1F 外侧 #4；#2 `(3,5)` 是梯子，回 1F 内侧 #6。
- **B1F**：Gold #1 `(3,3)` 梯子回 1F 内侧 #5；#2 `(19,29)` 梯子回 1F 外侧 #7。
- 游戏引擎内部 Warp ordinal 从 0 开始，`JohtoRegisteredWarpRoutes` 新登记四组双向八条路径。既有 Route42 ↔ 外侧三组、外侧 ↔ 内侧四组完全不变。
- **2F 两个出口在原始地图地形中互不连通**（即把水域也计入常规可行走区域亦如此），不可把“两出口必须互通”当作验收条件。需分别验证每个入洞点能原路返回。B1F 两梯子在同一可达区域。

## 移动与兼容

- 独立 ROMX 读取 40×36 Gold role，越界作为墙；普通地面、真实梯子、单向 HOP、UP_WALL、水面分别控制。新地图不是任意 CAVE 图案可穿行；仅目标格命中正确坐标的梯子可踏入。
- **2F 62 条合法 Gold 跳崖方向**沿用共享的两格执行器和落点保护，不改变跳跃时序；B1F 不新增原版以外的跳崖。
- Surf 只能针对原始 WATER 角色，安全上下水；洞内 Fly 禁止，骑车仅许可合法干地；水面图块滚动复用当前擂钵山洞穴特例，不能让其他洞穴岩石误动。Waterfall 碰撞继续封闭。
- 2F 地毯要玩家主动朝 DOWN 离开，抵达时不可立刻传送；B1F 的梯子踩入触发。没有经过验证的 Dig/Escape Rope 出洞来源时继续拒绝，不能退回治疗中心。
- 每个新增活动地图同步补 Header、Source、Bank descriptor、地图登记/Profile、导航索引、音乐、地点牌、Warp 入口审查。只新增两个地图槽，不重排旧存档涉及的稳定 ID。

## 审计与剩余验收

- `tools/johto_mount_mortar_deep_374o_audit.py` 和 `tools/tests/test_johto_mount_mortar_deep_374o.py` 冻结原版角色数据、八条新路线、4 个物件格、2F 跳崖和地图隔离；专项故障注入检查关键分派与角色修改。
- 更新 REF-374K/N、Field Moves/Fly 审计，使其识别新增内容但保留历史原行为约束。静态审计不等于 RGBDS 汇编、Bank 空间、MAP 或运行时行为保证。
- **仍待设备及项目所有者验证：** 四目标 Red/Blue/TEST 的 ROM/MAP，BANK0 至少余 64B；2F 两入口各自可回、B1F 两梯、跳崖后原地状态、Surf 上下岸、水动画、禁止 Fly、返回不自动循环、旧存档/地图刷新。用户未要求我们自行编译，也不执行 Commit/Push。
