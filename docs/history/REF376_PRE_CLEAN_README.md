> 历史档案：此文件保留 REF-376P 清理前的开发记录/长期待办。它不代表当前版本状态；当前状态以根目录 README.md、FEATURES.md、TODO.md 和 docs/CLEAN_REF376_FINAL_ACCEPTANCE.md 为准。

# REF-376P@ — 审计闭环与 MAP 版本证据（开发候选）

已收到用户 `rppred.zip` 的 REF-376O Red MAP 及 RPP 版本说明：ROM0 110 B（N 29 B，释放81 B，超过64 B安全线46 B），Bank $30 7124 B，HOME GetMonHeader $152C，GetMonHeaderBanked376O $30:$5455。O MAP 是历史实测证据，不能作为 P 的新链接证明。P 只更新等长版本字符串、审计/测试和文档，不改游戏行为、地图、事件、WRAM/SRAM，不增加 ROM0 指令长度。补齐楼层后缀完整控制流（包括 Mansion/Seafoam 地下层省空格特例），严格 MAP 门禁新增 Red MAP 版本说明与源码 db 版本一致性；可选用户构建时记录的源码输入/MAP SHA256 用于同版本复核。P 未编译，O/P 实际手机完整工作区、P 新 MAP/版本说明、完整编译日志、Blue/TEST 构建和统一实机验收仍缺。B 键冲浪加速保留 TODO；城都战斗返回待系统接入。详见 `docs/REF376P_AUDIT_EVIDENCE.md`。

# REF-376O@ — 审查整改与 ROM0 安全余量候选

实际 REF-376N Worktree 与 Red MAP 已收到：ROM0 29 B，Bank $30 7209 B；保留手机端七处 JR→JP，实际导出重建基线。补强地点牌两个楼层保存分支、静默初始化、取消旧牌和后缀渲染审计，地点牌 ASM 不变。将 `GetMonHeader` 已选 Bank 的原主体迁入 BaseStats 同 Bank $30，HOME 入口及寄存器/Bank 恢复保持，预计释放 ROM0 78–81 B（P 已收到实际 O MAP：释放81 B，余110 B）。N Red MAP 已取得；O 新 Red MAP 已在 P 收到（ROM0 110 B）；编译日志、Red ROM、Blue/TEST 构建证据、两子洞明确原版楼层与统一手机验收仍缺。Connecting Cave=B1F、Lugia Chamber=B2F 是拓扑推定。事件类、WRAM/SRAM、SURF-SPEED-01 待办不变。详见 `docs/REF376O_AUDIT_AND_ROM0_RELIEF.md`。

# REF-376N@ — 漩涡列岛八图楼层牌完整化（开发候选）

四个 Route41 岛口显示 Whirl Islands 1F，连接洞穴与 B1F 显示 B1F，B2F 与 Lugia chamber 显示 B2F。后两张未明确命名楼层的子图依据 Gold 洞口/地毯互通推定同层（非原版明文）。复用既有名称指针+楼层身份比较及单行居中格式，跨层重显、同层不重复；Town Map/Save/Continue 地标仍为 Whirl Islands。82 活动图明确地名策略，69 named 全部显式 floor_tag，13 neutral 保留；原有多层洞穴防回归。ROM0/ROMX 指令长度、WRAM/SRAM、地图、事件不变。N 当时缺少手机当前完整 Worktree/新 MAP（O 已收到实际 N 导出）；两张子洞明确楼层依据和实机验收仍缺；不自行编译、清理、提交。详见 `docs/REF376N_WHIRL_ALL_FLOOR_SIGNS.md`。

# REF-376M@ — 漩涡列岛洞穴共用功能补齐（开发候选）

用户已实测 376L 清单除战斗返回外各项；当前无城都战斗系统，战斗返回待接入后验证，整轮统一验收而非正式收口。八图 Dig／Escape Rope 记录四个 Route41 实际外口并跨楼层/存档保留，旧档无有效来源须出洞再进入；回程分别为 (12,18)/(36,20)/(12,38)/(36,46) FLOOR。复用既有 D845 5 个未引用位，不增加存档布局或剧情事件。补入 Gold B1F (23,26) 唯一 Strength 石头，推石碰撞共用擂钵山实际目标格与 sprite gate，Bank $03 分派搬至 floating ROMX；B1F/B2F 地点牌采用标准 basement 后缀。原图、34方向 Warp、376L 瀑布/洞口修复保留；无 NPC、道具、剧情、遇敌；SURF-SPEED-01 保留。源码测试通过不等于 ROM/MAP/实机。详见 `docs/REF376M_WHIRL_CAVE_FIELD_COMPLETION.md`。

# REF-376L@ — 漩涡列岛洞口自动步出与 B2F 瀑布动画修复候选

本轮重新审计八张 Whirl Islands Gold 地图的 17 对双向 Warp（34 个方向）。按目的地碰撞角色分类：CAVE 洞口到达模拟一次 DOWN；LADDER 和 WARP_CARPET_DOWN 保持原地，地毯仍由玩家主动按 DOWN 触发。补齐 B1F (17,21) 与 B2F (7,25) 两个 CAVE 到达步出；Route41 四个洞口原有步出保留。B2F `$40` 瀑布缓冲动画仍使用 Gold 原版 tileframe，VBlank 调用提前到移动图块写入之前，安全窗口放宽至 LY<`$98`，保留 LCD mode 1、VBK0 与地图加载保护。未改原始 `.blk`、梯子、浮标、事件、WRAM/SRAM 布局。源码门禁和静态测试不等于 ROM/手机验收；需要新编译 MAP 与 B2F 连续录像确认。按用户要求不改事件；SURF-SPEED-01 按 B 加速冲浪仍留在 TODO。详见 `docs/REF376L_WHIRL_CAVE_MOUTH_AND_WATERFALL_VBLANK.md`。

洛奇亚洞穴（ID59、slot81）接入 Gold 1.01 物理地图、112 WATER、$0F 边框；B2F #3 踩入洞口至洞穴 #1，原地站立到达，洞穴 (9,13) 向下地毯回 B2F #3。八张漩涡列岛地图全部登记，82 活动图／248 方向 Warp，原版含 Route41 的 34 条方向 Warp（17 对）全部接通。跨层 Flash、Surf、地点牌、音乐、存读档地名保留，洛奇亚、银色羽毛、NPC、道具、遇敌及剧情不移植。静态有向模型有 Surf（有或无 Waterfall）1082 可达格、无 Surf 650 可达格，均可返回外口。ROM0 指令长度不增加，自行车范围判断在 ROMX $2A 由 35 B 缩为 9 B；WRAM/SRAM 布局不变。Dig/Rope 多入口回程与 SURF-SPEED-01 仍是独立 TODO。尚未获得最新手机 MAP、未自行编译或实机验收，等待用户签收后再正式清理。详见 `docs/REF376K_WHIRL_COMPLETE_PHYSICAL.md`。

# REF-376J@ — 漩涡列岛 B2F 与瀑布阶段候选

B2F（ID58、slot80）接入原版地形、156 WATER、24 WATERFALL、$2E 边框及三对内部梯子，81活动登记图／246方向 Warp。复用擂钵山 Waterfall 上升、自然下冲与 VBlank 安全瀑布动画；Gold 原版编号不变，洛奇亚洞穴仍封。东北岛余两处右跳在 Surf 可用（徽章许可且队伍有 Surf）时恢复，避免无 Surf 的单向卡死。静态有向模型有 Surf 时可达1017格、无 Surf 时650格，均能返回外口；无需 Waterfall 即存在回程。保留 Flash 跨层、地图名称和原始资源，事件类不改。ROM0 指令字节不增加，WRAM/SRAM 布局不变；最新手机 MAP 未提供，未编译或实机验收。Dig/Rope 与 SURF-SPEED-01 保留待办。详见 `docs/REF376J_WHIRL_B2F_STAGE.md`。

# REF-376I@ — 漩涡列岛 B1F／连接洞穴阶段候选

登记 B1F（ID57）及连接洞穴（ID55），80 活动登记图／240 方向 Warp；内部梯子及 B1F 跳崖接入，NE 恢复六处右跳。因下层回程依赖未开放 B2F，保留 NE (12,8)、(12,9) 两处右跳及通向 B2F 的三条梯子封闭；连接洞穴虽已登记，普通路线仍不可达，B1F 也仅部分可探索。模型验证可达区域均可返回四外口之一；未实机验收。内部换图保留 Flash 状态，不增加 ROM0 指令字节或 WRAM/SRAM 布局；事件类不改，Dig/Rope 与 SURF-SPEED-01 仍待办。详见 `docs/REF376I_WHIRL_B1F_RETURN_STAGE.md`。

# REF-376H@ — 漩涡列岛四外口与潮旋文字统一（开发候选）

潮旋有资格时直接询问 `Want to use / Whirlpool?`，成功使用 `Whirlpool!`，无资格提示使用项目 `#mon` 风格，菜单失败提示分两行。已接入 NE/SW/SE 三张 Gold 原版地图（ID53/54/56；slot75–77）及三个 Route41 双向入口，共78活动地图、222方向 Warp。所有内部梯子暂闭；NE 的8处 HOP_RIGHT 暂封（B1F 未接入，防止单向跳跃困住玩家）。SW/SE 各40格原版水域接入 Surf；SE 边框 $0F 保持原版。地点牌、Flash、音乐、自行车及存读档地点名称沿用同家族机制。无剧情/道具/NPC/遭遇等事件；Dig/Rope 和 SURF-SPEED-01 仍待开发。ROM0 新增4字节、WRAM/SRAM 布局不变；最新手机 MAP 未提供，未编译、未实机验收。详见 `docs/REF376H_WHIRL_SURFACE_AND_TEXT_DEV.md`。

# REF-376G@ — 漩涡列岛西北岛 R2 候选

已接入 Gold NW（ID52、slot74、5×9 block）与 Route41 双向 Warp；75 活动图、216 方向 Warp。其他七岛及 NW 三个梯子继续封闭。自动/手动 Flash、暗洞配色、地点牌、存读档名称及有限边界接入；Dig/逃脱绳待多入口回程设计，SURF-SPEED-01 仍为待办。无事件、无新增 SRAM/WRAM；EnterMap 站立出口重装增加 ROM0 4 字节，最新 MAP 未提供，未编译或设备验收。详见 `docs/REF376G_WHIRL_NW_RUNTIME.md`。

# REF-376F — 漩涡列岛 Gold 物理资源预备

冻结八张原图和逐格碰撞、34 条方向 Warp 合同；游戏运行版本仍 REF-376E@、74 活动图、214 已登记方向 Warp。不开放岛屿入口，不引入任何事件。新增 `SURF-SPEED-01`（按住 B 加速冲浪）独立 TODO，未实施。详见 `docs/REF376F_WHIRL_ISLANDS_PHYSICAL_STAGE.md`。

# REF-376E@ — Gold 潮旋踩入强制旋转

Route41 四处 $07 漩涡允许冲浪进入，真实步结束后执行 Gold 16 帧原地旋转／8 帧反向旋转退回／16 帧原地旋转及最终朝向；复用正常坐标、滚屏和 VRAM 条带更新。$36 已消除地块正常通行，浮标不变。保留376D消障与海水、接缝、存档，不新增事件或岛屿 Warp。无新 WRAM/BANK0 指令，未编译或实机验收。详见 `docs/REF376E_WHIRLPOOL_FORCED_MOVEMENT.md`。

# REF-376D@ — Gold 潮旋统一演出与海水动画

根据用户 376C 与 Gold 1.01 两段独立操作录像修复队伍菜单消障后残影；地图界面统一文字、音效等待、画面提交。40/41 号水路与湛蓝市采用 Gold 水纹及水色调度；保留九条接缝和原碰撞。未编译或实机验收。详见 `docs/REF376D_WHIRLPOOL_SHARED_PERFORMANCE.md`。

# REF-376C@ — ROMX 链接容量修复

Move Names 整段由 $2C 迁入 $2A，保留 REF-376B 的潮旋与九条接缝；21 组源码门禁与 417 项测试通过，实际链接、MAP 和手机待用户确认。 详见 `docs/REF376C_MOVE_NAMES_BANK_RELOCATION.md`。

# REF-376B@ — 潮旋动画与地图接缝开发候选

Gold 四帧潮旋动画及九条连接预览修复；52 方向、74 图源码审计。未编译/未设备验收，不新增事件。详见 `docs/REF376B_WHIRLPOOL_VISUAL_SEAMS.md`。

# REF-376A@ — Route41 潮旋测试候选

基线：正式 REF-375@ / `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`。只移植 Route41 潮旋地形通行；暂采用城都已使用的招式资格，不新增徽章获取或 HM 事件。未编译／未实机验收。详见 `docs/REF376A_WHIRLPOOL.md`。

# CLEAN REF-375｜暗洞 Flash 自动询问正式收口

正式基线为用户导出 `常规功能备份` HEAD `011370c65f458ffd6481bc0caa3702926f29388d`（REF-374@）；当前输入 `REF-375S.patch` 与已提供 375S Worktree 对应。目标 `REF-375@`，保留 375S 运行实现；未纳入 REF-375T Pokey Flash 测试夹具，原有战斗测试保留。关东须 Boulder Badge 与队伍 Flash，城都只检查队伍 Flash；Yes 采用 Gold 音效及全白峰值地点牌接力，No 保持黑暗并直接交接。用户认可 375S 过渡观感并明确要求静态审查后收口，不代表全场景设备验收。详见 `docs/CLEAN_REF375_AUTO_FLASH_FINAL_REVIEW.md`。累计功能与工具差异按模式 A 双提交交付，用户自行编译与 Commit/Push。

---

# CLEAN REF-374｜擂钵山 R2 与场地技能正式收口准备

当前正式目标游戏标记为 `REF-374@`，源自用户已应用的 `REF-375M@` 工作副本；最近正式提交据项目导出记录为 `REF-373@ / c05a4fc9...`。本轮只整理版本和开发交接，**不更改 Waterfall、Flash、Warp 或图块运行算法**。当前用户明确暂缓的自动 Flash 以及 Gold 完整事件层不计入本次清理范围。全仓历史审计仍有失败，详细结果与最小设备复测边界见 `docs/CLEAN_REF374_MT_MORTAR_FINAL_ACCEPTANCE.md`。累计差异包含工具脚本，按模式 A 双提交交付；ROM 构建与 Git Commit/Push 由用户自行完成。

---

## 历史交付与开发记录（以下条目为旧版说明）

# CLEAN REF-372｜招式与机器学习资格（正式提交准备）

本次唯一正式游戏版号为 **`REF-372@`**，由已记录的正式 `REF-371@` 基线进入本轮完整改动。中间开发标签不代表 Git 正式提交，后续排查应从本版本和 `docs/CLEAN_REF372_TMHM_FINAL_ACCEPTANCE.md` 查询，而不是查找开发期字母版提交。

本版恢复 TM01 百万吨重拳、TM11 泡沫光线、TM12 水枪、TM50 替身及 HM05 闪光；保留项目明确决定不改回的机器技能；完成升级学习、正向进化继承、42份地区形态机器位和已知错行修复；保留仅限 TEST ROM 的通关辅助 NPC。TM50 在玉虹游戏城以 7700 代币兑换。游戏正式运行效果、四目标 ROM/MAP 和手机验收仍由真实设备复核。

本次累计改动同时包括游戏功能和 `tools/` 审计，按项目模式A拆成两笔 Git 提交；压缩包内三份补丁与两份日志。实际 Commit/Push 由用户自行进行。

---

## 以下是以前正式版本的历史交付记录

# CLEAN REF-367｜冰之通路 1F 与 B1F 分层收口（正式提交材料）

- 上次已确认正式 HEAD：`a95ac8d1ddaf47575bc4f08935033d014bfa58cf`（分支 `常规功能备份`，显示 `REF-366@`）。当前开发候选 `REF-367M@`，正式清理目标 `REF-367@`。游戏运行 ASM 与地图数据均不重新设计，只去掉开发版字母。
- 67 张活动地图、180 条注册 Warp；冰之通路 1F / B1F（ID70 / ID95）、两组双向楼梯、两处室外出入口、Gold 专用图像与地点牌、合法地面自行车、四块静止可见石头与安全对话纳入本次收口。
- **明确未完成**：B2F 两区／B3F 尚未活动；冰面按普通步行；四块石头不可推动；四个 PIT 和 B2F 两处楼梯封闭；Rock Smash、NPC、野怪、剧情不做。用户反馈通过金手指穿过石头检查其他区域未见异常，不等于正常怪力流程已经验收。
- 游戏运行变化仅正式版本标签；工具方面更新冻结在 65/172 的黑暗洞穴全局数量合同至当前 67/180，保留逐格/方向/跃崖/Field Move 审计，并增加故障注入。更早迁移工具仍含多个旧里程碑断言，真实失败与缺少的 ROM/MAP 必须记录，不能宣称全绿。
- 累计未提交改动涉及游戏与 `tools/`，因此按模式 A 两次提交：清理增量 `01`（REF-367M→CLEAN）或 HEAD 累计 `03`（REF-366→CLEAN）二选一；再用 `02` 从 CLEAN 临时撤下工具与文档提交游戏，反向恢复 `02` 提交工具。AI 不编译 ROM，不 Commit/Push。
- 验收边界、工具命令及操作顺序见 `docs/CLEAN_REF367_ICE_PATH_1F_B1F_FINAL_ACCEPTANCE.md`。

## CLEAN REF-365｜正式双提交准备（最新）
- 交付模式 A：先功能提交，再工具／审计提交。游戏显示 `REF-365@`，目标是保持已实测 REF-365C 功能不变。用户自行检查工作区、选择清理增量或全量路线，执行 Git Commit/Push；AI 未替用户编译或提交。
- 清理 `01` 从已应用 REF-365C **但未应用新的 Warp/Field Moves 审计门禁**的状态出发；`03` 从已声明 Git HEAD `9b3609c5345248d09a6849a393019edbf7869a5e` 出发。两者互斥；`02` 只在清理后的完整状态上做工具隔离，详细应用顺序见 `docs/CLEAN_REF365_DARK_CAVE_FINAL_ACCEPTANCE.md`。
- 旧 REF-365A/B/C 开发说明仅留作历史。主迁移审计和全仓库 pytest 存在过期合同失败，Dig/离洞绳存读档及四版 ROM/MAP 仍待用户完成，Rock Smash 延期。
> **REF-365B@ 开发候选（2026-11-10）**：依据用户真实 REF-365A 工作区编译日志，修复黑暗洞穴 ID99 地图索引的非法 `sbc hl,de` 指令，改用合法 16 位加法和位移；静态审计增加 30×36 全坐标与非法指令错误注入防回归。Rock Smash 仍延期；未经用户 RGBDS 重新构建、MAP 和手机验收，不视为 CLEAN。详情：`docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md`。

## REF-365A@ 实际工作区补丁说明（2026-11-10）
- `01` 适用于 **已应用用户上传 `REF-364.patch`** 的工作区（仅文档需求改动），不是已安装 REF-365 的状态；`02` 适用于干净 `9b3609c5345248d09a6849a393019edbf7869a5e`。不可叠加。实际应用前先 `git apply --check`。
- 本期 Rock Smash 技能及四块可碎岩石全部延期；开发期未 ROM/手机验收，不自行 Commit/Push。

## REF-365A 研发候选提醒（2026-11-09）
Johto 黑暗洞穴现在有桔梗侧 ID190 与烟墨侧 ID99 **同一层两片区域**，内部 Gold 双向洞口与 Route45 外部双向洞口，65 图／168 Warp；Surf／Flash／Bike／跳崖／Dig／离洞绳代码已经接入。**Rock Smash 尚未实现，本轮按用户要求不放石头也不做碎岩逻辑**，野外遭遇／NPC／剧情不做。此版本仍需真实 RGBDS/ROM/MAP/手机验收，项目交付规则及安装见 `PROJECT_DELIVERY_RULES.md` 和 `docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md`。

# CLEAN REF-364 TOOL-CLEANUP｜两轮离线工具清理正式收口

- 按用户最新 Termux 导出补丁 `REF-364.patch`（基线 `d4e06edc1cd8d7c76b030c87fd34bc47a5237d24`）一次 Git 提交，不再叠加先前的 REV 补丁；01 工作区文档增量与 02 HEAD 累计补丁二选一。
- 这批只处理 Python 工具、测试、审计 JSON 和维护文档；游戏 ASM / `REF-364@` 均未改动，工具清理不需要新 ROM/MAP/游戏内测试。实际测试结果及 3 项缺失野外数据输入见 `docs/CLEAN_REF364_TOOL_CLEANUP_2.md`。
# CLEAN REF-364 TOOL-CLEANUP-1｜Python 工具入口去重（2026-11-09）

- 本批以本轮上传的 `REF-364.zip` 为源码快照，只整理离线工具、测试和索引；不改 ASM、地图资源、ROM 构建配置或游戏版本，继续保持 `REF-364@`。
- 根目录 `johto_table_assert_preflight.py` 与 `tools/` 版本逐字节相同，现只保留 `tools/johto_table_assert_preflight.py`；统一命令为 `python tools/johto_table_assert_preflight.py --root .`。
- 删除仅转发到 REF-305 的 6 行 `johto_gatehouse_npc_pilot_304.py` shim；将永久 `skip` 的 DEV-312 测试原样归档为 `.py.disabled`，但保留仍接入主迁移审计的 onboarding 工具。
- B1F-339 和 Collision-340 审计工具继续保留，待覆盖对照后再决定归档。验证和未完成边界见 [`docs/CLEAN_REF364_TOOL_CLEANUP_1.md`](docs/CLEAN_REF364_TOOL_CLEANUP_1.md)。

# CLEAN REF-364｜图鉴地点去重正式清理
- 累计基线为导出干净 HEAD `bf682c5ca1e7b67c2d0d21a949b86a72b6a08378`（`常规功能备份`），候选 `REF-363A@` 正式收口到 `REF-364@`，#054 只减少同遭遇组的重复 MapID 写入。
- 按最新版项目要求模式 A 两次提交：ZIP 内 01 候选→CLEAN 与 03 HEAD→CLEAN 互斥；到最终态后应用 02 反向隔离工具文档，提交功能；反向恢复 02，再提交工具审计。不能叠加 01／03。
- 已研究确认普通/地区形态 AREA 仍混用地点，尚未在本版修复。见 `docs/CLEAN_REF364_POKEDEX_HABITAT_ACCEPTANCE.md`。

# CLEAN REF-354｜Spark 与扩展招式动画（2026-11-07）

- REF-354 的正式战斗修复和 TEST-only 场景在候选阶段已完成；本轮清理**仅更新文档，不改游戏运行代码**。修复说明：[`docs/REF354_SPARK_EXT_ANIMATION_DEV.md`](docs/REF354_SPARK_EXT_ANIMATION_DEV.md)；六项测试操作：[`docs/REF354_TEST_SCENE_ACCEPTANCE_GUIDE.md`](docs/REF354_TEST_SCENE_ACCEPTANCE_GUIDE.md)。
- **以后继续修战斗遗留问题**：先看 [`TODO.md`](TODO.md) 顶部以及 [`docs/REF354_BATTLE_FOLLOWUP_BACKLOG.md`](docs/REF354_BATTLE_FOLLOWUP_BACKLOG.md)。其中扩展 Dynamic / Sucker Punch 是未来扩展前置，Counter 是规则待定，Wing Attack 兼容动画为本版有意采用的基础动画方案。
- REF-354 清理的提交范围、录屏覆盖和待补构建证据见 [`docs/CLEAN_REF354_BATTLE_FINAL_ACCEPTANCE.md`](docs/CLEAN_REF354_BATTLE_FINAL_ACCEPTANCE.md)。所有功能、测试、工具与文档只做**一次**提交，无第二批隔离流程。

# CLEAN REF-353｜山洞进出统一普通房门黑色转场（正式清理提交准备）

- **已确认基线**：`REF-352.zip` 的 `常规功能备份` 干净 HEAD `d5c2bba00ad769b8fbab0cc749578f1826601446`。用户最新 `REF-353.patch` 是基于此 HEAD 的未提交工作区，已包含暗洞渐暗游标 `+11` 热修；不能再叠加历史 REF-353 开发补丁。
- **本次范围**：Kanto Rock Tunnel、Johto Dark Cave 的正常洞口 Warp 统一黑色渐暗与 LCD-on 安全载图，Flash 只控制洞内明暗；未开闪光旧画面不反向变亮，目的地图与主角图形装载结束前保持黑屏。保留 REF-352 普通房门速度、既有地图 HDMA 和特殊 Warp/战斗原路径。游戏内显示由 `REF-352@` 变成 `REF-353@`，正式清理不再改运行 ASM。
- **录像验收范围**：用户 `353修复.mp4` 约25.5秒中 4 次进洞均连续纯黑17帧、4 次出洞均20帧；前2次未开 Flash 出洞、后2次开 Flash 出洞，新地图首帧人物与背景未见残留或转场白闪。Flash 技能本身的白色动画不计为转场白闪。**仅涵盖 Route10 ↔ Rock Tunnel 1F 录像；城都暗洞、四种目标 ROM、声音与旧档非全覆盖。**
- **正式一次提交**：游戏、`tools/` 审计/测试与文档全部同笔（沿用你在 REF-352 明确要求的特批），没有隔离补丁。ZIP 内 `01` 为“已应用用户 REF-353.patch → 清理文档状态”，`02` 为“干净 REF-352 HEAD → 同一最终状态”，**二选一**，然后一次 Commit。详细依据见 [`docs/CLEAN_REF353_CAVE_SHARED_DOORWAY_ACCEPTANCE.md`](docs/CLEAN_REF353_CAVE_SHARED_DOORWAY_ACCEPTANCE.md)。本助手不代为 Commit/Push 或编译 ROM。

---

# 历史阶段：REF-352（普通房门快速图形上传）

- 基线是用户 `REF-351B.zip` 所记录的干净 Git HEAD `2d3942cfddfb22e7568e842bc29d800b5c4ac8b3`，分支 `常规功能备份`。本导出不含 `.git`，不可声称已在用户仓库执行 Commit／Push。
- 用户已对 `351C.mp4` 的普通进出房门画面表示满意并要求提交收口；按正式版号规则，将开发候选 `REF-351C@` 调整为 `REF-352@`。功能保持 351C 已观察到的行为，不再扩张优化范围。
- 保留 REF-350 LCD-on / CGB HBlank DMA 地图上传、REF-351A STAT 安全两字节复制、REF-351B RGB555 BG/OBJ 渐暗；只在普通 LCD-on 房门改用既有的安全复制装载文字框和玩家图形，并延迟到主角图形完成后再释放旧图更新保护。菜单／战斗／特殊 Warp 等仍沿旧队列。
- 视频可见的连续纯黑帧：REF-351C 进门 16 帧（5 次）、出门 19–20 帧（5 次）；汉化版 23/27 帧；RPP 参考录像夹有 5–6 帧白闪。仅是这两段上传视频的场景观测，不能代替新 REF-352 ROM 构建、MAP 与设备全路径验证。
- 正式清理按用户本轮进一步明确的要求**一次提交全部改动**：游戏功能、版号、3 份 `tools/tests` 专项脚本以及维护文档全部同笔，不进行工具或文档隔离。三件套及正确应用顺序见 [`docs/CLEAN_REF352_DOORWAY_FAST_COPY_ACCEPTANCE.md`](docs/CLEAN_REF352_DOORWAY_FAST_COPY_ACCEPTANCE.md)。旧 REF-351B 段落为历史记录，后续以本段为准。

---

# 当前稳定源码基底：REF-351B（正式清理定稿，待用户构建与设备验收）

本轮以用户最新 `REF-351B.zip` 的实际 Worktree 为准。分支 `常规功能备份`，正式 Git HEAD 为 `30bbe52a96ffe8d8238159a855fa1b1002d7fee3`；HEAD 内游戏版本为 `REF-350`，当前未提交 Worktree 已升级为 `REF-351B`。本次清理不再开发 REF-351C，不修改游戏运行 ASM、地图资源或游戏版本号，只整理 REF-351B 的测试、审计与交接资料。

**当前基底保留：** REF-350 普通房门 LCD-on / HBlank DMA 地图加载；REF-351A 双字节 LCD 安全 VRAM 复制；REF-351B 普通房门 CGB RGB555 BG/OBJ 统一渐暗。特殊洞穴、Flash、Warp Pad、战斗回图及其它非普通门 Fade 路径保持原样。

**RGBDS 0.5.2 注意：** 最终源码已移除 `bank2C` 单体 Section 内两张查表的内联页对齐依赖，改为 WRAM2 保存完整16位表基址并以 `add hl,de` 索引。该源码修正尚未由本轮实际 RGBDS 汇编/链接验证；用户之前的 `ALIGN $100` 与 `ALIGN 8` 两次错误均记录在 `docs/REF351B_CGB_DOORWAY_RGB555_FADE.md`。

**空间证据：** ZIP 附带一份与 `REF-351B` 对应的 Red MAP，ROM0 剩余252B（项目最低要求64B）；ROMX `$2A` 剩余15001B、`$2C` 剩余771B。当前没有同版 Blue/TEST MAP，不能据此宣称三种构建均通过。

正式清理记录、已执行审计、未验收边界及三件套应用顺序见 [`docs/CLEAN_REF351B_ACCEPTANCE_AND_HANDOFF.md`](docs/CLEAN_REF351B_ACCEPTANCE_AND_HANDOFF.md)。清理采用模式A双提交；Git Commit/Push 和 ROM 构建由用户自行执行。

---

> **CLEAN REF-349｜版本修订后的双提交交付（2026-11-06）**：用户补充要求正式游戏显示升级为 `REF-349`；`data/game_version.asm` 的 `REF-348@` 已等长改为 `REF-349@`，仍是64图/164 Warp，既有 Dark Cave 功能不改。新版三件套从用户原始 `REF-348.patch` Worktree 或正式HEAD `3a53f2d3` 二选一应用，先功能（含版号）、后工具/文档两笔提交。测试/缺失的TEST MAP和设备待验详情统一写在 [`CLEAN REF-349 验收记录`](docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md)，不写进提交日志。**用户上传的Red/Blue MAP是更改版号前的REF-348构建，不代表新版REF-349已编译。**

> **CLEAN REF-349｜黑暗洞穴清理提交准备（2026-11-06）**：当前用户 `REF-348.patch` 的未提交工作区建立在分支 `常规功能备份` / Git HEAD `3a53f2d3` 上；游戏显示仍 `REF-348`。Gold桔梗侧黑暗洞穴 ID190 在当前代码中接通31号和46号道路双向出口、暗态Flash、Surf、26处跳崖和地图限定骑车（64活动图/164 Warp）。用户明确报告 Surf/跳崖正常；并未据此确认Route46、骑车及所有旧档已完整实测。用户Red/Blue新MAP ROM0均剩386B、Bank`$01`剩4B、Bank`$04`剩23B，缺TEST MAP。本轮不动游戏ASM，仅做工具数量合同与文档清理；Gold静态1715/1715，但全仓库pytest仍54失败（旧断言/夹具待另批审查）；模式A双提交、三份补丁及两份中文日志，见 [`CLEAN REF-349 验收/交接`](docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md)。

> **REF-348 主迁移审计维护（2026-11-06）**：用户已确认上一轮 REF-348 提交。此轮**仅更新静态审计、回归测试和文档**，不修改 ASM／地图／音乐／游戏版本。63张活动地图、160条登记 Warp 与 Gold 源码对照主审计 **1709/1709 通过、0失败**；全量 Python 回归相较清理前 **50失败→27失败，未新增失败**（其余仍是旧专项测试，不代表全量全绿）。此次无 ROM 构建、MAP 变更或 Git 提交。详情见 [`docs/REF348_MAIN_AUDIT_REFRESH.md`](docs/REF348_MAIN_AUDIT_REFRESH.md)。

> **当前正式清理状态（2026-11-06｜CLEAN REF-348 ROM0）**：分支 `常规功能备份`，未提交基线 HEAD `239ff32653c9087da8786532e36c189366ff209e`；本次用户最新 `REF-348(1).zip` 是 Worktree，包含跳崖修复及 REF-349/350 ROM0 迁移。用户提供的最新 Red/Blue MAP 均显示 ROM0 **421B**，本次 ZIP 自带 Red MAP 再确认 421B；ROMX `$2A` 余 15,020B、Bank `$01` 仅余 4B。用户反馈六项 ROM0 功能和三项玩家精灵路径实机通过，跳崖两个原故障此前未再复现；**TEST 构建及烧焦塔所有路线的完整设备覆盖尚缺证据**。本轮仅同步工具文档，游戏版本继续 `REF-348`，不编 ROM、不 Commit/Push。详见 [最新清理与验收记录](docs/CLEAN_REF348_ROM0_FINAL_ACCEPTANCE.md)；以下早期“当前/待验收”段落仅保留历史来源。

> **当前工作状态（2026-11-05｜ROM0-RELIEF-349 开发候选）**：当前工作源码基线为 `REF-348`，以用户提供的 `MAP_20261105_202506.zip` 为 ROM 容量基准：Red/Blue ROM0 各余 67B。此次将 5 个非热路径 HOME helper 及其查找表迁往 ROMX Bank `$2A`，源码预算预计净释放 314B，ROM0 余量目标约 381B；**这是基于 MAP 的静态估算，不是新链接结果**。保留 `REF-348` 游戏版本号，不编译/链接 ROM、不 Commit/Push。旧 REF-332 状态行仅作历史记录，不代表当前状态。

> **最新 CLEAN-5.62.337｜正式提交准备**：以用户上传 `REF-337.patch` 为真实未提交工作区，分支 `常规功能备份`、正式 HEAD `19c349b2`。56张活动地图、131条 Warp、九家城都宝可梦中心。用户已确认圆朱黑屏及卡吉右毯两项 REF-337 修正正常；本轮只同步离线工具／测试／文档，不改运行 ASM 与游戏版号 `REF-337`。累计差异含功能和工具，按模式 A 双提交准备清理三件套。完整边界、测试和应用方式见 [CLEAN-REF337 交接](docs/CLEAN_REF337_ACCEPTANCE_AND_HANDOFF.md)。以下 REF-332 与更早段落为历史记录。

> **REF-332 递交前复核补充**：已确认用户 `REF-332(1).patch` 和 DEV-339 游戏/工具树完全一致；正式清理附加移除一个不可达的旧 Kanto→Johto 治疗写入回调及其冗余 helper，并同步修复对应审计与负向测试。游戏内版本仍 `REF-332`，但 ASM 字节变化需要重新链接检查 ROM/MAP。详见 `docs/CLEAN_REF332_ACCEPTANCE_AND_HANDOFF.md`。

> **最新 CLEAN-5.62.332（2026-11-03，准备双提交）**：当前游戏内版本 `REF-332`，48张活动地图、107条Warp；`Cherrygrove City` Gold 5×4 Pokémon Center 与 Town Map/Fly 近期功能已纳入累计工作树，用户确认 Pokémon → Fly 的 START 最近治疗地点功能实机正常。DEV-339 统一了离线地图/Warp合同；完整 Gold 静态审计1518/1518通过，Python分组727通过49跳过0失败。此次清理仅更新维护文档，不更改ASM或游戏版本。**尚未在用户仓库 Commit／Push**，最新 Red MAP 的 ROM0余97B，Blue/TEST尚缺新报告；详情见 [REF-332 正式清理交接](docs/CLEAN_REF332_ACCEPTANCE_AND_HANDOFF.md)。以下为历史阶段记录。

> **CLEAN-5.62.325｜DEV-329 实机验收后的清理阶段**：用户已确认 Route46/Route29 门房空气墙问题修复正常，现有47张地图与游戏内 `REF-325` 均保持不变；本轮不改游戏运行代码。最新独立复验记录见 [`docs/CLEAN_REF325_VALIDATION.md`](docs/CLEAN_REF325_VALIDATION.md)。下阶段重点是[城都与关都地图功能等价性专项 TODO](docs/TODO_JOHTO_KANTO_MAP_FUNCTION_PARITY.md)，不是剧情开发。以下为历史开发记录。

> **当前 DEV-329 / REF-5.62.325：修复29/46号道路门房双入口与门毯横向换道，47 张活动地图不变。** Route46 两格外部门毯可左右换位但不误触发 Warp；Route29 `(27,2)` 朝上可进入 ID74 门房。完整核对 Route45/46 全部 Gold 跳崖方向。仍是测试阶段，不接冰洞内部或剧情。见 [DEV-329 门房阈值修复说明](docs/DEV329_ROUTE29_46_GATE_THRESHOLD_FIX.md)。DEV-328 保留为上一轮测试候选记录。

> **DEV-328 / REF-5.62.324：烟墨市南下完整通路测试候选，47 张活动地图。** Route45 → Route46 → ID74 29/46号道路门房 → Route29，连同29号道路北侧 Gold 画面预览；不接冰洞内部或剧情。见 [DEV-328 接入与实机测试说明](docs/DEV328_ROUTE45_ROUTE46_GATE_HANDOFF.md)。此下是 DEV-327 及更早阶段历史记录。

> **DEV-327 设备画面问题修复**：Route44/Blackthorn Gold `$71` 岩壁边框及 Route44 继承 Mahogany 屋顶调色板；统一主审计加入负向测试。详见 [`docs/DEV327_ROUTE44_VISUAL_FIX.md`](docs/DEV327_ROUTE44_VISUAL_FIX.md)。

> **当前 DEV-326 / REF-5.62.322：仅接入烟墨市室外（ID71 / slot43）**，共44张地图；Route44↔烟墨市真正双向通行，烟墨市南侧 Route45 只做原版预览，冰洞内部/建筑/剧情全不接。见 [DEV-326 单图说明](docs/DEV326_BLACKTHORN_OUTDOOR_ONBOARDING.md)。此下是历史阶段记录。

> **DEV-326 测试候选**：只开放烟墨市室外（ID71/slot43），Route44 东侧与烟墨市西侧双向；Route45 南侧仅预览，洞内/建筑/剧情不接。
> **DEV-325 / REF-5.62.321：Route44 东侧岩壁预览修复**。Gold 原版右侧应为烟墨市西侧山壁，这次仅补显示数据；烟墨市和冰之通路仍不开放。参见 [DEV-325 说明](docs/DEV325_ROUTE44_EAST_PREVIEW_FIX.md)。

> **当前工作区：DEV-324 地图扩展测试版（游戏 REF-5.62.320）**：活动地图 **43 张**，本轮新增 Route44（ID69、slot42），卡吉镇东 ↔ Route44 西双向通行；Gold 地形、Surf、跳崖已接入。**本阶段只扩地图，不实现野外剧情、NPC、训练师、道具。**冰之通路未开放。
> 本轮增量基线为**已应用 DEV-323** 的测试工作区；真实 Git HEAD `a167b2ad2bc8b12d3cb777c7120c008f7fdf8a5b` 未改变。只交两份互斥的正向补丁，不提交 Git，不由助手构建 ROM。
> [DEV-324 最新范围和走图验收](docs/DEV324_ROUTE44_MAP_EXPANSION.md)。旧阶段内容保留作历史记录，以下 REF-319/DEV-323 描述**不是当前版本**。

---

> **最新 DEV-323 工作区说明（开发测试中）**：基于用户上传的 `REF-319.patch`，工具/测试继续修正版本来源判定和湖区移动控制流防回归。**仍为 REF-319，不使用 REF-320 正式收口包，不需反向隔离补丁或 Git 日志。**本轮开发包的增量/累计全量两份正向补丁二选一，不能叠加。
>
> **DEV-324 测试阶段 / 扩地图**：卡吉镇 EAST ↔ Route44 WEST，新增第43张活动地图；只做地形、移动、Surf/跳崖，不接剧情。
> [DEV-324 地图扩展说明](docs/DEV324_ROUTE44_MAP_EXPANSION.md)。
> **2026-11-02 维护修复交接**：本次修正历史审计和测试基线、补齐负向故障注入；
> 最新统一验收入口：`python tools/validate_current_project.py`。
> 详见 [`docs/REF319_CURRENT_VALIDATION_HANDOFF.md`](docs/REF319_CURRENT_VALIDATION_HANDOFF.md)。
> 以下旧章节保留原开发过程记录，其中“未提交”等字样是历史状态，请以新交接和原始导出信息判读。

## 当前城都开发状态：REF-5.62.319（2026-11-02）

当前未提交主线已接通 Route43 南北门房与 Lake of Rage 室外区域，活动地图 42 张。REF-319 保留 Gold 原版 Lake 20×18 地形、300 WATER、5 Cut、6 个向下跳崖，并修正 ID68 进入精确 Gold role-grid 的陆地碰撞分派；用户已反馈实际查看未发现问题。Lake 两栋房屋、红色暴鲤龙、渡和剧情事件仍为下一阶段，不属于本次收口。正式提交仍以导出记录的 HEAD `c4890820e06b5bb361ab663f40680117c59c2e70` 为累计基线。

## REF-5.62.315 / DEV-317｜Route43 Gold 原版上下邻接画面修复（待设备验收）
- 修正 DEV-315/316 漏接的 Route43 地图头：恢复 Gold 原版 NORTH/SOUTH 邻接预览，北侧使用 Lake of Rage 原版 20×18 预览数据，南侧复用已活动的 Mahogany Town 原版地图数据。
- 这两条只用于地图画面拼接；`JohtoPilotIsClosedOutdoorEdge` 仍封锁 Route43 北/南物理越界，未注册 Lake of Rage 或 ID66 的地图通行。Route43 南端仍只通过 ID65 的两格门毯 Warp 进出。
- DEV-316 只证明 Route43 自身 270B block map 与 Gold 一致，没有检查地图头的邻接预览记录；因此其“地图显示正常”结论撤回。新增 DEV-317 审计覆盖北/南预览、源数据一致性、ROMX 同 Bank 和 fail-closed 边界。
- **未编译 ROM／未生成新 MAP／未实机验收**；用户需本机重建 Red/Blue/battle-test 后核对画面与 ROM0/ROMX 空间。

## REF-5.62.312 / DEV-314｜纵向门房共享运行逻辑与 REF-311 回归收口
- DEV-314 纵向门房共享机制说明：`docs/JOHTO_VERTICAL_GATE_RUNTIME_314.md`。

- 用户确认此前六座门房已完成；此前要求复测的门房也已测过且没有发现问题，不再重复要求旧门房复测。
- 对 Gold 预留稳定 ID65 `Route43MahoganyGate`、ID66 `Route43Gate` 建立未来接入 profile。两张图同用 `NorthSouthGate.blk`（5×4），可沿用 ID19 已验证的紧凑运行布局与 `JOHTO_GATE` / `Gate_Coll` 通用碰撞路径；本轮不激活地图或 Warp。
- 新增可复用的 legacy Gate_Coll ASM 步进执行器入口（不再硬编码只允许 ID6/19/102），并新增 Gold-backed future-gate onboarding audit。ID65、ID66 各 218 条源码级步进通过；ID65 Officer 与 ID66 Rocket 收费 scene/callback 保持独立。
- **版本**：本轮仅 tools/tests/docs，开发包编号 `DEV-312`；游戏运行代码不变，游戏内版本继续 `REF-310`。DEV-311 未提升 ROM 版本是因为它也是 tools-only，并非漏改游戏版本；下次真正激活新门房运行代码时再提升到 `REF-311`。详见 `docs/JOHTO_GATEHOUSE_FUTURE_ONBOARDING_312.md`。

## REF-5.62.310 / DEV-310｜Gold 门房配色修复与最新 MAP 复核

- 用户 REF-309 Red/Blue MAP 验证 ROM0 都余69B、Bank `$4E` 都余162B；DEV-309 的19B节省已由旧 Red MAP（143B）与新 Red MAP（162B）对照确认。用户实测圆朱东西及公园两座门房的通行与公园禁骑。
- 本轮对 Gold 门房96个子图及室内 RGB 核实，修复两座公园门房绿色／棕色错误映射；**不统一门房外观**，不改关都公共 RGB、地图、人物或运行碰撞。游戏内版本 `REF-310`；REF-310 ROM/MAP 与设备颜色变化尚待用户编译/验证。见 `docs/JOHTO_GATEHOUSE_PALETTE_310.md`。

## REF-5.62.309 / DEV-309｜门房 10×8 角色网格尺寸共用（开发候选）

- 本轮仅将 South 角色查询分派中的五个 10×8 门房尺寸初始化合并到一处，地图、墙壁、公园不同布局、Warp 和 NPC 不变。游戏内版本 `REF-309`；实测构建与 Bank `$4E` 新 MAP 仍待用户本地确认。详见 `TODO.md` 最上方。

## CLEAN-5.62.306 / REF-5.62.306｜圆朱东西门房共享引擎与独立警员正式收口（2026-11-01）

- **准确提交基线**：`常规功能备份`，用户干净 FIX-302 源码及导出记录均指向已提交 HEAD `27a2086219b56238e26844676f3a5328e5b567ee`；这笔 CLEAN 累计涵盖 REF-303～306，不重复提交已在 HEAD 内的 MAP-300、FIX-301／302。
- **用户实际验收**：REF-306 视频中可见圆朱西门房 ID23 和东门房 ID62 的红色警员，玩家在柜台南侧按 A 均能触发各自不同对话；西门房提及 NEW BARK TOWN／PROF.ELM，东门房提醒 MOUNT MORTAR。这证明两座地图在该次实机测试中已独立显示和交互，不等于 Red／Blue 两版、其它八座门房、旧存档／所有时间条件已经全部通过。
- **正式保留的游戏功能**：ID23／62 共用 `JohtoGateHorizontalCarpetInbound303` 横向登记地毯目标格判定，Warp 与碰撞后端仍独立；各自 `RuntimeObjects`／`TextPointers`／Officer 正式留在地图中。两位警员复用同一像素图像但使用新 `SPRITE_JOHTO_OFFICER`／`PAL_OW_RED`，关都原有 `SPRITE_GUARD` 的蓝色不动。站位为玩家 `(5,4)` 面朝 UP，经柜台 `(5,3)` 的**左下** 8×8 tile `$0E` 扩展原生对话距离到 32px；不开放柜台穿越。Gold 原版都无 scene／callback／flag 条件，仅独立普通对话。
- **版本与场景**：项目版本 `REF-5.62.306`，游戏内统一显示 `REF-306`；Red／Blue／`BATTLE_TEST_BUILD` 均使用同一个 `GameVersionText`，保留真正的战斗测试功能隔离，不再维护独立 TEST-NNN 显示号。本次文档清理**不改变任何游戏 ASM、地图、配色、版本字符串或存档**。
- **工具／审计**：保留十座活动门房／32 门毯的统一配置及专项审计；Gold NPC 对象、地图本地对话、精灵映射、专用红色与原本蓝色、柜台实际 `+14` 子图块、32px 距离和故障注入作为长期防回归。旧 REF-304 的北侧说话站位与 REF-305 的 `$00` 左上采样均为错误历史结论，最新合同以 `$0E` 为准。
- **本次仍待验收**：最新 REF-306 Red／Blue／battle-test MAP 容量证明未随补丁提供；ROM0 `>=64B`、Bank `$05`／`$1C`／`$43`／`$4E`／`$53` 剩余空间以及关都警员配色、其它门房隔柜台交互、存读档需用户本机复核。其余八座已开放门房的 Gold NPC（29 条原版对象事件）仍待按图独立恢复，公园捕虫比赛人物／条件事件不得偷开。
- **模式 A 双提交**：第一笔仅游戏 ASM／资源／统一版本；第二笔仅 `tools/`、测试、配置合同和维护文档。单 ZIP 固定三份补丁（REF-306 已应用工作区→本清理定稿的文档及工具权限增量；定稿→仅功能状态的工具反向隔离；确认 HEAD→定稿的累计全量）＋两份中文提交日志。增量与累计全量互斥；先用隔离补丁提交功能，再 `git apply -R` 恢复第二笔。另外将两个只供 Python 调用的新 NPC 审计模块统一为 `100644`，避免工作区链的意外 `100755` 导致工具隔离恢复时再次产生模式警告。Git Commit／Push 由用户自行执行。

## REF-5.62.306｜柜台对话取样子图块修正（修复 REF-305 实机无响应）

- **用户验收**：REF-305 警员红色正确，但从 `(5,4)` 面朝 UP 按 A 仍无法对话；因此 REF-305 的静态「可交互」结论已被设备反馈否定。
- **根因**：`GetTileAndCoordsInFrontOfPlayer` 面朝 UP 执行 `aCoord 8,7`，采样的是前方 `(5,3)` 这个 16×16 格的**左下** 8×8 像素 tile；REF-305 工具错取**左上** tile `$00`。门房 runtime block #3 的该格四象限从左上至右下分别为 `$00,$00,$0E,$0F`，真正送到 `wTileInFrontOfPlayer` 的是 `$0E`。
- **修复**：`data/tileset_headers.asm` 的 `JohtoGate` 三个柜台对话 tile 中仅将第一槽从 `$00` 改为 `$0E`；其余两槽 `$FF` 不变。`Gate_Coll`、墙壁通行、NPC 位置及精灵/红色调色板、Warp 与地图 TextPointers 完全不改。没有增加 ROM0 指令、MAP/存档结构改动。
- **强制门禁**：修正 `_counter_front_tile_id` 为目标四象限的左下 `+14`（旧错为左上 `+10`）；对 ID23/62 均检查 `$0E`，故障注入把 tileset 改回 `$00`、修改真正 `+14` 图块都必须失败；仅修改旧误采样的左上 `+10` 图块时审计仍应通过。
- **版本**：正式 Red／Blue 和 `BATTLE_TEST_BUILD` 游戏内统一为 `REF-306`，正式项目版本 `REF-5.62.306`。独立 TEST 版本号不恢复。
- **验收边界**：源码级逻辑和数据取样测试与实际 ROM 有区别；本轮没有 RGBDS 构建／链接、最新 MAP 或设备确认。用户本机需重建并在圆朱东西门房 `(5,4)` 面朝 UP 按 A，检查警员面向玩家并显示各自对话，以及走动、骑行、柜台阻挡、往返 Warp、Kanto 旧对话和 Red／Blue 空间。

## REF-5.62.305｜圆朱东西门房警员隔柜台交互与 Gold 红色调色板修复（开发候选）

- 基线：接在 REF-303 + TODO + REF-304 NPC 试点工作区之后；保留两座门房独立 Runtime Header、RuntimeObjects、TextPointers 和独立对话。
- **隔柜台对话修复**：JohtoGate tileset 的三个原生 `wTilesetTalkingOverTiles` 槽位中，第一个登记 `$00`，其余保持 `$FF`。从玩家南侧站位 `(5,4)` 面朝 UP 时，`GetTileAndCoordsInFrontOfPlayer` 读取柜台格 `(5,3)` 的实际 8×8 tile ID `$00`；原版 `IsSpriteOrSignInFrontOfPlayer` 因此使用 `$20`（32px）范围，找到 `(5,2)`、面朝 DOWN 的警员，并由原版逻辑自动转向玩家。柜台仍然阻挡移动，不开放穿越。
- **Gold 原版颜色修复**：Gold 两张原图对象均声明 `PAL_NPC_RED`。RPP `PAL_OW_RED` 的日间 RGB `(27,31,27)/(31,19,10)/(31,7,1)/(0,0,0)` 与 Gold `PAL_NPC_RED` 日间值一致。新增 `$64` `SPRITE_JOHTO_OFFICER`，复用像素一致的 `GuardSprite`，单独指定 `PAL_OW_RED`；全局 `SPRITE_GUARD` 仍保持 `PAL_OW_BLUE`，不改变关都警员。
- 因 `$64` 高于 `SPRITE_BALL` 的静态四图块 ID 范围，在 `LoadMapSpriteTilePatterns` 增加专门例外，使 Johto Officer 按普通 12-tile 双帧人物加载，避免误分配 4-tile 对象 VRAM。
- 更新 REF-305 NPC 专项审计：实际解析 5×4 runtime block map、19×16-byte blockset，计算柜台格 tile ID；检查南侧站位、32px 原生对话分支、Gold PAL_NPC_RED、专用 sprite alias 和全局 Guard 蓝色不变。新增错误柜台 ID、错误站位、蓝色调色板、错误 sprite sheet、四图块误分类等故障注入。
- 正式版本 `REF-5.62.305`；游戏内正式 Red／Blue 与 `BATTLE_TEST_BUILD` 统一显示 `REF-305`。不恢复独立 TEST 版本号，不删除 `BATTLE_TEST_BUILD` 功能隔离。
- **仍待本机验收**：本轮未运行 RGBDS 编译／链接、未生成 REF-305 MAP、未做手机实测。用户须重新构建 Red／Blue／battle-test，检查 ROM0 至少 64B 余量及相关 ROMX bank，并实测 ID23／62 从 `(5,4)` 面朝 UP 按 A 可隔柜台对话、警员转向玩家且呈 Gold 红色。源级审计不代替实机验收。

## REF-5.62.304｜圆朱东西门房独立警员对象试点（开发候选）

- 基线：以用户提供的干净 HEAD `27a2086219b56238e26844676f3a5328e5b567ee` 为起点，先应用用户的 REF-303 工作区补丁，再应用本轮 NPC 试点增量；不重复叠加 FIX-301/302 或旧 TODO 包。
- ID23 `Route38EcruteakGate` 与 ID62 `Route42EcruteakGate` 各自恢复 Gold 原版一个警员对象：坐标 `(5,2)`、站立向下、RBY 精灵映射 `SPRITE_GUARD`、对象文本 ID 1。
- 两张地图保留独立 Runtime Header、RuntimeObjects、TextPointers 和对话内容。西门房询问 NEW BARK TOWN／PROF.ELM；东门房提醒 MOUNT MORTAR 像迷宫。两者都使用原版对象加载、精灵绘制、面对玩家与 A 键文字分派，不共用对话指针。
- Gold 原版两个门房均只有一个 `object_event`，MapScripts 的 scene scripts/callbacks 为空，Officer 脚本只是 `jumptextfaceplayer`；本试点不引入剧情旗标或复杂事件。
- 项目正式版本为 `REF-5.62.304`；游戏内正式版和 `BATTLE_TEST_BUILD` 构建统一显示短标签 `REF-304`；只取消独立 `TEST-NNN` 版本文本，不删除 `BATTLE_TEST_BUILD` 宏及其测试功能隔离。
- 新增 `tools/johto_gatehouse_npc_pilot_304.py` 与专项单元测试，核对 Gold 对象来源、地图本地对象／文字指针、ROMX 同 Bank、Guard sprite sheet、对象加载路径及跨门房串台负向故障注入。
- 仍属开发候选：静态审计不代替 RGBDS 链接或设备实测。用户本机须重编 Red／Blue／battle-test，确认三个产物游戏内显示同一 `REF-304`（对应项目正式版本 `REF-5.62.304`），并逐一验 ID23／62 的警员显示、朝向、A 键对话、离开重进及东西门房切换后不串台。其余 8 座门房 NPC 与公园事件仍未接入。

## REF-5.62.303｜门房共享入毯引擎与配置表（正式 REF-5.62.303／测试 TEST-234；开发候选）

- 以已提交、干净的 `27a2086219b56238e26844676f3a5328e5b567ee` 为唯一基线；本轮不重复叠加 FIX-301/302、旧工作区补丁或 CLEAN-302 的清理包。
- ID23 圆朱西门房与 ID62 圆朱东门房使用一份 Bank `$53` 的 `JohtoGateHorizontalCarpetInbound303` 和两条坐标配置；西门房 Bank `$4E` 只通过已有 far-call 机制调用。保留两侧向外 Warp、边界、地面/墙掩码、单车规则与已验证的东/西通行。
- 其它 8 座活动门房仍使用各自已验收的 Gate_Coll、Gold 角色网格或公园东门房成熟阻挡掩码，不强行统一不同碰撞后端。公园两门房仍遵循 Gold `INDOOR` 禁骑车，普通 Gold `GATE` 维持原骑车许可。
- 使用统一源级 ASM 解释器覆盖两座门房各172条相邻步进，需验证配置漂移、调用遗漏、方向分支错误故障注入；保留 10 座、32个登记地毯以及音乐与骑车审计。源级结果不代替 RGBDS 重链接或设备验收。
- **版本识别修正**：基于上一版正式 `FIX-5.62.302`／测试 `TEST-233`，本轮显示为正式 `REF-5.62.303`／测试 `TEST-234`，避免用户用新旧 ROM 交叉验收时无法分辨；原测试构建的 `BATTLE_TEST_BUILD` 分支不改变，只更新版本文本。同步更新已有工具中的版本合同与测试。
- 仍属开发候选：只准备从当前已应用 REF-303（旧显示版本）到本轮带版本号候选的增量补丁，以及从确认 HEAD 到本轮带版本号候选的累计全量补丁。两者互斥；不制作正式清理三件套／Git 日志，不执行用户 Git Commit/Push、ROM 编译或链接。

## CLEAN-5.62.302｜圆朱东／西门房地毯入毯修复正式收口（2026-11-01）

- **已核实 Git 基线**：项目导出记录的分支为 `常规功能备份`，最近正式 Git HEAD 为 `ba5544bcf730e1f17ce2ae62a6c7c6d9b01bc9c7`，基线游戏版本 `MAP-5.62.299`、测试版本 `TEST-231`。当前开发工作区累计包含 MAP-300、FIX-301 与 FIX-302，最终版本 `FIX-5.62.302`、`TEST-233`；这些工作区改动尚未提交。
- **用户确认边界**：用户已确认 FIX-302 工作区补丁可以进入正式清理；这不等于已完成本机 RGBDS 编译、最新 MAP 容量验收或手机实测。
- **提交模式**：累计差异同时包含游戏运行代码／地图资源与独立 `tools/`、测试、审计及维护文档，按项目模式 A 拆成两笔：先 `feat(johto)` 功能，再 `test(tool)` 工具／审计。Git Commit／Push 由用户自行执行。
- **功能提交范围**：活动地图 35→38，新增稳定 ID 62–64 的圆朱东门房、Route42、Mahogany Town 室外；接通圆朱东侧门房、Route42 与 Mahogany Town 的已登记双向连接。Route43、Route44、Mt. Mortar 洞口和 Mahogany 室内入口继续关闭。随后修复 ID62 东门房上下地毯换道，并修正 ID23 西门房与 ID62 东门房从普通地面进入门毯的方向性碰撞；MAP-300 仅新增三张地图的 Gold 来源资源；FIX-301／302 不改既有 Gold 原始地图、成熟角色／阻挡掩码、既有 Warp 目标与外向触发方向。
- **门毯规则**：ID23、ID62 两座横向门房共用明确的方向性入毯判定。只对登记地毯目标格及相邻合法一步开放，包括上／下普通地面进入、室内侧向进入和上下地毯之间换道；其它墙格仍由成熟掩码阻挡，门房外向 Warp 仍由原碰撞方向守卫决定。步行与自行车共用相同空间移动入口。
- **工具／审计提交范围**：覆盖 10 座活动门房、32 个登记地毯格及各自的 Gate_Coll、Gold 角色网格或专用成熟掩码策略；对 ID23／62 实际 ASM 分支做有限指令模拟，并为上方、下方、侧方入毯遗漏增加负向故障注入。同步维护 MAP-300、音乐／骑车、Field Moves、Surf、Gold 综合迁移审计和历史阶段测试。
- **清理前静态复核**：门房行为审计 14/14 `PASS_REFERENCE_ONLY`；MAP-300 专项 83 项 `PASS_STATIC_ONLY`，14 项负向注入全部拒绝错误；门房音乐／骑车审计 386 项通过；Gold 综合迁移审计 1013/1013 `PASS_STATIC_ONLY`；Surf 门禁 38 张活动图／18 张含水图通过、2 项负向注入通过；Field Moves 覆盖 38 图／4360 WATER／10 CUT／176 HOP；ASM 局部符号预检 2092 文件通过；3 张活动表 ASSERT 与自测通过；完整 pytest `480 passed, 21 skipped, 90 subtests passed, 0 failed`。
- **跳过项说明**：21 项跳过包含缺少独立 MAP-300 stage-77 身份参考的测试、缺少生成 MAP 文件的容量测试、已被当前运行审计接管的历史阶段合同，以及缺少独立 MAP-299 mature NPC 来源的测试；不以当前候选资源冒充缺失参考。
- **未验证事项**：本轮未编译／链接 ROM、未生成 FIX-302 Red／Blue／TEST MAP，也未做手机实测。此前 MAP-300 的 ROM0 64B 与 Bank `$53` 余量属于旧构建，不能代表 FIX-302；必须以用户本机新编译生成的 MAP 为准。静态 PASS 不等于 ROM／设备 PASS。
- **三件套应用顺序**：①当前已应用 FIX-302 的工作区只应用清理增量；②从 `ba5544bc...` 干净 HEAD 开始只应用累计全量，二者互斥；③完整最终状态应用工具／审计反向隔离补丁，先提交功能；④对同一反向隔离补丁执行 `git apply -R` 恢复工具／文档，并执行 `chmod +x tools/johto_east_runtime_gate_300.py` 恢复该新增脚本的可执行位，再提交工具／审计。用户自行核对并 Commit／Push。

## CLEAN-5.62.298｜西向走廊与普通 Town Map 跨 Bank 修复正式收口（2026-10-31）

- **已确认 Git 基线**：分支 `常规功能备份`，干净 HEAD `f099432d6f86aa60e4032af19c8a916927b5092f`，基线游戏版本 `FIX-5.62.295`。本轮累计差异包含游戏运行代码/地图资源与独立工具审计，因此按项目要求使用**模式 A 双提交**。
- **用户反馈范围**：用户确认本轮西向地图与道路改动除此前一直未验的普通 Town Map 历史问题外“别的都改挺好的，没看出什么问题”。该反馈可记录为圆朱西门房→38号路→39号路→浅葱市主通行链的设备观察；不能扩大成所有地图菜单、Red/Blue 两版、全部边界与所有旧存档均已逐项验收。
- **功能提交范围**：活动地图 28→32，开放圆朱西门房、38号路、39号路和浅葱市室外；接入双向 Warp/边界、Gold 地形与跳崖、浅葱 Surf/Fly/地点名/路牌；浅葱建筑、Route40 与未审计剧情保持关闭。普通 Town Map 修复 Johto 名称指针跨 Bank 误读：在正确 Bank 内先有界复制名称到 WRAM，再绘制玩家标记；Kanto 原路径不变。正式游戏版本 `FIX-5.62.298`，`TEST-231` 不变。
- **工具提交范围**：更新 32 张活动地图、14 张含水地图、门房/连接/Field Moves/Surf/地点名等累计合同；新增西向走廊专用运行门禁与 Town Map 跨 Bank 初始标记强制检查及负向故障注入。开发者审计仍不挂入 Makefile，静态 PASS 不冒充 ROM/手机 PASS。
- **尚未验证**：AI 未编译/链接 ROM；当前没有 `FIX-5.62.298` 的新 Red/Blue MAP，因此 ROM0 `>=64B` 与相关 ROMX 余量仍需用户本机构建确认。用户尚未明确报告 `.298` Town Map 修复后的重复开关地图菜单结果；清理日志必须保留这一风险。
- **清理前静态复核**：Gold 综合迁移审计 `911/911 PASS_STATIC_ONLY`；西向走廊专用门禁 40 项通过；开发者 Surf 门禁为 32 张活动地图 / 14 张含水地图且 2 项故障注入通过；ASM 局部符号 2090 文件通过；完整 Python 回归 `468 passed, 18 skipped, 82 subtests passed, 0 failed`。
- **三件套/双提交顺序**：①当前 `.298` 开发状态→最终清理状态；②最终清理状态→仅保留第一笔游戏功能的工具/审计反向隔离；③`f099432d...`→最终完整清理状态。①与③互斥；先应用②后提交功能，再 `git apply -R` ②恢复工具/文档并提交第二笔。Git Commit/Push 仍由用户执行。

## FIX-5.62.298｜普通 Johto 城镇地图跨 Bank 名称读取修复（开发候选，2026-10-31）

- **用户实机反馈**：浅葱市打开普通 Town Map 出现乱码；此前圆朱市打开 Town Map 后返回游戏会死机。此前这条菜单运行链没有完成实机验收，因此不能沿用 `.297` 的静态通过结论。
- **根因**：Johto 当前地图由 Bank `$35` 的扩展 Town Map 表返回名称指针，但旧 `DisplayTownMap` 在 far call 返回 Bank `$1C` 后，仍把该 `HL` 当本 Bank 字符串交给 `CopyTownMapDisplayName`。`.295` Red MAP 可核对：圆朱名称地址 `$35:$7b3b`，同地址在 `$1C` 落在 Gym 音乐数据；错误读取会一直复制到偶然遇到 `@`，可造成图例乱码并越界覆盖 Town Map 共享 WRAM，退出后才死机。
- **修复**：普通 Town Map 的 Johto 初始标记在进入 Kanto `GetFlyTownMapPlayerMap` / `DrawPlayerOrBirdSprite` 之前分流；名称改由 `LoadJohtoBrowseEntry` 在正确 Bank 内有界复制到 `wBuffer`，坐标只由 `DrawJohtoPilotFlyPlayerMarker` 消费，不再跨 Bank 解引用名称指针。Kanto 路径保持原样。
- **主动门禁**：综合迁移审计新增 `johto_town_map_cross_bank_initial_marker`，并加入负向故障注入；任何把 Johto 初始路径重新接回 `DrawPlayerOrBirdSprite` / `CopyTownMapDisplayName` 的改动必须 FAIL。
- **版本与范围**：游戏版本 `FIX-5.62.298`，`TEST-231` 不变；`.297` 的 32 张活动地图、西门房→38→39→浅葱、浅葱 Surf/Fly 继续保留，浅葱建筑与 Route40 仍封闭。
- **验收边界**：这仍是开发候选。AI 不编译/链接 ROM，也不把静态 PASS 视为设备验收；用户需本机构建 Red/Blue，确认最新 MAP 的 ROM0 `>=64B`，并在圆朱/浅葱反复执行“打开普通 Town Map→上下浏览→B退出→继续走动”，另回归 Kanto 普通 Town Map。

## MAP-5.62.297｜圆朱西门房 → 38号路 → 39号路 → 浅葱市运行候选（2026-10-31）

- 活动地图由 28 张扩展为 32 张；新增稳定 ID 23–26，对应圆朱西门房、38号路、39号路、浅葱市。
- TEST-231 保持不变；本轮只开放浅葱市室外、路牌、Fly/Surf 与西向通行链，建筑内部及 Route40 继续封闭。
- 静态审计不等于 ROM/手机验收；AI 不执行编译/链接，最终仍需用户构建 Red/Blue 并检查 MAP/ROM0 预算及手机双向通行。
- 当前仍属开发阶段：交付只提供“当前实际状态→`.297`”增量补丁与“已确认 Git HEAD→`.297`”全量补丁，两者互斥；不制作正式 Git 提交日志或清理三件套。

## CLEAN-5.62.296｜37号路／圆朱市及开发者Surf门禁正式收口（2026-10-31）

- **已确认基线**：用户新上传的`FIX-5.62.290.zip`中`RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt`记录分支`常规功能备份`、干净HEAD `a6141c690bb7bf6fca128011498cac2526124666`，已完成此前`.290`双提交。`.293～.296`属其后累计开发状态，不能倒退用旧`.282`HEAD；当前游戏字符串为`FIX-5.62.295`，测试字符串`TEST-231`保持不变。
- **用户反馈范围**：`.295`圆朱市冲浪无法下水问题已由用户回复“没问题了”，其他所见暂无新问题；这不代表所有地图、所有ROM色版及所有Save/Continue路径都逐项完成验收。本轮清理只改说明与交接文档，不改游戏ASM／Makefile／ROM0／存档结构。
- **模式A两笔提交**：第一笔为37号路、圆朱市运行资源／Field Moves和`.295` Surf修复；第二笔为`.293～.296`的Gold/NPC来源准入、真实执行入口与水域清单、错误注入及长期文档。游戏运行`scripts/*.asm`只能在第一笔；开发者Surf审计绝不能绑到用户`make`中。
- **三件套**：①当前已打上`TOOL-5.62.296`的工作区→本轮清理文档增量，②最终状态→仅功能状态的工具/审计反向隔离，③该 `.290` 干净HEAD→完整最终状态的累计全量；①与③互斥。两份中文日志分别用于功能、工具提交；用户自行核对HEAD/index并Commit/Push，助手不操作用户Git。
- **下一批禁止偷跑**：Route38、圆朱西门房仍停留在`candidates293/`，没有运行Header/Warp；成熟NPC碰撞差异、内部门毯回程陷阱及Bank/边框必须先过审。最新`.295` ROM MAP未提供，ROM0≥64B和ROMX Bank空间仍待新MAP验证。完整交接包见`JOHTO_296_HANDOFF`，附Gold+NPC+当前源码与来源说明。

## TOOL-5.62.296｜开发者修改地图时主动执行的Surf运行链审计（不挂用户编译）

- 用户明确要求：风险必须由开发者在写图期间主动发现并修复，不允许把失败拖到玩家本机编译阶段。**禁止把Surf审计强行绑入Makefile、RGBASM或RGBLINK。**
- 每次新增或修改地图/水格/技能分派，开发者立即执行 `python tools/johto_surf_dev_check_296.py --project . --gold-root <完整Gold原版目录>`；根据原始Gold水格枚举活动地图，验证按A与道具下水、四方向步进、ROMX水上移动与安全上岸、ROM0返回标志及全部注册地图Bank/角色合同。
- 审计必须自行运行新活动图未登记与真实ROM0移动分派断开的故障注入；Fail就停在开发者本地修改，修好后重新跑。交付前还须完整Gold综合审计与全量测试、补丁回放；项目文件不依赖用户运行该脚本。
- 新增的 `tools/johto_surf_active_water_manifest_296.json` 锁定活动地图和Gold水坐标，`johto_surf_manifest_from_gold_296.py` 仅可在真实参考复核后更新，不能为消除告警盲目重生成。静态通过不等于ROM成功链接或真机实测。
- 本轮**仅工具/测试/文档变更**，不修改已验收的`FIX-5.62.295`游戏版本与`TEST-231`，不修改ROM0或游戏运行代码。

## FIX-5.62.295｜圆朱市冲浪修复候选

- 修复圆朱市Gold水域登记与Surf移动分派之间的断链；复用原Gold水／上岸逻辑，不改已验收道路地图。新增通用Gold水地图运行链审计与负向测试。游戏版本FIX-5.62.295，测试TEST-231；尚待用户新ROM/MAP和实机验证。

## MAP-5.62.294｜运行地图候选：37号路、圆朱市（保留38号路西门房封闭）

- 在已检验的 MAP-293 Gold 资源基础上，接入 Route37 与 EcruteakCity 运行 Header、双向 NORTH/SOUTH 邻图镜像、稳定 ID/28 活动槽、ROMX $51 同 Bank 脚本、陆地空间角色、边界分派、音乐／Town Map／地点名。保留 Route38 和圆朱西门房为尚未开放的来源候选。
- 新增 `tools/johto_corridor_runtime_gate_294.py` 并挂入综合审计，针对连接源偏移、显示宽度、碰撞实际分派、同 Bank 脚本和封闭入口设负向检查，不以资料来源检查替代真实运行层验证。
- 项目版本 `MAP-5.62.294`、`TEST-231`。此处为待链接与设备确认的运行候选；缺少用户最新 MAP，不证明 ROM0 剩余 ≥64B 或新 Bank 实际可以链接，也不声称手机验收。

## FIX-5.62.290｜CLEAN｜本批城都地图路线正式提交准备

- 本次从已提交 `.282` HEAD 到用户上传 `.290` 实际工作区收口，含 `.283～.290` 游戏功能与 `TOOL-291/292` 审计。清理采用模式A：两笔Git提交（先功能，后工具/审计/文档），提供3补丁2日志；**补丁基线以用户最新文件为准**，已确认的14处 `jp` 长跳转不回退。
- 用户报告 `.290` 的35号路北向36号路右上角树林残留已修复；用户未提供对应新版MAP，严格ROM0和银行容量仍以以后本机新链接结果为准。已开放地图仍是26张；37号路、剧情未激活。
- 以后添加门房/地图不能只验证Gold原始图或单向Warp。所有活动连接必须先通过 `johto_active_seam_coverage_gate_291.py` 及其292版东西向高风险条带审查，缺覆盖就FAIL。详见 `RPP_DEVELOPMENT_PITFALLS.md` 的按症状/根因/负例规范。

## FIX-5.62.290｜Route35北接Route36右上角树林残留（窄图接宽图可视条带）

- 用户 `.289` 手机截图及视频：35号路北向36号路时右上角残留树林；36号路向东桔梗市连接正常，不能重写其边界。旧NPC `.223` 资料 `docs/JOHTO_CONNECTION_VISUAL_223_CLOSEOUT.md` 明确记录同类问题并规定北向预览宽度为 **13列**。
- 根因：`JohtoNorthRoute35RuntimeHeader` 的 NORTH 条带仅从 Route36 复制10列，WRAM第13–15列继续显示默认`$05`，造成画面右上角的树残留。改为 `JOHTO_ROUTE35_WIDTH + MAP_BORDER`（10+3=13），只绘制多出的右侧3列；仍仅允许 Route35 x17 ↔ Route36 x17 越界，37号路继续封闭。
- 旧可执行脚本未随NPC交接包提供，但已在现有 `johto_route36_seam_audit_289.py` 中添加 Gold原始字节、3行×13列、源行偏移、WRAM3+13=16边界容量和负向注入；复制12、10列、超宽14列或错误源行/目标列必须失败。变更不增加ROM0指令，不修改Gold原图、碰撞、Warp、图块集或Bank分配。
- 版本 `FIX-5.62.290`；测试版本 `TEST-231` 不变。仅静态候选，仍需本机重新编译并核对新MAP ROM0≥64B，再重走35→36、36→35以及36↔桔梗，并检查骑车和画面滚动。

## FIX-5.62.289｜打通36号路南侧35号路、东侧桔梗市两条Gold原版无缝连接（开发候选）

- 对照Gold `data/maps/attributes.asm` 与NPC-243成熟阻挡掩码恢复 Route35北↔Route36南的单列x17通行、Route36东↔VioletCity西的y8/9双行通行；Route36北端37号路仍封闭。
- 三张运行地图分处不同ROMX Bank，连接屏幕图块复制先按现有Map Bank读取；因此通过同Bank不可变邻图镜像保证滚屏边界正确，不直接将跨Bank原始块指针放入连接Header。
- 保留Route36遗迹门房及公园东门房4条Warp槽位，不打开剧情、NPC/树、其它边界；脚本和测试增强到真实动态双向连接强制审计。
- 正式版FIX-5.62.289，TEST-231保持不变。当前仅静态候选；用户仍需本机编译Red/Blue，提供最新MAP确认ROM0≥64B，再实机验证步行/骑车往返与滚屏，无Git提交。

## FIX-5.62.288｜公园黑区越界、东门房空气墙与长草脚部遮挡（开发候选）

- 用户实机反馈两座公园门房返回黑区、东门房空气墙、公园外围骑车越界及Park长草角色不遮挡。修复实际运行分派：新三图纳入 `JohtoPilotIsClosedOutdoorEdge`；东门房恢复NPC-243成熟16字节阻挡掩码；Park长草 `$3A/$3B/$4A/$4B` 的脚部OAM优先级。
- 新增强制 `johto_park_runtime_regression_audit_288` 和负向测试，保留原始地图、26个活动地图、旧遗迹门房和已有Warp目的号；`FIX-5.62.288`，`TEST-231`不变。等待用户本机编译和实机验收，见 `docs/JOHTO_PARK_288_RUNTIME_REGRESSION.md`。

## FIX-5.62.287｜公园两座门房进入死机修复（源码候选）

- `.286` 的3张公园地图 Header 在ROMX Bank `$50`，却引用 Bank `$4C` 的 `JohtoSouthScript`；`RunMapScript` 在地图Bank内以 `jp hl` 执行脚本，造成跨Bank错误跳转，进入门房后可能死机。改为3张 Header引用同Bank的 `JohtoParkLocalScript`，只执行 `EnableAutoTextBoxDrawing` 后返回，不改变 Warp/音乐/地形。
- 新增全体26张活动地图 Header与MapScript同ROMX Bank检查，验证 `RunMapScript` 必经 `SwitchToMapRomBank` 并原址跳转；故意把任一新地图改回旧脚本必须失败。正式版本 `FIX-5.62.287`，`TEST-231` 不变。
- 36号路稳定ID16一直是活动地图，`.286` 已在其运行对象中追加公园东门房两个Warp（保留原遗迹门房编号0/1），不是整条道路未解锁。此轮仅修死机源，门房及36号路完整实机通路仍需用户新ROM回归。
- 本轮不编译ROM、不做Git提交；需用户本地重新链接、核对ROM0不少于64B并验证南／东门房往返和旧36号路遗迹门房。

## FIX-5.62.286｜自然公园、35号路公园门房、36号路公园门房及道路贯通（离线开发候选）

- 依据Gold原版地图与旧NPC参考接入26张活动地图：公园独立图块与原始540B、两座共用门房分别16B和20B；35号路与36号路原有已验收功能保留。
- 启用南侧与东侧门房精确方向与目的槽的双向Warp；旧36号路遗迹门房的两个源Warp槽位不变。门房内音乐继承与骑车禁止、公园骑车许可、Gold地形阻挡、地点名称及Town Map同步维护。
- 公园NPC、捕虫大赛、北侧其他入口及35/36号路直接无缝连接暂不开放；不可把地图静态审计通过等同于ROM链接、边缘显示或手机验收。
- 版本FIX-5.62.286，TEST-231不变；不得将自动生成2bpp纳入提交；本机需新Red/Blue ROM和MAP，ROM0至少64B。

## FIX-5.62.285｜35号路栏杆碰撞真实入口修复（待实机验证）

- 实机视频 `62987.mp4` 证明：35号路从满金北门房出去，左侧视觉栏杆可被步行/骑车穿越，而右侧外观相近栏杆正常。`.284` 把国家公园入口 `(3,5)` 加入 `JohtoSouthMatureDoorFence`，却未验证这条函数能否在普通移动路径被调用；因此属于修错层级。
- 根因：`JohtoOverworldSouthLandDecision` 的地形分派只接收稳定ID10～15。新增 Route35(ID17) 与 Route35GoldenrodGate(ID18) 遭 `.route33` 回退，E=2 进入旧的 8×8 图块碰撞；因此 Gold 16×16 `Route35.roles.bin` / 门槛封锁和骑车通用规则均不能被可靠执行。
- 修复：在 ROMX Bank `$4F` 的入口显式检查 ID17、ID18，并汇入原 `.activeSouthMap` 的 `HandleLedges → JohtoSouthSpatialStep`；旧10～15和 Route33 继续原路径，**ID16 Route36 不纳入此范围**。不修改ROM0指令、不编辑Gold `.blk`、角色表、门槛和Warp、地毯、Surf/Cut、音频或存档结构。
- 新增强制审计及4项负向测试：删掉17、遗漏18、误把16接进分派、丢失公共执行入口必须失败。项目版本 `FIX-5.62.285`；测试版 `TEST-231` 保持不变。旧 `.284` MAP不能证明本次ROM链接余量，手机与新的Red/Blue ROM/MAP仍待验证（ROM0≥64B）。

## FIX-5.62.284｜35号路南边框、国家公园门槛及北门房行为审计（开发候选）

- 用户 `.283` 视频和截图暴露南侧树林补图、可横穿的未开放公园入口和门房落点疑问。Gold 原图及旧 NPC `GATE-224` 资料均齐全；发现 `.283` 实际对象的 DESTINATION ordinal 写错：满金→门房写0而应2，门房→满金写2/3而应都为0；已修正。不改原 Gold `.blk`、活动图数、原有双向 Warp 目标和存档。
- 从同 Bank `$4E` 后置缓冲分发补充 `PatchJohtoRoute35SouthBorder`，对 Route35 南缘补齐3×10个已经在 NPC-243 验收的 JOHTO 图块集安全预览字节；保留 Azalea 西墙、Goldenrod 北边框，加载后单次 ROM0 跨Bank钩子不增加调用。图块集不同，不盲目直接复制 JOHTO_MODERN 块号。
- 对照旧 NPC 原始阻挡掩码与 Gold 角色表：Route35 `(3,5)` 是未开放国家公园入口应封闭，外侧 `(9/10,33)` 为合法双车道地毯必须可停留、左右移动，仅在其上按 DOWN 碰撞时才 Warp。
- 保持已登记 Gold 0-based 目的槽与落点：城镇 `(19,1)` 到门房 `(4,7)` 不额外步进；室内北口出去到 Route35 `(9/10,33)` 不强制步进；从 Route35 进门房北口 `(4/5,0)` 自动向下1步；从门房南口回满金 `(19,1)` 再向下1步。加强运行审计确认合同与实际选择路径。
- 新增/强化失败注入防止漏掉南部预览、破坏任一行数据、误放开公园入口、缩窄合法地毯与改坏到达步进。所有静态结果都不代表手机实测；用户须本机编译链接并检查 ROM0 最新 MAP ≥64B。
- 游戏正式版升至 FIX-5.62.284，测试版 TEST-231 不动，不提交 Git，不生成 .2bpp / ROM 构建产物。基线为用户已打上 `.283` 的工作区，累计全量仅适用已确认 `.282` Git HEAD 2b171bcdcfa8a08570d19af136f9ee6d02f5cb0b，两者互斥。

## FIX-5.62.283｜满金市北门房与35号道路运行接入（静态开发候选）

- 基于已提交的 FIX-5.62.282（HEAD 2b171bcdcfa8a08570d19af136f9ee6d02f5cb0b）接入新地图两张：Route35GoldenrodGate 和 Route35；活动地图数 21→23。游戏显示版本提升至 FIX-5.62.283，测试版仍为 TEST-231。
- 使用交接 Gold `Route35.blk` 180B、`NorthSouthGate.blk` 20B、既有成熟 JOHTO_GATE 布局，精确注册满金市北门、门房两侧双向 Warp；Route35 → Route36 无缝连接及国家公园室内入口保持关闭。
- 按现有音乐继承与 Bike Song Off 同曲不重播策略接入第6座活动门房；重新核对中性地名牌、Town Map、两格门毯的左右移动、Route35 水格及单棵 Cut 树（$5B→$90）。
- 工具审计必须验证23张活动地图注册、Gold 资源逐字节、6座门房双向来源、合法 Warp 不与未开放门槛重叠、未开放出口保持关闭；原21图功能不可被弱化。
- 此版本仅是静态开发候选，需用户本机 Red/Blue ROM 构建及最新MAP（ROM0保留≥64B），再做门房、骑车/步行、音乐续播、Cut/Surf及地图滚屏实机验收；未自行链接ROM或修改用户Git。

## FIX-5.62.282｜正式验收收口（2026-10-31）

本轮对 `FIX-5.62.282` 用户工作区做正式模式 A 清理：普通行走门房音乐此前正常，用户实测确认骑车且关闭 Bike Song 的同曲重播漏洞已解决，且 .281 两格门毯可左右行走/骑车。Red/Blue 新 MAP 各留 ROM0 84B（下限64B）。正式版本仍 `FIX-5.62.282`，测试版仍 `TEST-231`；本次仅整理项目验收和下一批准入文档，未更改游戏运行代码。下一开发目标是满金市北门房 `Route35GoldenrodGate` 与35号路，不属于本次清理交付的已开放地图。

## FIX-5.62.282｜五座活动门房音乐续播及 Bike Song Off 缓存修复（开发候选）

- 从 `.281` 已修复工作区继续，不重复修改森林门房地毯、34号路／满金市地形。用户反馈门房内应延续进入前道路／城镇的歌曲与播放进度，尤其是最近启用的两座桐树林门房。
- 实际运行问题一：`home/audio.asm` 中 `CompareMapMusicBankWithCurrentBank` 只是 `ret`；骑车并关闭 Bike Song 的路径此前执行 `cp $2`（Carry=1），随后 `bit` 不改变 Carry，导致“当前歌号已播放则直接返回”的检查被 `jr c` 跳过，每次重新发送音乐请求。该存根明确清除 Carry，且不得抑制不同歌曲正常换曲。
- 实际运行问题二：`JohtoPilotLoadMapMusic` 的桔梗市侧合法来源分支缺少 `jp .sourceValid`，落到桐树林南门房校验，结果错误回退31号路主题；仅补回合法分支，不改来源登记及其它地图。
- 扩充既有 `tools/johto_gate_music_bike_audit.py`，通过小型 ASM 条件跳转解释器验证全部5座活动门房的每一个合法来源与错误来源在 RBY、GSC 场景选路中的最终选择；增设 Warp→音乐加载→同曲缓存、Bike Song Off 时 Carry 清理检查与8项专项/反向测试。新门房遗漏来源或续播机制被删会让综合审计失败。
- Gold 原版／成熟 NPC 参考分支仅作为选曲与骑行条件依据，不直接使用旧项目的物理地图编号；旧交接快照没有完整 `tools/` 可执行代码，不能宣称旧审计可运行。
- 正式版本 `FIX-5.62.282`，`TEST-231` 不变。源码静态审计无法测量 ROM 中实际播放指针；未自行编译 ROM 或提交 Git，用户仍需本机重编 Red/Blue、核对新MAP ROM0≥64B，实测五座门房入出双方、步行/自行车 Bike Song On/Off 及五种音乐模式。

## FIX-5.62.281｜34号路桐树林北门房合法地毯横向移动修复（开发候选）

- 用户实机报告：从桐树林北门房出来，可以站上34号路两格入口地毯，但不能在两格之间左右行走，骑行同样受阻。源码定位 `.271` 的未开放建筑门槛黑名单仍包含 `(13,37)/(14,37)`，与现行已注册 `Route34 -> Route34IlexForestGate` 两条 `WARP_CARPET_DOWN` 冲突；原 `.278/.280` 路径审计起点用 y36，未检测 y37 地毯横向通行。
- 仅从 `JohtoSouthMatureDoorFence` 封锁表删除两处合法 Warp 地毯坐标，其余24个未开放房门继续封锁。Gold 地形角色、图块、门房转场、骑车标记和 Gold/关都规则不改。`JohtoSouthPortalCollisionExit` 保持站在门毯**向下撞墙**才返回门房；左右走两格地毯只是正常移动，不触发 Warp；恢复步行/骑车共用通路。
- 扩充既有成熟门槛和34号路专项审计：核对实际运行黑名单与注册 Warp 不相交、两格与邻近上侧地形可走、下撞方向准确；新增左右两格错误封锁和改坏出门方向的负向测试。已有 Cut、Surf、跳崖、飞行、配色、地名、边框不另行变更，防止为了修补门口改变成熟森林。
- 正式显示版本 `FIX-5.62.281`，`TEST-231` 不变；ROM0 只变更相同长度版本文本，门槛表减少6个 ROMX 字节。仅离线测试，Red/Blue 新链接 MAP≥64B 与手机两格横向/骑行/进出门验证仍待用户完成。开发阶段只交互斥增量与全量两份补丁，不操作原用户 Git。

## FIX-5.62.280｜合并工作区的全项目静态复核及正式版本校正（开发候选）

- **版本实际生效**：`data/game_version.asm` 普通版从 `FIX-5.62.276` 修正为 `FIX-5.62.280`，覆盖已经累积的 `.278` 工具及 `.279` 游戏修复；测试 ROM 专用 `TEST-231` 不变。字符串字节长度不变、无新 ROM0 指令，不以旧 MAP 宣称新构建验收。
- **完整开发候选**：以 `.276` 用户实际 Worktree ＋ `.278` ＋ `.279` 已交付内容逐层合并；森林成熟碰撞/Cut/Surf/昼夜配色、跳崖输入清理、桧皮镇西侧补图、34号路四列通行及满金市北部预览均保持原状。
- **飞行解锁防回归**：新增 `tools/johto_fly_visit_audit_280.py` 并接入原城都迁移总审计；交叉核对11个稳定飞行目的地的独立事件、实际地图注册、已访问事件位、飞行切换二次检查和 Gold 原始安全落点。当前五座活动城镇对应真实可走落点；另六座仍预留，不因为地名可浏览而自动解锁。加入错误注入和实际版本/项目标题一致性测试。
- **复核范围**：按 Gold 原图执行全部活动地图的 Surf/Cut/跳崖、南线空间水格、森林成熟模块和昼夜图色、门房音乐/骑车、地点名牌及 Town Map、Route34/Goldenrod 边界、原始编译前符号和三条表长 ASSERT。此处均为**离线审计**，不是模拟器执行或设备验证；未开放室内/Route35 不擅自解锁。
- **交付边界**：开发阶段只给两份互斥 `.patch`，增量以用户本轮上传的 `.276` **实际未提交 Worktree** 为前置，已累计包含 `.278`、`.279` 和本轮 `.280`（无需另外打旧补丁）；累计全量以导出记录确认且通过历史补丁逆推的 `b4148ccb783bdf734d621d0b8e8419f24ffe72da` 为前置。不得叠加；无 ROM 编译、链接、新 MAP 或 Git Commit/Push。ROM0 的 `.276` MAP 只作旧证据，本地正式新构建必须确认不少于64B。

## FIX-5.62.279｜34号路／满金市实机截图三项修复（开发候选）

- 用户实机截图确认：森林北门房外34号路右侧树海变空白；34号路往满金市有空气墙；满金市继续向北时门房上方缺失连接预览。此前 TOOL-278 **只看地图存在与可达性**，并错误地把仅两列通行写进了测试，不能再作为实机通过证据。
- Route34 对象 `db $00` 改回 Gold / NPC-243 的室外树墙 `$05`，不修改 Gold `.blk`、地图块集、森林碰撞或 Warp；原版 `data/maps/attributes.asm` 明确为 `$05`。
- 修正有向边界：Route34 `(x=8..11,y=0,UP)` 及 Goldenrod `(x=18..21,y=35,DOWN)` 对称放行四列，坐标与成熟 NPC-243 ILEX-216 一致；其他边界保持封闭、未开放建筑保持禁止进入。
- 满金市北侧图外 `MAP_BORDER` 的三行×十列预览，精确复用旧成熟 `PatchJohtoGoldenrodNorthBorder` 的30字节（来自 Gold Route35 底部三行），**只显示、不解锁 Route35**。在现有 `LoadTileBlockMap` 后置跨 Bank 调用点并入统一 ROMX 边框分发：先保留桧皮镇西墙，再补满金北缓冲，覆盖完整载图和无缝连接两种路径，ROM0 新增调用数为零。
- 扩展 `johto_route34_goldenrod_audit_278` 与负向注入，拒绝把4列缩回2列、使用空白边框、删掉后置调用/桧皮镇原补图、改坏30字节预览、擅自开放 Route35；旧 `johto_mature_reuse_275_audit` 同步检查新的共同钩子。
- 本批为 `FIX-5.62.279` 开发候选；`TEST-231` 不变。手机与最新 Red/Blue ROM、MAP 尚需用户重编并验收，不编译ROM、不提交 Git、不引入 `.2bpp`/MAP 二进制。增量以**已应用 TOOL-278 的实际 Worktree**为前置；累计全量以确认的 Git HEAD `b4148ccb783bdf734d621d0b8e8419f24ffe72da` 为前置。两份互斥，不叠加。

## TOOL-5.62.278｜桐树林北出口至34号路、满金市通路强制复检（离线工具候选）

- 使用现有 `johto_rpp_pipeline.py --adjacent-pair Route34 GoldenrodCity` 验证 Gold 两图可批量预处理，原版无缝连接北 -5／南 +5；这两张图连同桐树林北门房已经是 `.276` 的21张活动地图之一，本次不重复新增地图。
- 新增 `tools/johto_route34_goldenrod_audit_278.py`，并并入城都总审计：同时核对 Gold 和 RPP 地图原始区块、ROMX 双向连接 Header 指针／复制宽度、北门房两条 Warp、边界精准放行列、关闭的建筑门与从门房到满金市城区的陆地实际连通性。验证仅静态，不能替代屏幕滚动、完整地图预览与手机运行。
- 更新已过时的吉花市门口 ROM0 单层断言和 Route33 直接 `callab` 形态断言，按现行 ROM0→ROMX/E 返回契约检查；ROM0 64B 负向测试改为显式注入 32B 旧MAP，不再将已链接的85B最新MAP误判失败。保留失败注入和全部64B安全门槛。
- 本批仅改离线 `tools/` 与文档，`FIX-5.62.276`、`TEST-231`、地图与森林 ASM/PNG、活动地图数量、ROM0及已验收 `jp` 均不变。开发态仅交两份互斥补丁，不生成正式 Git 日志，不构建ROM、不Commit/Push。用户设备仍需实测北门房进出、34号路北段连接/返程、满金市边缘滚动、Cut/Surf与昼夜。

## TOOL-5.62.277｜根据当前项目修订过时审计（仅工具开发候选）

- 本轮仅更新 `tools/` 审计与测试，不修改游戏运行 ASM、Bank、地图、PNG、`jp`、正式版本 `FIX-5.62.276` 或 `TEST-231`。
- 地名：同一条件守卫允许 RGBDS 的 `jp nz` 或 `jr nz`；保留 `$FC` + Johto 地区 + stable ID 三重限制，并通过破坏条件跳转的负向测试。
- 门口：不再要求已迁到 ROMX 的吉花市 Y10/X25/UP 入口仍写在 ROM0；改为检查 `CollisionCheckOnLand` 到 `JohtoPilotGateDoorApproachAllowed` / `JohtoOverworldSouthLandDecision` 的调用、E 返回值和 ROMX 内的精确坐标／方向限制。负向测试修改 X25 必须失败。
- ROM0：随包 MAP 出自更早的 `.270`，26B 不能证明当前 `.276` 已完成链接；离线源码审计将不足64B作为**显式警告**，而 `--require-fresh-map` 必须继续失败，绝不降低64B安全阈值。整合审计输出保留容量警告，静态通过不代表 ROM 构建验收。
- 交付仅两份互斥开发补丁 ZIP（`.276` Worktree 增量、确认 `b4148ccb` 基线累计全量）；不自行链接 ROM，不 Commit/Push。用户实测森林和桧皮镇门房外景已正常，其他功能不借此扩大验收范围。

## FIX-5.62.276｜修复成熟森林运行脚本的链接符号（开发候选）

- 用户本机 Red 构建在 `rgblink` 阶段出现3处 `Unknown symbol`，都来自 `engine/johto_ilex_mature_runtime_275.asm`：`JOHTO_ILEX_FOREST_WIDTH` 一处、`JOHTO_AZALEA_TOWN_WIDTH` 两处；不是 ROM0 / JR 错误。
- 以项目实际定义的 `JOHTO_SOUTH_ILEXFOREST_WIDTH=15` 和 `JOHTO_SOUTH_AZALEATOWN_WIDTH=20` 替换引用，计算方式与运行地图大小不变；不新增 ROM0 逻辑、PNG、2bpp、Bank 或存档字段，不修改用户已验收的 `jp`。
- 扩展成熟复用审计：解析真正 `DEF/EQU` 宽度定义，拒绝缺失的全局常量；增加两种错误名故障注入测试。原有本地标签预检不检查这类全局符号，之前的“静态通过”不能替代链接。 同时把南线几何检查器的游戏版本硬编码白名单调整为按21张活动地图及ROMX屋顶阶段校验，避免每次升版本后误报。
- 本机须重新 `make red`，再跑蓝版及最新 MAP（ROM0 安全余量至少64B），同时复测森林 Cut/Surf 和桧皮镇左侧补图。按项目要求未由 AI 自行链接 ROM／提交 Git；`.275→.276` 增量和确认 HEAD→`.276` 累计全量互斥，二选一。

## FIX-5.62.275 开发修复候选

以已上传 `.274` 与成熟 NPC-243/ILEX-217/GATE-202 为基准恢复森林碰撞、Cut、颜色和安全冲浪登岸；在地图块加载后的 ROMX 钩子补齐桧皮镇西侧门房外墙。只提交 PNG/ASM/成熟阻挡掩码源码，不提交 `.2bpp` 或 MAP 构建产物。TEST-231 不变。静态测试与本机编译/手机验收分开记载。

## FIX-5.62.274｜南线跳崖模拟输入结束后恢复碰撞（开发候选）

- 用户手机视频证实：部分跳崖落地后仍可走进树林，继而出现白屏／重启。定位两条未同步的生命周期：`_HandleMidJump` 结束时释放 `wd736.6` 和 `wd730.7`，但未清理 `wSimulatedJoypadStatesIndex`；`CollisionCheckOnLand` 又以残留的索引单独绕过碰撞。
- 修复：仅在跳跃动画且 `wWalkCounter=0` 之后同时清空两个模拟按键槽、索引、临时字段及忽略按键状态；ROM0 的普通陆地绕碰撞条件改查 `wd730.7` 活动标志（`LD A,[wd730]; RLCA; JP C`），不再看过期索引。这段调用仍占7字节，不增加 ROM0 使用量。保留两步跳崖队列、既有精确落点、Gold 源图与成熟森林图块、玩家修复的 `jp`。
- 33号道路／桧皮镇／桐树林共用跳崖动画，因此三者都需要实机回归；动画结束与额外碰撞跳过是源码可证实的错误路径，视频最后重启的精确 CPU 触发点尚不能从静态源码断言。
- 门房外侧：本次对照 Gold `AzaleaTown.blk`、`johto_modern_metatiles.bin` 与 `johto_modern.png` 后，当前运行图与原版字节一致。此前 `.273` 只改了室内门房资源，未解决室外画面；当前仍**不能宣称室外左侧缺图已修复**，须由用户在视频/标注中确认实际异常块坐标或通过显存截图进一步定位，不准任意删改 Gold 林地。
- 新增跳跃状态清理审计、负向故障注入，并接入城都迁移主审计。用户本机仍需编译正式 ROM、检查最新 MAP 的 ROM0 ≥64B，并验证持续按方向、B键、骑车、落地后树林阻挡与 Save/Continue；静态通过不等于手机验收。开发阶段只交一个 ZIP 两份互斥 `.patch`，不提交 Git、不替用户编译 ROM。

## FIX-5.62.273｜南线跳崖落点与桐树林门房成熟资源修复（开发候选）

- 参考 NPC-5.62.243 的 `ILEX-5.62.217`：保留共用 `HandleLedges`、两次模拟输入和 B 键跳跃保护，Route33／桧皮镇使用原有合法方向列表，桐树林使用已验收的图块对。
- 当前主线在 `CollisionCheckOnLand` 的 `wd736.6` 跳跃路径跳过通常碰撞；专门增加精确 Gold **第二格落点**保护，阻止跳跃状态尚未释放时再次启动第三格移动。三处地图的27个有向跳点纳入专项来源核对，不放宽正常走墙，也不改关都／旧路线的移动队列。
- 两座桐树林门房回用成熟的 `JOHTO_GATE` 图块集、压缩 5x4 地图区块和 `$0d` 黑色边框。原 Gold `.runtime.blk` 保留作审计源，新增 `.mature.blk` 仅供实际门房运行；不覆盖 Gold 原始地图，也不添加构建产物 `.2bpp`。
- 本轮只作静态源码修复和候选交付，不自行编译 ROM，不声称手机已解决多走一格／穿树冻结；必须验证持方向键、B、自行车及跳崖后立即转向，且查新 MAP ROM0 余量≥64B。
- 补丁以用户之前的 `.272` 候选为增量、确认的干净 Git `b4148ccb` 为累计全量，二者互斥；保留用户已修正的 `jp`，`TEST-231` 不变。

## FIX-5.62.272｜ROM0 空间治理（开发候选）

在保留 `.271` 跳崖／碰撞修复的前提下，迁移城都南线陆地碰撞派发至 Bank `$4F`。ROM0 短网关25B（旧124B），源码估算释放99B；这是静态预算而非链接证明。用户本机需重新执行 Red/Blue 构建，并检查新 MAP ROM0≥64B，重点回归33号路、桧皮镇、桐树林、34号路、满金市移动／跳崖，以及旧门房与关都。

## FIX-5.62.271｜南线成熟分支移动／边框回归修复（开发候选）

- 以用户 FIX-5.62.270 的实际 Worktree 为增量基线，参考 NPC-5.62.243 的 ILEX-217、Gold 边框与碰撞掩码。桧皮镇地图边框恢复 `$05`；满金市恢复 `$35`，不以 `$00` 代替未连接区域的外围填充。
- 桐树林保持 ILEX-217 的共享跳崖图块／两次输入，不改跳跃方向和步数；只恢复 `home/overworld.asm` 中跳崖期间禁止 B 键跑步加速的原生保护。
- 比对 Gold 角色阵列与成熟分支碰撞掩码，新增 `JohtoSouthMatureDoorFence`：保留 Gold 源角色阵列不变，仅封闭尚未开放的26处室内门槛；森林北 DOOR 与南部两格地毯只允许成熟版规定的方向。已开放的桧皮镇南门房两格保持原有 Warp 合同。未开放地图连接和关都行为不扩大放行。
- 新增成熟分支差异审计与故障注入，并接入主迁移审计；使用 PNG 源文件，不提交 `.2bpp`，保留用户已编译修正的 `jp nz,.noCollision`。
- `.270` 附带 MAP 的 ROM0 仅剩26B，低于要求的64B；本轮引入的小型跳跃保护占用 ROM0，**静态检查不代表可安全链接**。未编译 ROM、不提交 Git。用户必须使用新编译 MAP 核实容量，并用手机验证桐树林起跳/着地、按 B、桧皮镇边界、满金市上下滚动、未开放房门。

## FIX-5.62.270｜ROM0 屋顶调用容量修复（待本机链接验收）

- 用户本机 `.269` 链接失败：`Unable to place "Home Copy Data" (ROM0 section) anywhere`。根因是 `.269` 在几乎满的 ROM0 新加两次 `callba`（每次6字节、合计12字节），造成独立9字节 `Home Copy Data` 段无法放置；不是 `Home Copy Data` 自身被写坏。
- `.270` 在 ROMX Bank `$4F` 复用已存在的 `ApplySnowTilesetGfxPatch` 和 `InitMapSprites` 两处6B跨 Bank 调用：保留雪天和精灵处理、完整地图加载和无缝切换的屋顶更新，ROM0 比 `.269` 节省12字节。不挪动会改变 ROM Bank 的 `LoadTileBlockMap` 或 CopyData。
- `johto_rom0_roof_preflight_270.py` 已加故障注入与迁移总审计；不增生成 `.2bpp`，保持 PNG 源图、原有 `jp nz,.noCollision`、所有场地技能、Warp 和 `TEST-231` 不变。
- 只读静态检查不等于成功链接；`.269` 的失败版本新 MAP 尚未提供。用户应重新编译并检查 ROM0 MAP 至少64字节安全余量；未实机验收前交一个 ZIP 内两份互斥增量／全量补丁，不制作正式提交日志。见 `docs/JOHTO_ROM0_ROOF_BUDGET_270.md`。

## FIX-5.62.269｜南线视觉、森林跳崖与33号路接缝修复（开发候选）

- 以 `MAP-5.62.268` 六图运行版本为增量基线，以 `FIX-5.62.267` 干净 HEAD `b4148ccb783bdf734d621d0b8e8419f24ffe72da` 为累计全量基线；**只选两份互斥补丁之一**，不要叠加旧 `.268` 资源／几何阶段包。
- Route33 → 桧皮镇：固定 `x=0, y=14/15` 的 Gold 西向接缝，最先经过边界白名单后再由 `JohtoRoute33StepPolicy` 显式放行，避免 `dec x` 的 `$FF` 下溢造成空气墙。其他未开放边缘继续封闭。
- 桐树林：恢复成熟参考 `ILEX-5.62.217` 已验收 PNG（含3个克隆图块）、46块 `.bst`、6个指定跳崖图块替换位置及 `JohtoIlexForestLedgeTiles → .checkPairs → .foundMatch` 通用跳跃路径。Gold 原始 `.gold.blk` 永不改动；运行时只允许6个既定克隆差异。Cut 清树仅替换 `$0F → $2D`，保留相邻 Headbutt，森林使用独立 Gold collision 和 CAVE 背景／夜间 OBJ 调色板。
- 屋顶：依据 Gold 原图 24×24 PNG、`roofs.pal` 的 RGB5 以及成熟 `.216` 的地图组策略，按若叶、吉花、桔梗、桧皮、满金群组更换9个屋顶图块与第6号背景调色板。覆盖完整载图和无缝地图连接两条路径，不修改关都地图。PNG 是源文件，`.2bpp` 由 Makefile 生成，不得入 Git 补丁。
- 运行时代码保留已由用户本机修过的 `jp nz,.noCollision`，新增长距离条件分支也使用 `jp`，防止 RGBDS 的 `jr` 距离限制。
- 静态验证：Gold 克隆字节、MapSource/Surf/Cut/HOP 合同、颜色 PNG/RGB5 与两条屋顶执行路径、门房 Warp 和地图迁移均需通过。静态检测**不等于**成功编译 ROM、显存显示或者用户实机验收。禁止自行编译 ROM／执行 Git Commit、Push；TEST 继续为 `TEST-231`。
- 开发阶段只交一个 ZIP，内含从 `.268`→`.269` 的增量补丁和从 `.267` 干净 HEAD→`.269` 的累计全量补丁，二选一。实机验收后才按模式 A 生成正式清理三件套和中文提交日志。

## MAP-5.62.268｜城都南线六图批量运行接入（开发候选，待本机验收）

- 基线：用户最新干净 HEAD `b4148ccb783bdf734d621d0b8e8419f24ffe72da`、分支“常规功能备份”、正式版本 `FIX-5.62.267`；一份完整补丁直接覆盖从 `.267` 到 `.268` 的全部新增源码与资源，**不需要先安装曾交付的资源／几何中间包**。
- 新增六张活动地图：`AzaleaTown`（桧皮镇）、`IlexForestAzaleaGate`（南门房）、`IlexForest`（桐树林）、`Route34IlexForestGate`（北门房）、`Route34`（34号道路）、`GoldenrodCity`（满金市）。活动地图 15→21；与既有33号道路组成连续南线。按 Gold/成熟 NPC 分支核对图块源、区块、碰撞、地图接缝、15 条六图内部 Warp、来源方向、音乐、地点名称及骑车许可；原有北洞口及关都不变。
- 场地技能：新增三张图共342格 Surf 水域（桐树林32、34号路226、满金市84），加桐树林1棵 Cut 树及桐树林/桧皮镇的精确方向跳崖规则。城都21张活动地图合计水格1098、Cut树8、跳崖碰撞格116；一切以 Gold 静态参考审计为准，不代替 ROM 实测。
- 资源：仅跟踪 PNG 图形源以及 Gold `.blk`、`.bst`、碰撞/角色数据；`.2bpp` 由 Makefile 的 PNG 转换规则在本机构建时生成，**禁止放进 Git 补丁**。保留用户已编译修改过的 `jp`，不做 `jp→jr` 回退；TEST 版本 `TEST-231` 不变。
- 边界：通往仍未接入的建筑／房间、联合洞窟地下层、Route32/33 直连及剧情 NPC/遭遇仍封闭；本轮不擅自把全部 Gold Warp 开放，也不新增存档字段。
- 验证：含 Gold 来源的完整 Python 测试267项中266通过、1项因用户侧新 MAP 不在本 ZIP 而跳过、0失败；城都迁移237/237、Warp到达18/18、ASM标签2081文件、三张表长及南线空间 Surf／资源审计通过。**未运行 RGBDS 编译、链接、ROM、手机测试，不把开发候选写成实机验收通过。** 只有用户本机成功编译并跑通整条路线之后，才制作正式清理三件套／中文提交日志。
- 开发交付：单 ZIP 中仅两份互斥 `.patch`（`.267→.268` 增量、同一已确认干净 HEAD→`.268` 全量）。两份从同一干净基线生成，不能叠加。用户本地如已装旧 `.268` 中间包，必须先还原到 `.267`，不要直接叠加完整补丁。

## CLEAN-267｜联合洞窟与33号道路用户反馈收口（不改变游戏行为）

- 用户从手机实测反馈：联合洞窟南北口进出和朝向正常；从南口进入 Route33 已不再花屏；骑自行车与 Fly 可用。上述均为用户报告，不代表助手编译或逐项测试全部地图边界。
- 仍需单独确认用户提及但尚未描述完整的“出去的时候……”后续问题；不将本次清理扩大为新地图连接、剧情或未开放出口的验收。
- 本次清理只更新源码库文档及提交准备材料，不改 ROM 运行脚本、测试版号或保存格式。正式版本保持 `FIX-5.62.267`。
- 图形**只提交 PNG 源资源**：`gfx/tilesets/johto_modern.png` 由 Makefile 的 `%.2bpp: %.png` 自动生成 `johto_modern.2bpp` 供 `INCBIN` 使用；生成物符合现有 `.gitignore` 的 `*.2bpp` 忽略规则，不得为补齐累计补丁擅自纳入 Git。
- 用户实际工作区 `home/overworld.asm` 已将相关越界风险跳转 `jr nz,.noCollision` 改为 `jp nz,.noCollision` 并完成本机运行确认；清理阶段必须原样保留，不以旧窗口的 `jr` 覆盖。

## FIX-5.62.267｜33号道路图块集加载溢出修复（开发候选）

- 症状：联合洞窟南出口进入 Route33 后整屏花屏；并非 Gold 33号路 `.blk`、PNG 或落点写反。
- 根因：`engine/overworld/tileset_header.asm` 原先以8位移位/加法拼出 `tileset * 12`，`JOHTO_MODERN=32` 时中间进位丢失，实际 `$0080` 而非 `$0180`；读取到错误的 ROM Bank/图块指针。`color/loadpalettes.asm` 又以8位 `sla e`×3 求 `tileset * 8`，ID32 时 `$0000` 而非 `$0100`。**旧回归检查没有把新 Tileset ID 32 送过这两段运行时地址计算。**
- 修复：仅将两处索引改用16位 HL 算术，保留 `.266` 地图资源、Gold碰撞、双向 Warp 和 `.265` 朝向。无新 Bank、新 SRAM、无大范围图形替换。
- 防回归：新增 `tools/tileset_index_preflight_267.py`、`tools/tests/test_tileset_index_267.py`，检查 ID 0–32 及故障注入；注意该检查不模拟 ROM VRAM，不能代替手机验收。
- 交付：增量严格从 `.266` 实际开发候选生成，累计全量从 `.266` 原来声明的干净 HEAD `438046a6ae6a709b656b8f712eeeecefc6259dda` 生成，两份互斥；不编译 ROM、不提交 Git、不更新 `TEST-231`。须由用户本机编译并检查新 MAP／南北口和 Route33 显示。

## MAP-5.62.266｜联合洞窟南出口与33号道路（开发候选）

Gold Union Cave 1F 南 Warp `(17,31)` ↔ Route33 `(11,9)` 已按独立 `JOHTO_MODERN` 资源登记。Route33 采用原版 Gold 10x9 地图、完整现代图块与逐坐标碰撞，不扩大全局道路通行白名单；洞穴进入时保留方向，返回道路自动南移一格。Route33 西侧桧皮镇、32号路南北接壤、洞穴 B1F/B2F、人物与遭遇仍保持关闭。正式编译和手机验收待用户完成。

## FIX-5.62.265｜联合洞穴进洞朝向回归修复（待实机验收）

- 32号道路向北进入1F后，保留引擎现有 UP 朝向，不自动步进，不再强制设置 DOWN。
- 洞内仅在 `(17,3)` 玩家主动朝下碰撞时才出洞；回到32号道路后依旧自动南移一格。
- 保留 `.264` 的 `ExtraWarpCheck`／Carry／`wd736` 出洞前置修复；纠正原有静态审计对错误朝向的要求并增加负例。
- 未开放 Route33、B1F/B2F；不修改其他门房、骑车、Surf 或关都行为。开发补丁待用户本机编译及手机验收。

## FIX-5.62.264｜联合洞穴出洞前置检查漏登记（待实机复测）

用户 FIX-263 视频确认人物在 Union Cave 1F (17,3) 尝试出洞仍失败。根因不在 Gold 方向/落点，而是 `home/overworld.asm::ExtraWarpCheck` 先询问 ROMX `JohtoPilotGateExteriorCollisionAllowed`，该函数漏掉 Union Cave；因此永远不进入已正确登记的 `JohtoPilotGateCollisionExitAllowed`。本版仅在前置判定按洞穴稳定 ID 转交已存在的最终坐标/方向检查，避免复制两套规则；新增针对执行路径、Carry 交接及负向测试的审计。出洞应站 (17,3) 朝 DOWN 碰撞，洞内不自动下移；32号路回程仍自动至 (6,80)。不改地下楼梯/Route33。静态通过不表示本机已出洞；未自行编译 ROM。详见 `docs/JOHTO_UNION_CAVE_EXIT_PREFLIGHT_264.md`。

## FIX-263R｜工作区补丁兼容性修正（2026-10-30）

修复首次 `.263` 补丁应用失败的交付问题：用户实际 `FIX-5.62.262.patch` 是
从 `438046a6...` Git HEAD 导出的完整工作区差异，而此前增量取自本地
旧 `.262` 快照。两者仅在 `engine/johto_pilot_runtime.asm` 的31号路门房
分支有四条 `jr` / `jp` 指令差异，旧补丁因此在833行拒绝应用。
本次保留用户 `jp` 长跳转，仅修洞穴1F碰撞 Warp/到达步进和骑车。
补丁针对真实用户 `.262` 工作区重建；先撤销未完整应用的旧 `.263`，
再使用本包的增量。文件权限与原 Git HEAD 相符，绝不忽略补丁失败继续玩。

## FIX-5.62.263｜联合洞穴北口方向回归修复与自行车许可（待实机验收）

以已交付 `.262` 工程为增量基线，严格按 Gold 和 NPC-5.62.243 参考纠正 Union Cave 1F：
Gold 洞内 `(17,3)` 是 `WARP_CARPET_DOWN`，南侧 `(17,4)` 是墙，**不是 DOOR**。
进洞停在 `(17,3)`，不模拟一步撞墙；站在该格**朝下碰撞**才出洞。
出洞落到 Route32 `(6,79)` 后，仍向南自动一步至安全 `(6,80)`。
洞内 `JOHTO_UNION_CAVE` 图块集允许自行车（已对照旧分支），不改变普通房屋／门房权限。
B1F、B2F、通往 Route33 的南口继续未开放。新增 `johto_union_cave_portal_audit.py`
自动核对 Gold 碰撞、入洞无自动步、出洞 DOWN 碰撞、来回 Warp、骑车及失败注入。
测试只是静态检查；仍需用户编译 Red/Blue 并实机检验进出、碰壁、骑行与 Save/Continue。
详见 `docs/JOHTO_UNION_CAVE_PORTAL_BIKE_263.md`。

## FIX-5.62.262｜ROM0 空间保护：城都 Surf 分派外迁（待本机重新链接）

用户 `rgblink` 报 `Unable to place "Home Clear Sprites" (ROM0 section) anywhere`。
已对照交接包旧 NPC-5.62.243：旧分支 ROM0 余468字节、当前旧 MAP 只余31字节。
本批借鉴旧分支把城都地形判定迁到 ROMX 的方案，只把 `CollisionCheckOnWater`
里的逐图水域分派迁到现有 Bank `$48`，ROM0 保留单次远调用、关都和岸线判断。
碰撞表仍留 ROM0，没有移动 ClearSprites、中断、菜单或改存档。
新增 ROM0 源码预算审计与独立新 MAP 检查：
`python tools/johto_rom0_space_preflight.py --root . --require-fresh-map`。
旧 MAP 无法证明这轮已链接；必须由用户本机构建验收。
详见 `docs/JOHTO_ROM0_BUDGET_REFERENCE_262.md`。

## FIX-5.62.261｜联合洞穴音乐表空间 ASSERT 热修复（待本机编译）

修复 CAV-260 首次将 Union Cave 1F 纳入活动槽位时遗漏 `JohtoActiveGSCMusic` 第14项、导致 `engine/menu/options_menu.asm:1232` 汇编 ASSERT 失败的问题。Gold 原版 1F 使用 `MUSIC_UNION_CAVE`，对应本工程 `MUSIC_GBP_GSC_UNION_CAVE`。原有 ASSERT 保留；独立的 `johto_table_assert_preflight.py` 已合并进 `tools/` 并接入总迁移审计，无需再单独安装上一份工具 ZIP。测试版仍为 `TEST-231`；未自行编译 ROM，详见 `docs/JOHTO_TABLE_ASSERT_PREFLIGHT_261.md`。

## UNION-260｜联合洞穴1F首批可玩候选（待本机验证）

从用户最新完整 `MUS-5.62.259.zip` 接入 Route32 ⇄ Union Cave 1F 的唯一双向洞口，洞内使用独立图块、碰撞、64格 Gold 水域和方向限定的自动离门一步。B1F/B2F、Route33、NPC与遭遇仍关闭。正式开发标记 `CAV-5.62.260`，`TEST-231` 保持。静态审计不等于构建或手机验收；详情见 `docs/JOHTO_UNION_CAVE_1F_260.md`。

## MUS-5.62.259｜城都门房音乐、骑车与北侧道路正式验收

本版相对已提交 `FIX-5.62.256`，开放遗迹北门房与36号路的安全通路，按 Gold DOOR/地毯方向处理自动走一步，修正北门房地点栏为中立门房，并统一三座活动城都门房的进入侧音乐继承与 Gold GATE 骑车许可。用户报告本轮实机测试没有问题；本环境静态检查与设备验收分别记载。下一阶段预计接入联合洞穴1F，现有1F仅有 staged 地图块，不可直接当作已激活洞穴。

## MUS-259｜城都门房音乐继承＋Gold 骑车许可（待用户验收）

三座已激活城都 GATE 按真实入侧保持 RBY/GSC/RND 音乐与播放缓存，并补齐遗迹北门房骑车权限；不能骑车的 Gold INDOOR 门房不会被误放行。新增动态门房音乐／骑车静态审计和故障注入测试。详见 `docs/JOHTO_GATE_MUSIC_BIKE_259.md`。

## FIX-5.62.258｜北门房地点栏与全活动地图名称审计（开发待验）

- 修复北门房 `Route36RuinsOfAlphGate` 的 map-name sign 中立过渡判断：进门继承先前地区名称，不会弹出通用 `Johto`；离开门房进入 Route36 / RuinsOfAlphOutside 时正常显示真实地点。
- 新增 `tools/johto_map_name_sign_audit.py` 与被 Git 跟踪的 `tools/johto_map_name_sign_contracts.json`。按活动地图稳定 ID 全覆盖核对中立门房、地名弹窗、Town Map／Save/Continue 文本；漏登记新道路、漏登记门房或标签不一致会 FAIL。与迁移主审计集成，并加入故障注入测试。
- 仅源码及静态验证；不改北门房 Warp／自动行走、南门房、Field Moves 或存档布局。用户需重新编译并验证 ROM；本阶段不生成 Git 提交日志。

## ALPH-NORTH-001｜MAP-5.62.257 开发候选（待本机构建与实机测试）

- 以用户上传 `FIX-5.62.256.zip` 为唯一基线；已接入阿露福遗迹北门房（稳定 ID19，slot11）与36号路（稳定 ID16，slot12），当前13张活动地图。Gold 北门房 `DOOR` 面向上进入、向下地毯面向下进入，自动走一步仅限北门房顶端和遗迹北门真实 `DOOR` 落点。
- 保留遗迹南门房、32号路等已验收功能；36号路其他外边缘、自然公园门房、胡说树事件及未完成室内入口继续关闭。不复制旧参考分支跨 Bank 邻接或占位 NPC。
- Gold 图块精确映射、地图与 Warp 审计、方向安全测试通过；本阶段仍未编译 ROM，也无本机实测，故不制作正式 Git 提交日志。完整说明见 `docs/JOHTO_ALPH_NORTH_257_DEV.md`。

## FIX-256｜遗迹南侧通路与 Gold 方向跳崖（用户实机验收通过）

用户已反馈 FIX-5.62.256 实机测试通过：Select 不再误开 Start；遗迹跳崖恢复 Gold 坐标＋方向白名单，左／右复合转角按各自方向处理，并禁止 Gold `(9,30)` 向下落入墙体。阿露福遗迹南侧通路与横向门房也已由用户测试，未报告问题。助手未自行编译 ROM 或运行设备。

当前城都活动地图共 11 张：若叶镇、29/30/31/32 号道路、吉花市、桔梗市、向导家、31号路门房、32号路遗迹门房、阿露福遗迹外围。遗迹北门房和 Route36 仍未激活；下一阶段按 `docs/JOHTO_ALPH_NORTH_GATE_PLAN.md` 单独处理竖向门房的 DOOR 到达自动下行一步。

# Pokémon Red++ v3

> **本分支项目协作约定：**交付每轮补丁时，固定提供增量补丁、基于项目 ZIP 的全量补丁、包含两者的合集 ZIP，**并同时附上可直接使用的 Git 提交日志**。详细要求、基线确认及校验规则见 [PROJECT_DELIVERY_RULES.md](PROJECT_DELIVERY_RULES.md)。该要求跨新会话持续生效，Git Commit/Push 由项目所有者操作。

This is based on the [**Pokémon Red Disassembly**][pokered]

Red++ serves as an updated version of Pokémon Red.

It fixes a lot of bugs leftover from original Red and Blue, as well as adding new features.

# You can download IPS patch files [**here**](patches/). Apply them to a normal Red Version rom. Just apply whichever patch you want.

The source code builds two versions, a "Normal" version and a "Hard" version. The only difference is the level curve.
"pokered.gbc" is the Normal version, "pokeblue.gbc" is the Hard version. There is also the option to build either version with snowy graphics.

For a list of features, check out [**FEATURES.md**](FEATURES.md).

* To see a list of all Pokémon included, look [**here**](constants/pokemon_constants.asm).
* To see Pokémon skill sets and evolutions, look [**here**](data/evos_moves.asm).
* To see what the TMs/HMs teach, and where to find them, look [**here**](data/tms.asm).
* To see a list of Move Tutor moves, and where to find them, look [**here**](data/move_tutors.asm)
* To see Pokémon base stats, which TMs and which Move Tutors they learn, look [**here**](data/baseStats/).
* To see which Pokémon are found in the wild in each area, look [**here**](data/wildPokemon/).
* To see a list of Pokémon you can find via Headbutting trees, look [**here**](data/wildPokemon/tree_mons.asm).
* To see all the In-Game Trades and where they are found, look [**here**](data/trades.asm).



## Frequently Asked Questions

### Q: Are all Pokémon available?
A: Yes, all 208 Pokémon that are included in the game are available without needing to trade with another person.

### Q: How do you get Rock Smash?
A: A Move Tutor on Route 36 can teach Rock Smash to eligible Pokémon for ¥500. Face a cracked rock and press A to break it with a party Pokémon that knows Rock Smash. The old, unused Dive move slot has been repurposed, while TM08 remains Body Slam.

### Q: Where is the Move Deleter?
A: The house between Fuchsia City's Gym and Pokémon Center.

### Q: Where is the Move Relearner?
A: Same house as the Move Deleter.

### Q: Where do I find Shiny Pokémon?
A: The only "Event Shiny" for now is the Magikarp you buy in the Mt. Moon Pokécenter, but all other Pokémon have the same chance to be shiny as in [**Polished Crystal v2**][polished]. Also, breeding at the Daycare is slightly more likely, due to the Day Care Man's Ditto being shiny.

### Q: Is Fairy type in this?
A: Yes, Dark Steel and Fairy are all in, and type strengths/weaknesses match Gen 6.

### Q: Can I go to Johto?
A: This branch now includes a limited Johto pilot area. The current development source registers fifteen Johto pilot maps, including both Ruins of Alph gates, Route36, Union Cave 1F, and Route33. Underground cave floors, Azalea Town, the Route32/33 overworld seam, and other unfinished connections remain disabled. The cave candidate still requires a successful link and device verification.

### Q: Will you add so-and-so feature?
A: Maybe!


For help, questions, or to generally keep up with development, check out the [**Lunaverse Discord**][lunaverse].



## Setting up your own version

To set up the repository, see [**INSTALL.md**](INSTALL.md). This way you can build the latest dev version for yourself, or use it as a starting point for your own hack.
It is advisable to check the main Pokered repository as well for more info.

After setting up the repository, you'll want to download the current release of [**Polished Map**][polishedmap] by Rangi if you want to edit maps.



## See also

* [**Pokémon Polished Crystal**][polished] by Rangi.
* [**Pokémon RedStar/BlueStar**][redstarbluestar] by Rangi.
* [**Pokémon Orange**][orange] by Pia Carrot.



[polished]: http://github.com/rangi42/polishedcrystal
[polishedmap]: https://github.com/rangi42/polished-map
[redstarbluestar]: https://github.com/Rangi42/redstarbluestar
[orange]: https://github.com/PiaCarrot/pokeorange
[pokered]: https://github.com/pret/pokered
[lunaverse]: https://discord.gg/SQwkd7r
