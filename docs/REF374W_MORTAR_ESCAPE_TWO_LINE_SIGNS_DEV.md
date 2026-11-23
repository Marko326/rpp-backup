# REF-374W@ — 擂钵山 Dig／Escape Rope 返程与完整 1F Inside／Outside 两行地点框

## 本轮范围（基于 REF-374V@ 开发树）

- **地图层级不改**：擂钵山仍是 4 张 Gold 地图、3 个实际楼层：1F Outside／1F Inside／2F／B1F。角色碰撞、石头、楼梯、Warp 目标不移动。
- **同层地点框**：1F Outside 与 1F Inside 各自有独立身份，过洞口或同层梯子时只在身份变化时重弹。现成 20×4 画框两行内部空间：第 1 行 `Mt.Mortar 1F`（12 字，起始列 4）；第 2 行 `Outside`（7 字，起始列 6）或 `Inside`（6 字，起始列 7）。**全文显示、居中，不使用 Outer／Inner 缩写**；2F、B1F 和其他地图保留此前单行显示。
- **真实跨层**：2F/B1F 仍展示 `Mt.Mortar 2F`／`Mt.Mortar B1F`；道路 ↔ 洞穴仍照原有地点身份切换。
- **Dig／Escape Rope**：新增三个 Route 42 入洞来源的 SAVE-BACKED 记录，以独立有效位和两位来源字段（D84F bits0/3/4/5）存储，不覆盖已有 Union Cave/Ilex/Well/Tower 入口。只接受稳定来源 ID=`JOHTO_ROUTE_42_LOCAL_ID`、目标 ID=`JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID`、来源 Warp 0-based #2/#3/#4；其他内部上下楼梯不改变入洞来源。
- **四张洞穴共用出口**：1F Outside、1F Inside、B1F、2F 统一经过 `JohtoEscapeIsTarget374G` + `JohtoEscapeAllowed374G` 检查，Dig 与 Rope 共用 `CanUseEscapeRope` 门禁，实际传送经过 `TryLoadSpecialFlyWarpData` 与 `JohtoEscapeApply374G`。先于共享的 `JOHTO_DARK_CAVE` tileset 判断稳定 map ID。
- **回程地面**：Route 42 西 `(10,6)`，中 `(28,10)`，东 `(46,8)`，都在原版 60×18 `Route42.roles.bin` FLOOR 格，紧邻各自洞口南侧，不是治疗中心。
- **旧存档安全策略**：没有两个独立有效位和精确来源编码的旧档仍拒绝 Dig／Rope；先真实从 42 号道路重新进山洞才产生有效回程记录，不推断入口、不传送到无效地址。

## 自动验收（源码／Gold 地形层）

- `python tools/johto_mortar_escape_sign_374w_audit.py --root .`：3 个入洞来源，4 张地图，共用 Dig/Rope 路由，落地点 Gold FLOOR，2 行地点框。
- `PYTHONPATH=. pytest -q tools/tests/test_johto_mortar_escape_sign_374w.py`：含完整名字、错误坐标、flag、Dir、资格、文本缺失等 14 处负向故障注入。
- 同时运行擂钵山已有 374M/N/O/Q/R/S/U/V、374G/H 和地图名相关回归。
- `python tools/johto_map_name_sign_audit.py --project .`：跨 74 地图提示路径。
- `python tools/asm_symbol_preflight.py`：不编译的 ASM 本地符号审计。

**重要限制**：静态回归仅证明源码、条件分支文本与 Gold 地形数据合规，不能证明 ROM 分配、BANK0、游戏时序和手机最终表现。本轮按项目规范不编译 ROM、不提交 Git、不把 W 当正式验收。全项目旧统一入口的 `70 张 / REF-369` 旧审计应单独列为旧工具合同问题，不掩饰失败。

## 设备必须复测

1. 从 Route 42 西／中／东三洞口分别进入，在 1F Outside 用 Escape Rope、Dig，确认返至各自原入口南一格，物品仅成功时扣除，Dig 仅在掌握且允许使用时可选。
2. 进入 1F Inside → B1F → 2F 的所有可达路线后再次使用两种逃脱方式，回程保持最初入口，不被中途层间传送覆盖。
3. 旧存档直接加载在山洞而没有有效来源时必须禁止逃脱；先真实出洞再入洞才建立新来源。
4. 所有 4 组同层内外区进出分别弹 `Mt.Mortar 1F / Inside` 与 `Mt.Mortar 1F / Outside` 两行，字完整不溢出；同一张地图原地走动不重复提示；跨层仍显示 B1F/2F。
5. 外侧 3 座梯子与里面其余 7 座、Strength、Surf、正常地形、旧洞穴 Dig/Rope 原路回程回归。

## 打包约定

开发阶段只有一个 ZIP（内部两份互斥 PATCH）：
`01_REF-374V_WORKTREE_TO_REF-374W.patch` 只能用于已应用 374V 的工作树；
`02_REF-373_HEAD_c05a4fc_TO_REF-374W.patch` 只能用于经核验的正式 `c05a4fc9714195983a3c0575c961081e80487ad2` 干净基线。两者**不能叠加**。不做 Git commit、push 或 ROM 编译。
