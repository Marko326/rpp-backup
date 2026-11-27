# CLEAN REF-376@｜Gold 1.01 洞穴对照与正式清理记录

## 1. 基线、版本与收口范围

- 分支：`常规功能备份`。
- 正式 Git 基线：`fccc6d636eb66c309aa4d817f42cbebc16d1bb00`，游戏版本 REF-375。
- 当前清理目标：`REF-376@`。
- 候选工作区重建：实际 `REF-376N(1).zip` → `REF-376N_to_REF-376O.incremental.patch` → `REF-376O_to_REF-376P.incremental.patch`。另用 REF-375 HEAD 全量补丁独立重建；两条路径的受跟踪源码差异已比对。
- 本次不再增加游戏功能。沿用用户此前已验收的 376L/M/N/O 游戏行为；本轮只将版本正式化、整理文档，并补齐审计工具对正式版号及历史洞穴分支形式的兼容。
- 用户此前已说明已完成游戏内项目验收，不要求重复测试。城都战斗返回因战斗系统尚未接入，继续列为待办，不假称通过。
- 不自行编译 ROM，不执行 Git Commit/Push。

## 2. Gold 1.01 漩涡列岛物理对照

Gold 1.01 原版 `maps/WhirlIsland*.asm`、碰撞角色、边框、地图块及 Warp 表已直接对照。专项 `tools/johto_whirl_islands_stage_376f.py --gold-root <Gold 1.01>` 通过。

| 固定地图 ID | 地图 | 活动 Slot | Gold 物理范围/特殊内容 | REF-376 状态 |
|---:|---|---:|---|---|
| 52 | WhirlIslandNW | 74 | NW 外岛、梯子/洞口 | R2 已接入 |
| 53 | WhirlIslandNE | 75 | NE 外岛、单向跳崖 | R2 已接入 |
| 54 | WhirlIslandSW | 76 | SW 外岛、水域 | R2 已接入 |
| 55 | WhirlIslandCave | 78 | 连接洞穴、梯子 | R2 已接入 |
| 56 | WhirlIslandSE | 77 | SE 外岛、水域、独立边框 | R2 已接入 |
| 57 | WhirlIslandB1F | 79 | B1F、梯子/跳崖、Strength 石头 | R2 已接入 |
| 58 | WhirlIslandB2F | 80 | B2F、水域、24 格瀑布 | R2 已接入 |
| 59 | WhirlIslandLugiaChamber | 81 | 深层洞室、水域、原版 Lugia 对象 | 物理图已接入；Lugia 事件不移植 |

Gold 对照结果：八张地图尺寸、地图块、tileset/边框、逐格碰撞角色及 34 条方向 Warp 一致；34 条方向 Warp 构成 17 对互反连接。当前全项目登记 82 张活动地图、248 条方向 Warp。

### 洞口、楼梯、地毯的到达语义

- 目的地碰撞角色为 `CAVE`：进入后模拟一次 DOWN，自动向下步出一格。
- 目的地为 `LADDER`：到达后原地站立，不自动迈步。
- 目的地为 `WARP_CARPET_DOWN`：到达后原地站立，玩家主动按 DOWN 才触发出口。
- 该规则按每个 Warp 目的地的 Gold 碰撞角色核对，不按地图是否属于地下层推断。
- B1F `(17,21)`、B2F `(7,25)` 两个此前遗漏的 CAVE 到达点已补齐；Route41 四个外口保留自动步出。

### Gold 地形与功能对应

- Whirlpool：未消除 `$07` 漩涡可进入，触发原版强制旋转/反向退回；消除后 `$36` 正常通行，浮标碰撞不变。
- Surf：八图原版水域按 Gold 角色启用。
- Waterfall：B2F 原版 24 个瀑布格；保留 Gold tileframe 数据，RPP VBlank 路径负责安全更新。
- Strength：B1F 原版唯一推石对象位于 `(23,26)`，复用擂钵山已验证的目标格与精灵碰撞检查。
- Bike：按 Gold CAVE 地面许可，只允许合法 FLOOR/下行地毯地面；水域、墙、跳崖、梯子和传送格不作为新上车地面。
- Flash：保留手动 Flash 与暗洞配色，并接入项目现有自动询问/跨层照明保持机制。
- Dig/Escape Rope：四个 Route41 外口分别记录入口来源，跨楼层不覆盖；回程落点为 Route41 `(12,18)`、`(36,20)`、`(12,38)`、`(36,46)` 的 FLOOR 格。
- 地点牌：四个外岛显示 1F，B1F/连接洞穴显示 B1F，B2F/Lugia Chamber 显示 B2F；公共 Town Map/Save 地标仍为 Whirl Islands。

## 3. 与 Gold 的明确差异（不隐瞒）

1. Gold 1.01 的 Whirlpool 使用条件要求 Glacier Badge；REF-376 保留 REF-376A 已记录的项目策略，仅检查队伍招式资格，不额外要求 Glacier Badge。这是明确保留的项目差异，不是 Gold 完全一致。
2. 自动 Flash 询问、Yes/No 地点牌交接及 1F/B1F/B2F 地点牌后缀属于 RPP 扩展；Gold 原版不是这套自动询问/后缀流程。
3. Gold 对 Connecting Cave、Lugia Chamber 没有明确写出本项目使用的楼层后缀；Connecting Cave=B1F、Lugia Chamber=B2F 是根据洞口/地毯连接关系作出的拓扑归属推定。
4. Gold 的物件/事件层没有移植：NW/NE/SW/B1F/B2F 原版物品球、B1F 隐藏物品、Lugia 对象/事件均不在本轮；Gold 的 Whirl Islands fishing group/野生遭遇也未接入。B1F 的 Escape Rope 物品拾取因此不在本版，玩家需从其他来源获得道具。
5. 不移植 NPC、训练师、剧情、洛奇亚/银色羽毛事件、野生与钓鱼遭遇。按用户要求事件类一律不改；战斗系统未接入，战斗返回待未来系统完成后测试。
6. Whirl Islands Gold 地形没有要求另行移植 Ice Path 滑冰、PIT、Rock Smash 或 Cut；本版不人为添加这些机制。

## 4. 与其他已改造洞穴的公共行为复核

| 参考洞穴 | 已有公共实现 | REF-376 对齐情况 |
|---|---|---|
| Dark Cave | CAVE 洞口步出、Flash/暗色、Surf、Bike、Dig/Rope、多外口返回 | 对齐；四入口独立记录 |
| Union Cave | 多层楼梯、地毯、洞口及方向 Warp 触发 | 对齐；不混淆 LADDER 与 DOWN 地毯 |
| Ice Path | 多层地点牌、Bike、Strength、边界/碰撞、特殊地形隔离 | 对齐公共门口/地点牌/自行车；不移植无关冰面/PIT |
| Mt. Mortar | 多入口 Dig/Rope、Flash、Surf、Waterfall、Strength、Bike、十处梯子 | 复用 Waterfall/Strength/回程/自行车底座 |
| Rock Tunnel | 手动 Flash、暗洞配色、CAVE 进出与地点牌接力 | 保留公共洞穴行为；自动 Flash 是 RPP 扩展 |

为消除旧审计的误报，工具层同步了 REF-376@ 版本识别、82 张地图/248 条方向 Warp 全局计数，并让旧洞穴审计接受语义等价的 `JR`/`JP` 分支形式。用户手机端七处 JR→JP 修正全部保留，未改回 JR。

## 5. 全局空间与运行代码

- `GetMonHeader` 保留 ROM0 HOME 入口；资料读取主体迁至 BaseStats 同 Bank `$30`，Bank/寄存器恢复顺序保留。
- 最近实际编译证据为 REF-376O Red MAP：ROM0 剩余 110 B，Bank `$30` 剩余 7124 B；ROM0 余量超过项目 64 B 安全线 46 B。
- 该 110 B 是 REF-376O 的实际 MAP 结果；`rppred.map` SHA-256 为 `b1a940afdf64368a1db3999e4a14156cd00c47e94509e166f98b933ea56dc41f`，版本说明明确标记 REF-376O，不是新编译的 REF-376@ MAP。REF-376P 仅工具/文档/版本标签变化；正式版号字符串更短，且没有新增 ROM0 指令，但不能将旧 MAP 伪称为 REF-376@ 新链接证明。
- BANK `$03`、`$04` 仍各仅约 5 B 余量；后续新增代码不可再默认塞入这两个 Bank。
- WRAM/SRAM 布局不变；不新增剧情/事件位，不改变存档结构。

## 6. 实际工作区中额外保留的数据差异

实际 `REF-376N(1).zip` 的 `data/evos_moves.asm` 与 REF-375 基线不同，但该文件差异未出现在 RPP `current_worktree.patch` 中。为遵守前次交接“保留手机实际招式表，不擅自覆盖”的约定：

- 保留当前 Lugia learnset 的既有 `level_move 25, MIRROR_MOVE` 差异；
- 保留当前 Murkrow learnset 的既有 `level_move 20, MIRROR_MOVE` 差异；
- 本轮没有改写这两个 learnset，也没有将其描述为 Gold 一致。
- 01 增量补丁以当前实际工作区为前置，因此不触碰此文件；03 HEAD 全量补丁会包含该既有文件差异，使 01/03 两条路径得到相同最终文件内容。

该数据差异不属于漩涡列岛洞穴工作范围，若以后要恢复 Gold 原版学习表，应单独立项，不要在本次清理中隐式覆盖。

## 7. 当前审计结果

执行命令：

```sh
python tools/validate_current_project.py --gold-root <Gold-1.01-root> --jobs 4
```

结果：

- 23/23 现行源码门禁通过。
- 现行 pytest：243 passed + 320 passed = 563 passed，1 skipped，6 subtests passed，0 failed。
- Gold Whirl Islands 专项：8 张地图、34 条方向 Warp、17 对互反连接通过。
- Whirlpool 专项：几何、强制旋转退回、A/Party 入口、碰撞及关闭的事件 Warp 静态检查通过。
- Warp/Field Move 公共入口：325 项通过。
- 地点牌：328 项通过。
- ASM 局部标签预检：1879 个 ASM 文件通过。
- 地图表长度：82 张活动地图，3 个 ASSERT 检查通过。
- Gold 地图边框：82 张活动地图、26 张共用 tileset 地图检查通过，0 错误；保留 27 条人工复核提示。
- 另行运行 Dark Cave、Gold 暗洞调色、Mt. Mortar、Ice Path Bike/Strength、Union Cave、洞穴边缘、Auto Flash 等专项审计，均通过。
- 未运行全仓历史冻结测试；历史测试不作为本轮全绿声明。

ROM0 preflight 的当前源代码检查通过，但它同时明确报告当前导出内的 N 旧 MAP（29 B）过期、缺少与 REF-376@ 匹配的新 MAP 版本说明及 owner-build 指纹。因此本记录只引用实际收到的 O MAP 110 B，不声称已获得 REF-376@ 新 MAP。

## 8. 缺失资源与构建证据

实际 RPP 源码 ZIP 未附以下源资源：

- `gfx/tilemaps/slotmachine.map`
- `gfx/red/sgbborder.map`
- `gfx/blue/sgbborder.map`

源码存在对应 `INCBIN` 引用；这些文件可能因 RPP ZIP 排除规则而仍保留在用户手机工程中。没有实际源资源时，不能在本环境认证完整 RGBDS 构建；不生成空文件或替代内容。补丁不修改这些资源。

另外缺少：REF-376@ 新 Red MAP/版本说明、完整构建日志、Blue/TEST 同版构建证据。战斗系统未接入，故无战斗返回数据。两张子洞的楼层标签仍按拓扑推定，没有 Gold 明文楼层标注。

## 9. 正式清理三件套

模式 A：三份补丁、两份中文提交日志，全部放在一个 ZIP 中。

1. `01_REF-376P_to_CLEAN_REF-376_INCREMENTAL.patch`：从实际 REF-376P 工作区到 CLEAN；
2. `02_CLEAN_REF-376_TOOL_REVERSE.patch`：从完整 CLEAN 暂时撤下 tools/tests/维护文档，保留游戏功能与正式版号；
3. `03_GIT_fccc6d63_to_CLEAN_REF-376_FULL.patch`：从干净正式 HEAD 到 CLEAN；
4. `04_游戏功能提交日志.md`；
5. `05_工具审计提交日志.md`。

01 与 03 互斥，不可叠加。应用 01 或 03 后先应用 02，提交游戏功能；再执行 `git apply -R 02_CLEAN_REF-376_TOOL_REVERSE.patch` 恢复工具/文档，提交工具/审计。两份日志提供建议提交标题与范围。

应用前用户在真实仓库检查 `git rev-parse HEAD`、`git status --short`、`git apply --check`、`git diff --check`。ZIP 不含 `.git`，不能代替真实 HEAD 核对。助手不编译、不 Commit/Push。
