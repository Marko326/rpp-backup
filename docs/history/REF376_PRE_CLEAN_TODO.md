> 历史档案：此文件保留 REF-376P 清理前的开发记录/长期待办。它不代表当前版本状态；当前状态以根目录 README.md、FEATURES.md、TODO.md 和 docs/CLEAN_REF376_FINAL_ACCEPTANCE.md 为准。

# REF-376P@ — 审计闭环与 MAP 版本证据（开发候选）

已收到用户 `rppred.zip` 的 REF-376O Red MAP 及 RPP 版本说明：ROM0 110 B（N 29 B，释放81 B，超过64 B安全线46 B），Bank $30 7124 B，HOME GetMonHeader $152C，GetMonHeaderBanked376O $30:$5455。O MAP 是历史实测证据，不能作为 P 的新链接证明。P 只更新等长版本字符串、审计/测试和文档，不改游戏行为、地图、事件、WRAM/SRAM，不增加 ROM0 指令长度。补齐楼层后缀完整控制流（包括 Mansion/Seafoam 地下层省空格特例），严格 MAP 门禁新增 Red MAP 版本说明与源码 db 版本一致性；可选用户构建时记录的源码输入/MAP SHA256 用于同版本复核。P 未编译，O/P 实际手机完整工作区、P 新 MAP/版本说明、完整编译日志、Blue/TEST 构建和统一实机验收仍缺。B 键冲浪加速保留 TODO；城都战斗返回待系统接入。详见 `docs/REF376P_AUDIT_EVIDENCE.md`。

- [x] AUD-376O-001：地下层前缀条件、楼层十位数渲染的完整指令审计和负向测试。
- [x] AUD-376O-002：名称空格和长地名地下层例外独立故障注入。
- [x] AUD-376O-003：真实 O MAP 容量复核，严格检查 RPP Red MAP 版本记录和实际 db 字符串；可选构建指纹复核。
- [ ] P 用户编译 Red 后取得同版本 MAP/版本说明/编译日志；严格验证 ≥64 B；Blue/TEST 按项目要求核验。
- [ ] M/N/O/P 统一手机验收：四入口、同层/跨层、Dig/Rope、怪力、Bike、Flash、Save/Continue、基础资料读取；城都战斗返回延后。
- [ ] SURF-SPEED-01 按 B 加速冲浪（独立开发，不混入收尾）。

# REF-376O@ — 审查整改与 ROM0 安全余量候选

实际 REF-376N Worktree 与 Red MAP 已收到：ROM0 29 B，Bank $30 7209 B；保留手机端七处 JR→JP，实际导出重建基线。补强地点牌两个楼层保存分支、静默初始化、取消旧牌和后缀渲染审计，地点牌 ASM 不变。将 `GetMonHeader` 已选 Bank 的原主体迁入 BaseStats 同 Bank $30，HOME 入口及寄存器/Bank 恢复保持，预计释放 ROM0 78–81 B（P 已收到实际 O MAP：释放81 B，余110 B）。N Red MAP 已取得；O 新 Red MAP 已在 P 收到（ROM0 110 B）；编译日志、Red ROM、Blue/TEST 构建证据、两子洞明确原版楼层与统一手机验收仍缺。Connecting Cave=B1F、Lugia Chamber=B2F 是拓扑推定。事件类、WRAM/SRAM、SURF-SPEED-01 待办不变。详见 `docs/REF376O_AUDIT_AND_ROM0_RELIEF.md`。

- [x] AUD-376N-001 双保存分支及独立负向测试；002 同步实际 N MAP/工作区；004 楼层推定说明。
- [x] AUD-376N-003 ROM0 释放候选源码与严格 MAP 门禁（不等于已达余量）。
- [x] O Red MAP 已取得并核对 ROM0 110 B、$30 decoder（P 复审）。
- [ ] O 完整编译日志及 Blue/TEST 证据未取得；P 须新编译并提供同版本 MAP。
- [ ] 统一 M/N/O 手机验收及既有基础数据读取回归；战斗返回待系统接入；不提前清理。
- [ ] SURF-SPEED-01 按 B 加速冲浪，独立开发。

# REF-376N@ — 漩涡列岛八图楼层牌完整化（开发候选）

四个 Route41 岛口显示 Whirl Islands 1F，连接洞穴与 B1F 显示 B1F，B2F 与 Lugia chamber 显示 B2F。后两张未明确命名楼层的子图依据 Gold 洞口/地毯互通推定同层（非原版明文）。复用既有名称指针+楼层身份比较及单行居中格式，跨层重显、同层不重复；Town Map/Save/Continue 地标仍为 Whirl Islands。82 活动图明确地名策略，69 named 全部显式 floor_tag，13 neutral 保留；原有多层洞穴防回归。ROM0/ROMX 指令长度、WRAM/SRAM、地图、事件不变。N 当时缺少手机当前完整 Worktree/新 MAP（O 已收到实际 N 导出）；两张子洞明确楼层依据和实机验收仍缺；不自行编译、清理、提交。详见 `docs/REF376N_WHIRL_ALL_FLOOR_SIGNS.md`。

- [x] 376N 八张地图楼层身份及现行地名审计。
- [ ] 376M/N 一起手机验收：四入口 1F、跨层新牌、同层不重复、Flash、Dig/Rope、怪力、自行车及菜单/存读档。
- [x] N 成功 Red MAP/实际工作区 ZIP 已于 O 整改收到。
- [ ] 两子洞明确楼层资料（如有）；O MAP 已于 P 收到；战斗返回仍待验证。
- [ ] SURF-SPEED-01 保留独立 TODO，不在本轮实施。

# REF-376M@ — 漩涡列岛洞穴共用功能补齐（开发候选）

用户已实测 376L 清单除战斗返回外各项；当前无城都战斗系统，战斗返回待接入后验证，整轮统一验收而非正式收口。八图 Dig／Escape Rope 记录四个 Route41 实际外口并跨楼层/存档保留，旧档无有效来源须出洞再进入；回程分别为 (12,18)/(36,20)/(12,38)/(36,46) FLOOR。复用既有 D845 5 个未引用位，不增加存档布局或剧情事件。补入 Gold B1F (23,26) 唯一 Strength 石头，推石碰撞共用擂钵山实际目标格与 sprite gate，Bank $03 分派搬至 floating ROMX；B1F/B2F 地点牌采用标准 basement 后缀。原图、34方向 Warp、376L 瀑布/洞口修复保留；无 NPC、道具、剧情、遇敌；SURF-SPEED-01 保留。源码测试通过不等于 ROM/MAP/实机。详见 `docs/REF376M_WHIRL_CAVE_FIELD_COMPLETION.md`。

- [x] 376L 用户实测：洞口步出、楼梯/地毯、B2F 瀑布、菜单及重新进图、擂钵山回归、无外围图块污染；战斗返回暂未测试。
- [x] 376M 源码：Dig/Rope、B1F Strength、B1F/B2F 楼层牌；待统一设备验收。
- [ ] 战斗返回、钓鱼/野生遇敌仅在今后相关系统接入时处理；不纳入当前非事件验收。
- [ ] SURF-SPEED-01 按 B 加速冲浪，独立待办。
- [ ] 用户新 MAP 和统一签收后才正式清理。

# REF-376L@ — 漩涡列岛洞口自动步出与 B2F 瀑布动画修复候选

本轮重新审计八张 Whirl Islands Gold 地图的 17 对双向 Warp（34 个方向）。按目的地碰撞角色分类：CAVE 洞口到达模拟一次 DOWN；LADDER 和 WARP_CARPET_DOWN 保持原地，地毯仍由玩家主动按 DOWN 触发。补齐 B1F (17,21) 与 B2F (7,25) 两个 CAVE 到达步出；Route41 四个洞口原有步出保留。B2F `$40` 瀑布缓冲动画仍使用 Gold 原版 tileframe，VBlank 调用提前到移动图块写入之前，安全窗口放宽至 LY<`$98`，保留 LCD mode 1、VBK0 与地图加载保护。未改原始 `.blk`、梯子、浮标、事件、WRAM/SRAM 布局。源码门禁和静态测试不等于 ROM/手机验收；需要新编译 MAP 与 B2F 连续录像确认。按用户要求不改事件；SURF-SPEED-01 按 B 加速冲浪仍留在 TODO。详见 `docs/REF376L_WHIRL_CAVE_MOUTH_AND_WATERFALL_VBLANK.md`。

# REF-376K@ — 漩涡列岛八图物理移植候选

洛奇亚洞穴（ID59、slot81）接入 Gold 1.01 物理地图、112 WATER、$0F 边框；B2F #3 踩入洞口至洞穴 #1，原地站立到达，洞穴 (9,13) 向下地毯回 B2F #3。八张漩涡列岛地图全部登记，82 活动图／248 方向 Warp，原版含 Route41 的 34 条方向 Warp（17 对）全部接通。跨层 Flash、Surf、地点牌、音乐、存读档地名保留，洛奇亚、银色羽毛、NPC、道具、遇敌及剧情不移植。静态有向模型有 Surf（有或无 Waterfall）1082 可达格、无 Surf 650 可达格，均可返回外口。ROM0 指令长度不增加，自行车范围判断在 ROMX $2A 由 35 B 缩为 9 B；WRAM/SRAM 布局不变。Dig/Rope 多入口回程与 SURF-SPEED-01 仍是独立 TODO。尚未获得最新手机 MAP、未自行编译或实机验收，等待用户签收后再正式清理。详见 `docs/REF376K_WHIRL_COMPLETE_PHYSICAL.md`。

# REF-376J@ — 漩涡列岛 B2F 与瀑布阶段候选

B2F（ID58、slot80）接入原版地形、156 WATER、24 WATERFALL、$2E 边框及三对内部梯子，81活动登记图／246方向 Warp。复用擂钵山 Waterfall 上升、自然下冲与 VBlank 安全瀑布动画；Gold 原版编号不变，洛奇亚洞穴仍封。东北岛余两处右跳在 Surf 可用（徽章许可且队伍有 Surf）时恢复，避免无 Surf 的单向卡死。静态有向模型有 Surf 时可达1017格、无 Surf 时650格，均能返回外口；无需 Waterfall 即存在回程。保留 Flash 跨层、地图名称和原始资源，事件类不改。ROM0 指令字节不增加，WRAM/SRAM 布局不变；最新手机 MAP 未提供，未编译或实机验收。Dig/Rope 与 SURF-SPEED-01 保留待办。详见 `docs/REF376J_WHIRL_B2F_STAGE.md`。

# REF-376I@ — 漩涡列岛 B1F／连接洞穴阶段候选

登记 B1F（ID57）及连接洞穴（ID55），80 活动登记图／240 方向 Warp；内部梯子及 B1F 跳崖接入，NE 恢复六处右跳。因下层回程依赖未开放 B2F，保留 NE (12,8)、(12,9) 两处右跳及通向 B2F 的三条梯子封闭；连接洞穴虽已登记，普通路线仍不可达，B1F 也仅部分可探索。模型验证可达区域均可返回四外口之一；未实机验收。内部换图保留 Flash 状态，不增加 ROM0 指令字节或 WRAM/SRAM 布局；事件类不改，Dig/Rope 与 SURF-SPEED-01 仍待办。详见 `docs/REF376I_WHIRL_B1F_RETURN_STAGE.md`。

# REF-376H@ — 漩涡列岛四外口与潮旋文字统一（开发候选）

潮旋有资格时直接询问 `Want to use / Whirlpool?`，成功使用 `Whirlpool!`，无资格提示使用项目 `#mon` 风格，菜单失败提示分两行。已接入 NE/SW/SE 三张 Gold 原版地图（ID53/54/56；slot75–77）及三个 Route41 双向入口，共78活动地图、222方向 Warp。所有内部梯子暂闭；NE 的8处 HOP_RIGHT 暂封（B1F 未接入，防止单向跳跃困住玩家）。SW/SE 各40格原版水域接入 Surf；SE 边框 $0F 保持原版。地点牌、Flash、音乐、自行车及存读档地点名称沿用同家族机制。无剧情/道具/NPC/遭遇等事件；Dig/Rope 和 SURF-SPEED-01 仍待开发。ROM0 新增4字节、WRAM/SRAM 布局不变；最新手机 MAP 未提供，未编译、未实机验收。详见 `docs/REF376H_WHIRL_SURFACE_AND_TEXT_DEV.md`。

# REF-376G@ — 漩涡列岛西北岛 R2 候选

已接入 Gold NW（ID52、slot74、5×9 block）与 Route41 双向 Warp；75 活动图、216 方向 Warp。其他七岛及 NW 三个梯子继续封闭。自动/手动 Flash、暗洞配色、地点牌、存读档名称及有限边界接入；Dig/逃脱绳待多入口回程设计，SURF-SPEED-01 仍为待办。无事件、无新增 SRAM/WRAM；EnterMap 站立出口重装增加 ROM0 4 字节，最新 MAP 未提供，未编译或设备验收。详见 `docs/REF376G_WHIRL_NW_RUNTIME.md`。

# REF-376F — 漩涡列岛物理资源预备（游戏仍 REF-376E@）

- [x] 冻结 Gold 1.01 八张地图 ID52–59 的原版地块、逐格碰撞、各自边框与 34 条方向 Warp（含 Route41 四个入口，17 对）；尚未激活，不增加事件。
- [ ] **SURF-SPEED-01：冲浪按住 B 加速**（用户要求新增 TODO，未实施）：仅正常自主冲浪时按 B 加速，松开恢复原速；未来核对关东/城都、三种坐骑、转向与上/下岸、跨地图、钓鱼、潮旋强制旋转、攀瀑、脚本移动及菜单返回。特殊强制移动时不擅自改变 Gold 演出帧速；不修改存档。具体速度和区域限制待实施时确认。
- [ ] 下一批按固定 ID 与实际可回程路径先接 NW 的 Route41 双向外口；其余未注册梯子和出口保持封闭，逐图开发。Flash/照明家族、Gold 暗洞配色、Surf、Dig/Rope、地点牌、碰撞及 Bank 预算均需逐层验证。
- [ ] 376E 潮旋实机与 MAP 尚无新证据；不因用户要求继续而标记全部验收。详见 `docs/REF376F_WHIRL_ISLANDS_PHYSICAL_STAGE.md`。

# REF-376E@ — Gold 潮旋踩入强制旋转

Route41 四处 $07 漩涡允许冲浪进入，真实步结束后执行 Gold 16 帧原地旋转／8 帧反向旋转退回／16 帧原地旋转及最终朝向；复用正常坐标、滚屏和 VRAM 条带更新。$36 已消除地块正常通行，浮标不变。保留376D消障与海水、接缝、存档，不新增事件或岛屿 Warp。无新 WRAM/BANK0 指令，未编译或实机验收。详见 `docs/REF376E_WHIRLPOOL_FORCED_MOVEMENT.md`。

- [ ] 编译 Red 并提供新 MAP；实机测试四处漩涡南北进入、东西阻挡、旋转退回、消除后普通通过、长按及 START/A 抑制，复测376D双入口、水纹和接缝。

# REF-376D@ — 当前开发候选

- [x] 统一潮旋入口、地图文字、消障音效及画面提交顺序；海路三图 Gold 水纹及调色板动画。
- [ ] 用户编译 Red，提供新 MAP；分别录像验证队伍菜单和 A 键独立场景、No、无资格提示、水纹/潮旋、菜单/战斗/换图调色、九条接缝、其他场地技能。
- [ ] 不新增事件；未验收不正式收口或开发漩涡列岛。详见 `docs/REF376D_WHIRLPOOL_SHARED_PERFORMANCE.md`。

# REF-376C@ — 当前开发候选

- [x] 修正 $2C 名称段容量冲突，增加历史 MAP 局部预算与 Bank ABI 门禁。
- [ ] 用户重新编译 Red、检查新 MAP、验证招式名称及 376B 潮旋／接缝；未验收不清理。 详见 `docs/REF376C_MOVE_NAMES_BANK_RELOCATION.md`。

# REF-376B@ — 当前开发候选

- [x] 潮旋四帧动画、九条连接预览、52 方向及 74 图审计接入。
- [ ] 手机复测潮旋循环/消除/重载、原有水纹/瀑布、菜单/战斗、海路与其余六方向接缝。实际 ROM/MAP/BANK 容量待用户编译。
- [ ] 事件类一律不开发。11 条历史裁剪和专用 atlas 重映射保留复核范围；通过设备验收后再收口。详见 `docs/REF376B_WHIRLPOOL_VISUAL_SEAMS.md`。

# REF-376A@ — WHIRL-01 开发候选

- [x] Route41 四处原版潮旋的 A 键／队伍菜单资格、$07→$36 活动地块消除及精确碰撞源码接入。
- [ ] 用户编译 Red/Blue/TEST 并手机验收四处潮旋、No、无招式、非 Surf、浮标、地图重载及队伍菜单返回；未通过前不得收口。
- [ ] 后续只开发非事件类地图与场地技能；不开发 NPC、剧情、道具、训练师、野生遇敌或 HM 获得事件。漩涡列岛洞口仍关闭。

## REF-376L@ 当前修复候选／签收前检查
- [x] 34 个 Gold Warp 方向按目的地角色审计；两个 CAVE 到达点 B1F (17,21)、B2F (7,25) 自动模拟 DOWN；真实 LADDER 与 DOWN carpet 不擅自自动移动。
- [x] B2F Gold `$40` 瀑布动画调用提前，保留 VBlank mode1、VBK0、地图加载保护，安全窗口放宽至 LY<`$98`。
- [ ] 用户重新编译并提供 MAP；手机检查所有洞口进出、B1F 自动步出后的 HOP_DOWN、B2F 瀑布连续动画与地图重载后动画恢复。未验收不签收、不正式清理。
- [ ] **SURF-SPEED-01：按住 B 加速冲浪**继续保留独立待办，本轮未实现。

## CLEAN REF-375@｜暗洞 Flash 自动询问（正式提交准备）
- [x] 关东 Rock Tunnel 两层需 Boulder Badge 与队伍 Flash；城都 Dark Cave 两图及 Mt. Mortar 四层只需队伍 Flash；同一家族单次访问只问一次，非目标地图清除访问状态。
- [x] Yes 使用第一只会 Flash 的成员昵称、Gold SFX、白光峰值地点牌交接；No 保持黑暗并直接交接；保留手动 Flash 徽章、标准关闭栈、CGB UI palette7 和 WRAM `$CC95` 地址。
- [x] 统一正式版本及现行工具门禁；不引入 375T 临时测试夹具。
- [ ] 用户本轮选择不做设备验证；ROM/MAP/BANK0、CGB/DMG、全部入口、同洞切层、SAVE/CONTINUE、Warp Pad 和手动 Flash 实际运行仍未验证。Gold NPC、道具、事件与 HM07 为独立后续任务。
- 审查证据、未覆盖风险及命令见 `docs/CLEAN_REF375_AUTO_FLASH_FINAL_REVIEW.md`。

## REF-374 审计工具修复候选（未提交）
- 对导出显示的 116 条工具反向 Worktree 差异执行恢复验证；修正正式 `REF-374@` 统一审计入口。
- 保留阶段冻结审计作显式历史检查，不将 Waterfall 尚未开放或 70 图要求当作现行合同。
- 与 Gold 1.01 的额外资源对照、ROM/BANK 与实机验证仍未执行；进暗洞自动 Flash 仍是后续独立任务。
- 详见 `docs/REF374_CURRENT_AUDIT_GATE_REPAIR_DEV.md`。
## CLEAN REF-374@｜擂钵山 R2 及配套 Field Moves 收口清单
- [x] REF-375M@ 开发候选统一为正式 `REF-374@`；游戏运行 ASM/资源相对 375M 保持不变（仅版本标签更换），包含四层原版地图、Warp、楼梯、手动 Flash、Gold 动态 Waterfall、双入口菜单、地标修复。
- [x] 当前 Waterfall 成功文本：动态宝可梦名 + `used Waterfall!`；已获得用户截图反馈。用户此前 375K 动画视频未见旧大片图像缺损。
- [x] 当前 R2 没有另一个已被证实的功能阻塞项。全仓历史审计失败与 ROM/手机未验证范围已如实记载在 `docs/CLEAN_REF374_MT_MORTAR_FINAL_ACCEPTANCE.md`，不以其充当已确认的新故障。
- [ ] **后续独立功能：自动 Flash**，按用户新的关都/城都条件，并在地点牌之前完成自动照明；不作为本轮收口阻塞。
- [ ] **后续原版事件层**：道具、隐藏物品、Kiyo NPC、剧情/野怪和 HM07 获得流程；不属于本轮 R2。
- [ ] **继续保留的验证边界**：最新四目标 ROM/MAP/BANK0、旧 SAV、跨层往返/自然下流及全部设备组合尚无完整报告；不等于发现功能缺陷。

---

## 以下为开发候选历史记录（保留供追溯，不代表当前未完成任务）

## REF-375M@｜Waterfall 成功提示大小写微调（开发候选）
- [x] 仅将共享 `UsedWaterfallTxt` 中的 `WATERFALL!` 调整为 `Waterfall!`；A 键和 Party 共用这条文本，宝可梦名字继续使用 `TX_RAM wcd6d` 动态获取，不写死 Seaking。
- [x] `Want to use Waterfall?`、环境描述、失败消息及 Field Move 运行逻辑、菜单恢复、VBlank 动画保持原样。
- [ ] 仅完成源码/文本检查和补丁重建验证；ROM/BANK/模拟器实测仍由用户验收。没有 Git Commit/Push。

## REF-375L@｜擂钵山四层 Gold 地标索引修正（开发候选）
- [x] 将四张擂钵山地图的活动 Profile 地标从 Route42(32) 修正为 Mt.Mortar(33)；与之保持一致的 Town Map 槽位索引及名称／坐标 (Y=60,X=92) 同步修正。原 Route42 ID36 的索引／名称／坐标保持不变。
- [x] SAVE 与 CONTINUE 的现有 `GetCurrentMapNameForSaveScreen` 继续直接读取 Profile；不修改显示函数，不改地图内部独立楼层地点牌。
- [x] 同步地点牌审计合同中四层的 Town Map 名称并撤销旧 Route42 例外；增加各表一致性和错误注入测试，保留 375K Waterfall/Flash/Surf、楼梯、Warp、音乐和 BANK0 代码原样。
- [ ] ROM/MAP/BANK 及手机 SAVE、CONTINUE、Town Map 的实际地点显示仍需验证。自动 Flash、历史旧审计和 Gold 原版 NPC／道具事件不在本轮修改范围。
- 详细说明：`docs/REF375L_MT_MORTAR_LANDMARK_DEV.md`。

## REF-375K｜Gold 动态瀑布 VRAM 访问防护（源码候选，待 ROM/设备验收）
- 用户截图 `72731.png` 反馈：375J 的瀑布区域大片退化为黑底稀疏点线，比 375H 的纹理跳变更严重。375J 禁止视为通过手机验收。
- 已查源码高危点：Red++ VBlank hook 在地图/图块/精灵图形传输之后、无 `rLY/rSTAT/rVBK` 守卫就读取 16 字节 `$9400`，可能在 mode3 读入不可用数据；之后错误写回 `$40` 破坏瀑布图案。**暂属有依据的潜在根因，非设备确认的唯一根因**。
- 375K 仅在早段 VBlank / LCD mode1 / VRAM Bank0 推进整个 Gold 19 槽动画；读取图块时 XOR 必须是本地 Gold `$40` 原素材的 `$66`，否则重试阶段 8，禁止把疑似错误的缓冲写回。普通水面 `$14`、Party/A 键攀瀑和地图碰撞不改；375I 的停动画修复不复活。
- 还未构建 ROM、未测设备 VBlank 时序，安全守卫可能引起重载帧的动画跳帧；真实回归和调试 RAM dump 需求见 `docs/REF375K_MT_MORTAR_VRAM_VBLANK_GUARD_DEV.md`。

## REF-375J@｜复原 Gold 1.01 的动态瀑布图块（开发候选）

- [x] **撤销 375I 的静止瀑布**：本地 Gold 1.01 原版 `$40` 的 19 槽 `Read → Scroll ×3 → Write` 已直接核对；在 WRAM2 16 字节缓冲区旋转图块后一次性更新 VRAM，不再以每 8 帧直接改写屏幕图块的办法模拟。
- [x] START/Party 的 `RestoreScreenTilesAndReloadTilePatterns` 后通过既有图块加载钩子重置未完成的瀑布动画，避免旧缓冲图案覆写新图案；保留 375H 已稳定的 Field Move 退出机制。
- [x] 保留普通水面 `$14` 动画和 Gold 原始瀑布地形、其他地图逻辑；不修改 BANK0／自动 Flash。
- [ ] ROM/BANK/MAP 与手机体验尚未验收：固定位置连续 A 对话、Party 使用、地图退出/重进、菜单重载和瀑布动态连贯性。先备份 SAV。
- 详见 `docs/REF375J_GOLD_BUFFERED_WATERFALL_DEV.md`。

## REF-375I@｜瀑布轮廓保持原图，Party Field Move 退出复核（开发候选）

- [x] 375H 视频 24–29 秒复核：A 键对话后可见瀑布图案相位改变，START→Pokémon 返回可复原；源码 VBlank 每 8 帧滚动 `$40` 瀑布图块的 2bpp 八行，Party `ReloadMapData` 恢复原始 Gold 图案。此处是视觉 glyph 层面，不是地图地形、Warp 或 SAV 改写。
- [x] 375H Party Waterfall 再与 Surf/Strength/Flash 核对：成功后同样白屏遮蔽，复用 START `.goBackToMap` 和尾跳 `jp CloseTextDisplay`；未改稳定菜单路线。
- [x] 为保持 Gold 瀑布轮廓，本轮停止 `$40` 原地滚行动画，保留 `$14` 水面 16 帧动画及原 VBlank 防护。这是暂时牺牲瀑布主体的行滚动，**不等于已做正宗 Gold 瀑布多帧动画**。
- [ ] 手机与原 ROM/MAP 待验收：连续 A 对话、取消、Party 使用、自然下流、普通水波及进入/退出菜单；请用备份 SAV。自动 Flash 不在本轮范围。
- 详见 `docs/REF375I_WATERFALL_GLYPH_OUTLINE_DEV.md`。

## REF-375H@｜Party Waterfall 画面恢复补漏（开发候选，待手机验收）

- [x] 按真实源码逐项比较 `.surf`、`.strength`、`.flash` 和 `.waterfall`：375G 的 Waterfall 成功返回缺少 `call GBPalWhiteOutWithDelay3`，使 `.goBackToMap` 的图块／精灵／调色板恢复有可能在可见画面上执行；已补回共用白屏遮蔽与 3 帧等待。ROMX 栈修复和 START `jp CloseTextDisplay` 不变。
- [x] 原版擂钵山 1F Outside Gold 48 格 WATERFALL（x16..23/y18..23）以及上下 WATER 格、地图 `.gold.blk`、角色格二进制字节不变。录像中波纹与斜向水流的区别受画面滚动及地形边界影响，单凭不同时刻截图不能证实同一世界坐标图块被永久改写。
- [x] 另核对现有 `color/vblank.asm`：$40 瀑布纹理每 8 帧纵向滚动，$14 普通水纹每 16 帧横向滚动，菜单期间暂停；地图重载会重新载入图案，动画恢复时相位可能突变。暂不修改 VBlank 动画，以免将预期水流动态错当地图损坏。
- [ ] **需要真机同一坐标截图复验**：从固定地图坐标、水格连续两次 Party 攀瀑，分别在地图原地截图、重开菜单、离洞重进，观察水纹或瀑布边缘是否持续变化；这次遮蔽修复仅能直接解释短时花屏/闪屏，尚不能断定水流纹理异常已经根治。
- [ ] 原有 `$CD3A` Waterfall/Pokedex scratch 别名、ROM/MAP/BANK 以及手机实际运行继续未验收。未编译 ROM、未 Git Commit/Push；自动 Flash 不在本轮修改。
- 详见 `docs/REF375H_WATERFALL_PARTY_VISUAL_RESTORE_DEV.md`。

## REF-375G@｜Party Waterfall 死机修复（开发候选，待手机验收）

- [x] 375F 的 ROMX Helper 用 `call CloseTextDisplay`，但 `CloseTextDisplayAfterWindowHide` 会 `pop af` 恢复 START 保存的 ROM Bank，然后尾跳 `UpdateSprites`。多出来的 CALL 返回地址破坏栈与 Bank，匹配用户 375F 视频的退出后卡死。
- [x] 375G 保留 ROMX 辅助例程仅做资格、文本、音效、armed 状态；在 Bank $04 成功分支直接落入与 Surf/Strength/Flash 共用的 `.goBackToMap`（末尾 `jp CloseTextDisplay`），失败留在 Party；未增加 Bank $04 字节。
- [x] 旧 375D/E/F 静态检查曾把危险 `call CloseTextDisplay` 当正确模式，已修订并添加故障注入，防止同类栈错位再次通过检查。
- [ ] 手机实测必须覆盖 Party 成功攀瀑、停止、取消/非法位置、原 375E 异常城镇跳转，以及其他 Field Moves；ROM 构建、BANK余量、WRAM别名 `$CD3A` 生命周期及真实 Warp RAM 记录未验收。请使用 SAV 副本。
- [ ] 自动 Flash 仍单独排期，本轮不接入。详见 `docs/REF375G_WATERFALL_PARTY_STACK_RETURN_DEV.md`。

## REF-375F@｜Party Waterfall 路径收敛（开发候选，尚未手机验收）

- [x] Party 不再重复执行 A 键专用 `Text2_EnterTheText`；失败保持 Party，成功由 ROMX 单一辅助例程恢复图形与关闭 START 文本，恢复后才启动 Waterfall 强制向上，不在菜单显示期间修改攀瀑状态。
- [x] A 键确认文本统一为 `Want to use` / `Waterfall?`；环境描述 `Wow, it's a huge waterfall.` 不变。
- [ ] **严重问题仍待实机复验**：375E.mp4 证实 Party 使用后跳往 Vermilion City，本次只排除已查到的非对称菜单重入与提前启动，不把静态通过说成手机已修复。使用 SAV 副本验证，若仍出错提供 Warp/地图 RAM 抓取。
- [ ] 自动 Flash 先完成时序评估，关东需 Flash 招式+Boulder Badge，城都按本次要求先仅检查队伍 Flash；必须先点亮再弹地点牌，含 `PrimeMapNameSignForWarpPad` 早发的传送路径；本期不实装。
- 详情 `docs/REF375F_WATERFALL_PARTY_ENTRY_GUARD_DEV.md`。

## REF-375E@｜Waterfall 文字确认与 Party 单次收尾（开发候选）

- [x] A 键使用与 Party 菜单使用的 `used WATERFALL!` 都增加显式 `ManualTextScroll`，等待玩家新一次 A/B 确认后才继续。
- [x] Party 成功路径不再在远程 Field Move 处理器中提前执行 `Text3_DrakesDeception`，改由 `.goBackToMap` 做唯一一次完整地图恢复与关闭。失败提示仍自行关闭并返回 Party。
- [ ] **严重待实机复验**：用户的 `375D.mp4` 在 Party 使用后约 22–23 秒异常跳转 Vermilion City。双重关闭是代码层已证实的高风险路径，但缺少 RAM/warp flags 跟踪，不能宣布它一定是关东跳转的唯一原因；本版只作为诊断性修复候选，测试时严禁覆盖重要 SAV。
- [ ] 本轮不改自然瀑布下流、向上输入状态、Flash、角色技能资格、地图 Warp、NPC/道具/剧情或地标；无 ROM/MAP、动态 VRAM/WRAM 跟踪及真机认证。

## REF-375D@｜Party Waterfall 花屏及无徽章门槛（开发候选）

- [x] Waterfall 的 Party 成功路径改走完整地图／精灵图块恢复，保留已启动的自动向上移动；避免仅 CloseTextDisplay 时残留 Party 图块造成瀑布错纹。
- [x] 删除 A 键和 Party Waterfall 的 Rising Badge 判断与无用提示，仍要求宝可梦实际学会 Waterfall、城都 Party 列表、Surf 状态和 1F Outside 原版瀑布格。
- [x] 保留 REF-375C 的无招式自然向下水流，以及黑暗洞穴 Flash／其他 Field Moves 自身已有规则。
- [ ] 新 ROM／MAP／BANK0、手机 Party 使用后地图画面和实际上行攀瀑实测，不能用源码测试代替。
- [ ] HM07 道具、地标索引及 NPC／道具／剧情不在本轮范围。

## REF-375C@｜Gold 瀑布水流反馈及城都专用 Waterfall 菜单（开发候选）

- [x] 保留 REF-375B 已实现的 Rising Badge+招式向上攀登；新增 Gold `CURRENT_DOWN` 自然下流：只允许 Surf 从真实 WATER/WATERFALL 上下进入 Gold 48 个瀑布格，瀑布格自动向下，离开瀑布停止。
- [x] Party 里仅城都已学 Waterfall 的宝可梦显示 Waterfall；关都隐藏该一项，不影响其余 Field Move。
- [ ] 项目没有 HM07 教学道具，本轮不假造分发、剧情、道具或 NPC；需用真正学会招式的宝可梦测试向上攀登。
- [ ] 用户本机 ROM/MAP/BANK0／手机上行和自然下行实测，尤其检查字幕与水流自动移动是否与 Gold 一致。
- [ ] 擂钵山 Landmark、历史 REF-374K 旧审计阶段断言均留到后续独立开发。
- 具体源码/测试/实测范围：`docs/REF375C_MORTAR_WATERFALL_CURRENT_PARTY_DEV.md`。

## REF-375B@ 单项开发记录（2026-11-22）
REF-375B@：擂钵山 Waterfall 向上攀登源码已接线（A 键/宝可梦菜单、Rising Badge、Surf 状态、48 格 Gold WATERFALL、逐格自动向上、到顶部停下）。Downstream 顺流滑落未做；ROM/BANK0/手机未验收。地图地标、旧审计整修、NPC/道具剧情均未在本轮修改。

## REF-375A@｜第一小步：擂钵山 Flash（开发候选）

- [x] 仅修四层黑暗调色、Flash 资格、楼层间照明继承与离洞恢复源码。
- [x] 25 项专项静态／负向故障检查通过；1870 个 ASM 本地标签预检、175 项 Warp 入口静态检查通过。
- [ ] 新 ROM / Bank / MAP 和手机实测 Flash 仍未验收。
- [ ] Waterfall、地标索引及旧阶段审计待后续独立小步；道具/NPC/剧情按用户要求暂不做。

## REF-374Z@｜擂钵山 1F 地点牌整体右移一格（开发候选）

- [x] 仅 1F Outside/Inside 强制起笔列 x=2；`Mt.`、`O/I` 同列且全文安全落在窗口边框内，B1F/2F 等继续原算法居中。
- [x] 修改源代码和版本号，保留 Dig／逃脱绳等其他行为；增加/更新固定列负向审计。说明见 `docs/REF374Z_MT_MORTAR_1F_SHIFT_ONE_COLUMN_DEV.md`。
- [ ] ROM/MAP、BANK0 空间、真机字体显示及旧存档待用户验收；不自行 ROM 构建、Commit 或 Push。

# REF-374Y｜仅擂钵山 1F Outside／Inside 文字起点对齐（开发候选）

- [x] `Outside` 与 `Inside` 完整单行保留，仅对这两个 1F 区域强制文字从列 1 开始，区域首字 `O/I` 均在列 11。
- [x] **B1F 仍从列 3、2F 仍从列 4 按原算法居中**；其他地图地点框不变，Gold/楼梯/Warp/Dig/逃脱绳无改动。
- [x] 新增 374Y 专项源码审计及负向故障注入，保留旧 374X、374W 检查。
- [ ] **待新版 ROM／手机实测**：对照用户截图看 1F 两区起点、B1F/2F 不偏移、其他地名仍居中；独立核对 BANK0/MAP。

详见 `docs/REF374Y_MORTAR_FIXED_COLUMN_REGION_SIGNS_DEV.md`。

# REF-374X｜擂钵山完整 Inside／Outside 单行地点框（开发候选）

- [x] 已根据用户确认，使用 `Mt.Mortar Outside`（17 字符）及 `Mt.Mortar Inside`（16 字符）单行居中显示，保留完整区域名，不再上下分两行；B1F/2F 原样。
- [x] 仅修改显示名称表和去掉双行专用绘制分支；保留 1F 两区不同身份与旧的逃脱绳／挖洞／楼梯运行逻辑。
- [x] 新增 374X 一行排版与故障注入审计，374W 逃脱相关检查继续有效。
- [ ] **待用户 ROM／手机实测**：四种地点名效果、内外区重入不重复、42号道路入口、旧存档、Dig／逃脱绳及 ROM0 空间。

详见 `docs/REF374X_MORTAR_SINGLE_LINE_REGION_SIGNS_DEV.md`。

# REF-374W｜擂钵山 Dig／逃脱绳与 1F 完整 Inside／Outside 两行地点框（开发候选）

- [x] 四张擂钵山地图使用独立 Route42 三入口来源记录；真 Route42 warp #3/#4/#5 登记到 SAVE 事件位，内部同层/上下层传送不覆盖原洞口。
- [x] Dig 与 Escape Rope 的资格／特殊返程均按 MapID 先于共用的 Dark Cave tileset 分派；无有效来源的旧档继续安全拒绝。三落点已对 Gold FLOOR 校验。
- [x] 两张 1F 地图独立区域身份；现有 20×4 地点框在第二行**完整居中**显示 `Inside`／`Outside`，上行 `Mt.Mortar 1F`；2F/B1F 仍单行，不额外占 WRAM/BANK0。
- [x] 374W 审计和故障注入、Gold 地形核对、旧的门禁/楼梯/Strength/Surf/地点框回归。
- [ ] **待用户 ROM/真机复验**：三洞口 × 两种逃脱、四张地图、旧档、道具扣除；各洞口和梯子的两行地点框完整性、旧洞穴正常行为。无 ROM 编译/BANK0/MAP 结果，不能称为最终验收。
- [ ] 旧项目统一门禁中的历史 70 张／REF-369 断言还需单独跟进，不以修改游戏功能来取悦陈旧检查器。

详见 `docs/REF374W_MORTAR_ESCAPE_TWO_LINE_SIGNS_DEV.md`。

# REF-374V｜擂钵山 Field Moves 与洞穴资格规则（开发候选）

- [x] 与原版 Gold 四张擂钵山地图对照：恢复 1FInside `(21,43)` 与 B1F `(9,10)` 两块原版 Strength 石头，复用既有对话／推石／烟尘；独立校验第二格 FLOOR、边界和精灵占位。
- [x] 对 B1F 的跨 ROM Bank 目标坐标改用 DE 入参，避免 Bankswitch 覆盖 BC；加入错传 XY 的负向回归。
- [x] Johto Strength 使用 Plain Badge（兼容 Rainbow 旧档），Surf 在当前城都洞穴 tileset 使用 Fog Badge（兼容 Soul 旧档），保留关东规则。Surf 库存校正了五个有水山洞的已注册路径。
- [ ] **Waterfall**：1FOutside 的 48 格原版瀑布仍阻挡。需要完整的 Waterfall 招式、徽章资格、自动上下瀑布动作及动画/碰撞状态机；不能取消障碍代替实现。
- [ ] 用户 ROM 四目标/Bank MAP 空间、旧 SAV/手机两处怪力与 Surf 实测以及 10 处梯子回归；旧 70 地图与 REF-369 静态里程碑审计仍过期，不能作为验收结论。

详见 `docs/REF374V_MOUNT_MORTAR_CAVE_FIELD_MOVES_DEV.md`。

# REF-374U｜擂钵山全部 10 处楼梯方向与空气墙（开发候选）

- [x] Gold 原版四张地图全部 LADDER=8 与 9/6/2/2 Warp 对象逐一对照：Outside 三处、Inside 四处、B1F 两处、2F 一处。
- [x] 374T 录像揭示 Outside (17,29) 北侧 DOWN 空气墙；同因定位 Outside (7,13)；(33,13) 原规则已有放行。将 Outside 碰撞 helper 改为按下一格精确目标判断三处真实梯子，不开放相邻墙、不改其它七处已正常梯子。
- [x] 新增实际 ASM 条件分支执行型 374U 全梯子审计、错误注入与独立旧 374T 代码漏判验证，接入统一验证入口，保留 CAVE 只允许 UP、DOWN 地毯只在主动 DOWN 离开。
- [ ] 新版 ROM 的四目标编译、MAP 容量、手机 10 处梯子方向与传送回程、旧 SAV 仍需用户验收；未发布正式 REF-374，未 Commit/Push。

详见 `docs/REF374U_MORTAR_ALL_LADDERS_DEV.md`。

# REF-374T｜11 张洞穴精确外边界 + 74 图 Surf 审计更新（开发候选）

- [x] 保留 REF-374S 擂钵山 1F Inside 南向 Y=53 的空气墙修复；按 Gold 原始尺寸精确设置共享门禁的东向 X=9/19/29/39 与南向 Y=17/35/53，不改 Warp、跳崖、地形及 BANK0。
- [x] 登记 11 张共享洞穴原版角色网格及负向故障注入；Surf 库存来源解析覆盖 74 张现役地图，正确识别 `data/johto_mount_mortar_stage` 与旧测试过期断言。
- [ ] 旧 `validate_current_project.py` 仍被冻结的历史 70 图／旧版号门禁阻断，不能声称全量通过；Gold 洞穴若干 WATER 地图 Surf 库存为 `MISSING_SURF`，需独立核实公共入口，不在本轮强行补齐。
- [ ] **待用户 ROM/手机实测**：1F Inside 南向与梯子／地毯、外侧返程、Ice Path 小图边缘／滑行、四目标 ROM/MAP/BANK0≥64B 和 SAV；不编译、不 Commit、Push。

详见 `docs/REF374T_CAVE_FINITE_EDGE_PROFILES_DEV.md`。

---

# REF-374S｜擂钵山 1F 内侧下行空气墙：374R 实机按键录像定位（开发候选）

- [x] 直接解析用户 `374R.mp4` 末尾的 `GBPK-INPUT-LOG` 按键事件，逐段对照录像与 Gold 物理角色网格，确认 1F 内侧至少四处确有“按 DOWN、前方是 FLOOR、角色却原地转向”的空气墙：玩家约 `(11,43)`、`(10,42)`、`(8,39)`、`(6,39)`，各自向下一格均为 Gold `FLOOR(0)`。时间与坐标为录像画面匹配结果，非游戏引擎实时坐标日志。
- [x] **根因**：`JohtoPilotIsClosedOutdoorEdge` 的 `.darkCaveSouthEdge` 被 1F 内侧与高度 18 区块的旧洞穴共用，一律采用 `JOHTO_DARK_CAVE_HEIGHT*2-1=35`，在运行时第一道边界检查就截断了 Y>=35 的合法向下移动。原版 `MountMortar1FInside` 尺寸是 **20×27 区块，40×54 角色格**，合法源 Y=0..52 可以向下迈入下一行，而源 Y=53 才必须封闭。
- [x] 在既有边界分派中仅对 `JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID` 使用上界 `27*2-1=53`；黑暗洞穴、擂钵山其他 1F 外侧／B1F／2F 和冰之通路仍保持原来的 35 高度边界，不改 Gold 地形、HOP、Warp、入口、角色、地点牌，也不开放地图外区域。
- [x] 新增 `tools/johto_mortar_south_boundary_374s_audit.py` 和故障注入测试，以用户视频四处实际 FLOOR→FLOOR 为基准，并覆盖地图 ID、53/35 上界、北侧／左右边界与错误高度恢复等；挂入统一验证入口。修正早期审计测试只查旧开发版号导致注入未生效的情况。
- [x] 视频实际上只是在 1F 外侧和 1F 内侧互相换图，两张地图的 Gold 物理楼层均为 **1F**，显示 `Mt.Mortar 1F` 正确。真实 B1F、2F 的标签在源码中分别有独立映射；**本批不伪改显示成 B1F/2F**。
- [ ] **待用户手机确认**：由西侧 42 号路入口到 1F 内侧，按录像同样路线向下不再撞透明墙；按 Gold 墙壁、跳崖、梯子原有方向仍正常。RGBDS 四目标 ROM/MAP、BANK0>=64B 和设备交互本轮不运行；静态和故障注入 PASS 不等于实际 ROM 验收。此前 REF-374J 跳崖停顿按用户决定保持现状。

详情：`docs/REF374S_MORTAR_1FINSIDE_VIDEO_SOUTH_BOUNDARY_FIX.md`。

---

# REF-374R｜擂钵山西侧路线核查与换图地点牌（开发候选）

- [x] 按用户实际走法核对：42号道路西侧第一个洞口 → 擂钵山 1F 外侧 `(3,33)` → 外侧内洞 `(11,21)` → 1F 内侧 `(11,47)`。原版 Gold 角色表证明西侧入口与第二洞口之间存在陆地可达路线；内侧落点 `(11,47)` 的上方 `(11,46)` 是可行走地板。
- [x] 原有地点牌按“名称指针 + 楼层后缀”判重，因此从 1F 外侧切换 1F 内侧时，同为 `Mt.Mortar 1F` 被直接取消。现在仅对 **城都真实擂钵山 1F 外侧／内侧**的物理地图切换，允许重新弹出 `Mt.Mortar 1F`，保留 B1F/2F 的原有名称、楼层标签；其他门房及相同地点无重复弹窗规则不变。
- [x] 新增西侧路线碰撞角色逐格可达性、地点牌条件分支、地图 ID／地区隔离专项，以及 7 个故障注入检查；接入统一验证入口。更新现有全局地点牌合同覆盖全部 74 张活动地图，避免只审旧 70 张导致新洞穴漏检；旧 1F Inside 地点牌故障注入现核验真正的名称分派位置。
- [ ] **空气墙尚未精确定位：** Gold 原版角色网格在上述西侧路径没有显示一条必然被墙截断的入口路线；用户未提供空气墙所在的准确相邻两个格／被挡方向，因此目前不能断定具体阻挡属于程序错误还是原版多入口区域隔离。**本轮没有修改碰撞、Warp、到达迈步或跳崖。** 若手机仍撞墙，需在新弹出的 1F／B1F／2F 标识下记录具体位置和方向，再比对当前那一格的实际碰撞分派。
- [ ] 实机地点牌是否在每次进入内侧时都显示、Warp/角色状态是否正常，以及四目标 ROM/MAP、BANK0≥64B、旧存档仍未验收。禁止用本轮静态检查代替实机验证，不自行编译、Commit 或 Push。

详情：`docs/REF374R_MT_MORTAR_WEST_ROUTE_SIGN_REVIEW.md`。

---

# REF-374Q｜擂钵山洞内返程落在洞口上沿（候选，待实机）

- [x] 用户在 REF-374P 设备截图 `71982.png` 发现：内部入口能够触发，但从内部返回 1F 外侧时，人物出现在洞口上沿，未迈入安全的可行走地板。**P 的 Warp 触发检查通过不等于实际返程成功**。
- [x] 参照已经经过用户实测的黑暗洞穴 REF-365C：`JohtoPilotGateArrivalStep` 对 Gold `CAVE` 目的地 `(17,1)` 单独补一个 `D_DOWN`，而对 `WARP_CARPET_DOWN` 与 `LADDER` 坚持到达原地不动。擂钵山的现有代码却在这个函数中对四层一律 `ret z`，遗漏了完全相同的洞口返程动作。
- [x] 本版精确修复擂钵山 1F 外侧 **三个** CAVE 落点（X,Y）：`(17,5)→(17,6)`、`(11,21)→(11,22)`、`(29,21)→(29,22)`。Gold role 表证明三组都是 `CAVE(7)→FLOOR(0)`。三处 42 号道路出口地毯和所有 LADDER 不自动迈步，不动 Gold Warp 对象／对应序号。
- [x] 进图时恢复 `JOHTO_DARK_CAVE` 图块集下擂钵山地毯的精确 Warp-standing 状态（沿用联合洞穴 `IsPlayerStandingOnWarp`），使玩家主动 DOWN 碰撞能离开；只限实际城都 `$FC` 地图及 1F 外侧／1F 内侧／2F，不干预黑暗洞穴或关东。
- [x] 允许 1F 外侧东梯 `(33,13)` 从北方普通 FLOOR `(33,12)` 向下进入，其他方向和墙依然由角色网格／有效入口坐标控制。`JohtoPilotGateDoorWarpMatched`、`JohtoPilotGateExteriorCollisionAllowed` 和 `JohtoPilotGateCollisionExitAllowed` 在擂钵山早分派前先核对真实城都地图身份，防止关东地图号重用错误触发。
- [x] 新增按 Gold 角色表核对的静态审计与负向故障注入，并放到统一验证入口最前面。不扩大地图／道具／NPC／剧情／瀑布功能。
- [ ] **需要实际验证：** 从内侧地毯返回外侧三个 CAVE 目的地应自动向下落到地面；梯子返回仍站在梯子上；从外侧三个 Route42 地毯主动向下离开。检查重复进出不会弹回，另外确认关东四张相同 local ID 地图的普通门不受影响。四目标 ROM/MAP、BANK0 空间、旧存档尚未验证，不自行汇编／Commit／Push。

详情：`docs/REF374Q_MORTAR_CAVE_RETURN_AND_GOLD_DOOR_FIX.md`。

---

# REF-374P｜擂钵山楼梯、内侧洞口的 STEP_ON Warp 触发修复（待设备验收）

- [x] 用户 REF-374O 实测：多个内侧洞口和通往其他楼层的梯子踩入后**不传送**。REF-374N/O 只验证了对象／路线／碰撞登记，没有覆盖实际 `CheckWarpsNoCollision` 最终触发分支；此前“可以验收”表述不准确。
- [x] 根因：城都洞穴共用 `JOHTO_DARK_CAVE` 图块集，`JohtoDarkCaveWarpTileIDs` 是空的；`JohtoPilotGateDoorWarpMatched` 对擂钵山内部真实 CAVE/LADDER Warp 返回 `E=0`，不能进入 `E=2 -> WarpFound1`，导致已登记的楼层 Warp 失效。
- [x] REF-374P：仅对已匹配的擂钵山原版 Warp 坐标，将 1FOutside 六个内部入口、1FInside 四个梯子、2F 一处梯子、B1F 两处梯子设为 `E=2 STEP_ON`；Route42 外部三处、1FInside 两处及 2F 一处 `WARP_CARPET_DOWN` 仍以主动 DOWN 碰撞传送（`E=1` 站立不触发）。不开放 Waterfall、故事、道具。
- [x] 新增执行路径专项与负向故障注入，已插入统一入口；原有地图、Warp 及碰撞审计只用于静态证据。
- [ ] **尚未验收：** 手机上 1F 外侧↔内侧四组、1F ↔ B1F/2F 四组、向下地毯回程；四目标 ROM/MAP、BANK0≥64B、旧存档未验证。不自行编译／Commit／Push。

详见 `docs/REF374P_MT_MORTAR_STEP_WARP_TRIGGER_FIX.md`。

---

# REF-374O｜擂钵山 B1F 与 2F 两层通行接入（开发候选）

- [x] Gold `MountMortar2FInside` ID93 / slot72 与 `MountMortarB1F` ID94 / slot73 已新增到活动地图，72→74 张，旧 72 张稳定地图与 Warp ordinal 不重排；两张各 20×18 blocks/40×36 role。
- [x] 新增四组双向楼层连接：外侧 ↔ 2F、内侧 ↔ 2F、外侧 ↔ B1F、内侧 ↔ B1F，保留全部原版入口坐标及 0-based 注册顺序；2F 向下地毯只响应主动 DOWN，梯子踩入才传送。
- [x] B1F/2F 使用 Gold 逐格地形碰撞、水域 Surf、合法干地骑车、室内禁飞、水纹动画。2F 62 条单向跳崖方向采用原有两格执行器与过冲保护；瀑布仍阻挡，不开发 Waterfall/Whirlpool 或道具/事件。
- [x] 已把两个 slot 的 Header/Resource/Profile/Town Map/音乐/地点牌和新地图 Warp/Field Moves 合同加入现有检查；旧 1F 外侧↔内侧四组连接保持原状。Gold 2F 两个入口本来互不连通，只需各自可原路返回。
- [ ] **尚未验收：** 四目标 ROM/MAP、BANK0≥64B、设备上的四组真实往返、Surf 和水面动画、2F 跳崖／相机、旧存档；不自行汇编、Commit、Push。REF-374J 跳崖停顿按用户决定保持原状。
- [ ] 下一阶段若继续开发山洞，先核对其他尚未开放山洞及配套 Field Moves；WHIRL-01 与 Waterfall 不在本轮完成。

详见 `docs/REF374O_MOUNT_MORTAR_B1F_2F_R2_DEV.md`。

---

# REF-374N｜擂钵山 1F 内侧四组双向通道（开发候选）

- [x] 启用 Gold `MountMortar1FInside` 固定 ID92／追加 slot71，活动图 71→72，不调整既有 ID 与 slot。同期注册 Header、源文件、Bank 资源、室外属性、Town Map／音乐、地图牌 `Mt.Mortar 1F`。
- [x] 只开放外侧 ↔ 内侧原版四组双向 Warp：外侧 #5/#6/#8/#9 到内侧 #1/#2/#3/#4，外侧与内侧 B1F／2F 的另四处 Gold 入口保留原 ordinal 的禁用哨兵，不允许触发未开发楼层。
- [x] 把外侧出口地毯与内部洞口／梯子处理分开：向下地毯必须主动往下离开，其他四处真实内部入口踩入即传送；保留 Route42 原三个洞口及 48 格 WATERFALL 阻挡。内侧只有合法地面能骑车，没有水格不能 Surf；原 57 个有向 Gold HOP 用共享两格跳崖卫语句，不改 REF-374J 固定等待。
- [x] 新内侧安全审计、负向注入、旧阶段审计迁移、统一入口／新地图 Field Moves 审查均已登记。
- [ ] **未完成/未验收：** 内侧 B1F／2F、原版 NPC/道具/事件/野怪、Waterfall、四目标 ROM/MAP（BANK0≥64B）、旧 SAV 和手机四组实际往返。源码静态检验不能冒充真机验收；没有自行编译、Commit 或 Push。
- [ ] **后续山洞：** 再分批准备 B1F／2F 双向路径；WHIRL-01、B2F 落石、月见山广场碎岩等保留原暂缓决定。

详见 `docs/REF374N_MOUNT_MORTAR_1F_INSIDE_R2_DEV.md`。

---

# REF-374M｜擂钵山地点牌、已开发山洞楼层与水／瀑布动画（开发候选）

- [x] **地点牌修复：** 1FOutside 稳定 ID91 已激活，但 `map_name_sign.asm` 缺少 ID→名字的映射，窗口误落 `Johto`。按 Gold landmark `MT.MORTAR` 补 `Mt.Mortar 1F`，不改 Town Map Fly POI 或地图 Warp。
- [x] **已开发多层地图楼层标识：** 联合洞穴 1F/B1F/B2F、呆呆兽之井 B1F/B2F、烧焦塔 1F/B1F 和擂钵山外侧 1F 共 8 个本轮登记；沿用已有 Kanto/冰之通路 `wMapNameSignFloor` 楼层后缀。黑暗洞穴桔梗/烟墨是同层两片，不误加地下层；擂钵山未启用的 1FInside/B1F/2F 不登记为活动地图。
- [x] **擂钵山洞内动画源码接入：** Gold 洞穴 blockset 的图块 `$14` 是水面，`$40` 是瀑布。原来共用的 `JOHTO_DARK_CAVE` 头设为 `INDOOR`，不会进入通用水动画；新方案在 `color/vblank.asm` 仅对 ID91 且非地图加载、战斗、菜单时滚动 `$14`（横向）与 `$40`（纵向）。不改全局 `hTilesetType`；关东等原有水动画保留。
- [x] **碰撞独立：** MountMortar1FOutside 的 Gold 268 个 WATER 和 48 个 WATERFALL 角色不变，瀑布继续阻挡，Waterfall Field Move 尚未开发，绝不把瀑布格按 Surf 水面放行。
- [x] 专项审计 + 9 个故意篡改输入的静态负向用例，更新旧 REF-374L 固定版号断言至 L/M，注册统一入口；保持历史 REF-374K 的资源合同不变，并让 K 审计识别 L/M 已激活分支。
- [ ] **尚未验收：** 四目标 ROM/MAP、BANK0 空余和真机水动画速度／VBlank 安全、地点牌文字布局、各楼层显示；本轮没有编译、Commit 或 Push。原 REF-374J 跳崖停顿继续保留。下一批才接 1FInside。

完整检查范围：`docs/REF374M_MORTAR_SIGN_FLOORS_WATER_DEV.md`。

---

# REF-374L｜擂钵山 1F 外侧三组洞口安全接入（开发候选）

- [x] 继 K 的 Gold 原始地图预备，**本轮首次激活 MountMortar1FOutside**（ID91，追加 slot70），原活动地图 70→71，游戏开发版 `REF-374L@`；1FInside/B1F/2F 均未激活。42 号道路三个 Gold 洞口 `(10,5)/(28,9)/(46,7)` 与外侧三个地毯 `(3,33)/(17,33)/(37,33)` 成对接入，保留现有门房 ordinal0/1。
- [x] 使用原版 20×18 地图、40×36 角色表，精确地面/水/UP_WALL/门毯/墙碰撞。内部三处 CAVE、三处 LADDER 仍阻挡，**48 个 WATERFALL 格不放行**。新增场地技能检查：Surf、水岸、洞内禁飞、合法地面骑车；Dig/离洞绳仍拒绝没有已验证出洞记录的本洞。
- [x] 新增 REF-374L 入口／碰撞／动态地图源合同与负向故障注入，在项目现有新地图审查清单中登记；不为通过测试而放宽 374K 的 Gold 资源 SHA 合同。
- [ ] **尚未手机或 ROM 验收：** 三个 Route42 洞口的进入/返回、Surf 上下水、瀑布/内部楼梯禁止通行、夜间调色、旧存档、四目标 Red/Blue/TEST 的 ROM/MAP/BANK0≥64B。静态检查通过不代表可玩验收；AI 不自行编译、Commit 或 Push。
- [ ] **下一批：** MountMortar1FInside 与外侧 1F 的内部双向连接，再分层接 B1F／2F；城都道具、训练师、剧情等暂不施工。用户已决定保留 REF-374J 跳崖停顿，不再修改共用 `Delay3`；WHIRL-01 继续后置。

详情：`docs/REF374L_MT_MORTAR_1F_OUTSIDE_R2_DEV.md`。

---

# REF-374K 预备批次｜擂钵山前两张地图 Gold 原始资源（未激活、不可玩）

- [x] 用户明确选择继续开发山洞的**物理地图/碰撞/出入口/必要场地技能**，不在当前城都阶段补道具、训练师、剧情 NPC 或野怪。Gold 旧计划的 R3/R4 内容清单不再作为这一阶段的先决工作。
- [x] 按长期 `JOHTO_CONTENT_BACKLOG.md` 的 M2 方向，选择 **擂钵山 Mount Mortar**，优先于 M3 的漩涡列岛。这里预备 Gold 的 `MountMortar1FOutside`（固定 ID91，20×18）和 `MountMortar1FInside`（固定 ID92，20×27），保留原始 `.blk`、逐格碰撞角色与全部 **9+6** 个 Gold Warp 目标；现有 Gold Cave 区块集逐字节相同，暂不复制或重制图形。
- [x] 检查与 Route42 三处洞口 `(10,5)/(28,9)/(46,7)` 及外侧三条返回通道 `(3,33)/(17,33)/(37,33)` 的原版对应关系；**Gold Warp 序号 1 基，RPP 注册序号 0 基**，必须在 R2 激活时成对转换。1FOutside 含 268 WATER、48 WATERFALL 的 16×16 角色格，不能用普通地面白名单硬放行。
- [x] 新增 `tools/johto_mount_mortar_stage_374k_audit.py`，校验 Gold 原始地图/角色表与 15 条原版传送目标、阶段保护和负向破坏；登记统一检查入口。详见 `docs/REF374K_MT_MORTAR_GOLD_PHYSICAL_STAGE.md`。
- [ ] **尚未开放任何新地图/洞口**：原有游戏仍是 `REF-374J@`（70 张活动图）；本批只是 R0→可审计原始资源准备，不声称达到 R1（已加载）或 R2（可往返）。Route42 仍保持两条原门房 Warp，三个擂钵山洞口封闭，存档和 Field Moves 行为均未修改。
- [ ] **下一真实运行批次**：先把 ID91 1FOutside 安全接入 Header/Bank/Palette/音乐/land/Surf/瀑布阻挡、三组 Route42 双向出口与已开放 Warp，再加入 ID92 的内部通路；未接入 B1F/2F 和需要 Waterfall 的区段保持封闭。必须核对四目标 ROM/MAP、ROM0≥64B、出入口双向触发与旧 SAV 再称“可玩”。
- [ ] 旧决定继续有效：REF-374J 跳崖节奏保持现状、WHIRL-01 按后期需要再处理、月见山广场碎岩与冰之通路 B2F 石头首次显示问题暂缓；不编译 ROM、不擅自 Commit/Push。

---

# REF-374J@｜先修复冰之通路 1F 跳崖多走一格，再维持落冰滑行（开发候选）

- [x] 用户提供 `374I.mp4` 明确指出 1F 虽然现在能滑冰，却在跳崖之后先执行一段多余自动行走；另一层 B2F 烟墨侧可以直接接续滑冰。此反馈判定 **REF-374I 未验收通过**，不能把最后会滑冰等同于跳崖过程正确。
- [x] 根因：`HandleLedges` 启动原有 2 输入模拟队列，而 `JohtoSouthHopLandingGuard` 原仅把 B2F 烟墨侧纳入精确两格落点拒绝规则，**遗漏 1F**。1F 模拟输入因此可能越过 Gold 两格落点多走一格，才进入 REF-374I 的 ICE 自动滑行。
- [x] `engine/overworld/ledges.asm` 中只给 1F 增加专用落点卫语句，复用原 `JohtoIcePath1FGoldHops368D` 表；碰到起跳格 +2 时阻止后续模拟行走。保留 B2F 已正确的 `JohtoIcePathBlackthornGoldHops368C` 分支与跳崖动画／队列长度，**不通过延迟、改地图坐标或提前滑冰掩盖问题**。
- [x] 仍由现有 `_HandleMidJump` 收尾调用 `JohtoIcePathArmAfterLedge374I`；走到 Gold 两格落点且在 ICE 时，自动滑冰才启动。普通地图及非冰面跳崖维持原行为。
- [x] 增加 `tools/johto_ice_path_ledge_overstep_374j_audit.py` 与负向故障注入 pytest，纳入统一入口；检查两层 10 个 Gold 方向、1F/B2F 对称落点保护、第三格模拟步拒绝、ROM0 现有碰撞调用及滑冰时序。开发版号 `REF-374J@`。
- [ ] **设备验收待完成**：视频中的 1F LEFT/DOWN 先确认不再有额外自动步，随后才能确认 ICE 直接连续滑；B2F LEFT/DOWN 保持已测正确的表现。**本轮未自行编译、提交或推送**。
- [ ] `WHIRL-01`、月见山广场碎岩、B2F 首帧落石、Fly 左右轴等沿用既有保留决定，不在本次扩大范围。

# REF-374I@｜冰之通路跳崖结束自动衔接 Gold ICE 滑行（开发候选）

- [x] 用户截图确认 1F、B2F 烟墨侧两组跳崖行为不一致，要求将跳崖后的自动行走转为原版 ICE 连续滑行；只修 10 个合法跳跃方向覆盖的 Gold 落点，不改跳跃两格动画、Warp、B2F 空气墙或其他地图。
- [x] 在 `_HandleMidJump` 真正结束并清模拟输入后、下一次 `JoypadOverworld` 之前调用 ROMX `JohtoIcePathArmAfterLedge374I`；仅对 1F/B2F 烟墨侧、向左／向下、当前实际 ICE 地形恢复 `wIcePathSlideHeading`；之后沿用已有滑冰输入与碰撞，不新增存档字节。版本更新 `REF-374I@`。
- [x] 新增跳崖后滑冰专项、10 个 Gold 路径地形核对和负向测试，登记到统一检查入口。见 `docs/REF374I_ICE_PATH_HOP_TO_SLIDE_HANDOFF_DEV.md`。
- [ ] **设备验收待用户：** 两层各测试 LEFT/DOWN，确认落地续滑、碰墙停止、冰面中途不可转向；核对四目标 ROM/MAP，特别 Bank `$1C` 和 ROM0 空间。AI 未编译 ROM、未 Commit/Push。
- [x] REF-374H Escape Rope／Dig 用户已实测桐树林、呆呆兽之井、烧焦塔、联合洞穴返回对应入口；桐树林在门房地毯附近合法地面、32 号路跳崖格属于原版入口附近地形，现阶段不更改落点。其余入口逐项验收范围仍依原 TODO 保留。WHIRL-01 继续作为后续任务。

---

# REF-374H@｜ESCAPE-01 手机反馈修复：跨 Bank 来源 ID 传参（开发候选）

- [x] **已定位 REF-374G 实机失败根因：** 玩家从门房进入桐树林、从桧皮镇进入呆呆兽之井后，Escape Rope 仍报“不能使用”。`JohtoPilotResolveRegisteredWarp` 在调用 `JohtoEscapeRememberOutdoorSource374G` 前把来源 ID 留在 C，但 `callab` 的 ROM0 `Bankswitch` 用 `ld bc,.Return` 改写整个 BC；记录函数不可能可靠收到来源地图 ID，双签名/入口标记没有写入，背包的 Rope 与 Dig 共用 `CanUseEscapeRope` 因而均会拒绝。这不是道具与技能差异。
- [x] **最小修复：** 改为在远调用前将源地图 `C→D`、目标 `[HL]→E`，完整保存并恢复 DE/BC/HL；记录函数全部读取 D，按原来源写入已预留存档事件位。保持八张地图、8 个返回地面、旧档缺少有效来源时拒绝、所有其他洞穴回程、Dig 与 Escape Rope 的共用资格与传送分派不变。更新版本 `REF-374H@`。
- [x] **强制防回归：** 新增 `tools/johto_escape_374h_bank_abi_audit.py` 和对应 pytest，核验 `callab`/`Bankswitch` 实际寄存器约定、入洞源/目标 DE、寄存器还原、七组来源，以及在干净 G 逻辑上恢复 C 传参必失败。8 种故障注入均被拒绝；更新 G 静态审计，使其也强制要求 DE 合约；两项已加入统一门禁前列。
- [ ] **尚未手机验收：** 从室外重新进入桐树林/呆呆兽之井使用 Escape Rope，应返回对应合法室外地面；同一入口再测 Dig（可选），另有联合洞穴四入口/跨层、烧焦塔多层与旧存档拒绝。若测试存档恰好停在洞内，在 H 安装后先退出再进入一次以写入有效来源；不应丢弃旧存档或绕过来源要求。
- [ ] **工程尚待用户验收：** Red/Blue/TEST 四目标 ROM/MAP、BANK0≥64B；当前 AI 不编译、不 Commit/Push。下一功能 WHIRL-01 继续暂缓至 ESCAPE-01 设备通过。

参见 `docs/REF374H_ESCAPE_ROPE_BANK_ABI_FIX_DEV.md`。

---

# REF-374G@｜ESCAPE-01 八张已开放地图 Dig／离洞绳安全回程（开发候选）

- [x] 为桐树林、联合洞穴三层、呆呆兽之井两层、烧焦塔两层新增基于真实注册 Warp 来源的 save-backed 安全入口；联合洞穴区分 Route32、Route33、遗迹北/南四个入口；跨楼层/落洞不覆盖入洞来源。
- [x] Dig/离洞绳共用 `CanUseEscapeRope` 安全校验；特殊传送走相同的地图组入口，不回到上次治疗中心；无记录的旧存档拒绝使用。沿用既有 Dark Cave/Ice Path/Kanto 分派，版本 `REF-374G@`。
- [x] 增加 8 图、9 事件位、8 落点、来源/魔数/分组掩码/负向故障注入专项，登记到统一门禁。`REF-374F/E/D` 专项只扩展允许新开发版号，未删去原本检查。
- [ ] **设备验收**：八张地图 Dig／离洞绳、联合洞穴四入口/三层、桐树林双门房、旧存档未记录来源拒绝和重进有效，以及 Red/Blue/TEST 四目标 ROM/MAP、ROM0≥64B。本轮 AI 不编译 ROM、不 Commit/Push；静态不等于运行验收。
- [ ] **下一开发待办**：WHIRL-01 41 号水路四处漩涡；WATERFALL-01 低优先、月见山广场碎岩按用户要求暂缓，VIS-DARK-02 仍保留。

详见 `docs/REF374G_EIGHT_MAP_ESCAPE_ROPE_DIG_DEV.md`。

---

# REF-374F@｜FLY-01 城都室内／洞穴禁止飞翔（开发候选，待手机验收）

- [x] 修正 `engine/menu/start_sub_menus.asm` 飞翔菜单直接按城都 Region 放行的漏洞；徽章检查与关东三个特殊地点例外保持原样。城都改为统一调用已有 `CheckIfInOutsideMap`，由 `wCurLocalMapID` 和 `JohtoPilotMapProfiles` 正确判定：70 张活动地图中 31 张室外允许、39 张非室外禁止。
- [x] 新增 `tools/johto_fly_environment_374f_audit.py` 与对应 pytest，逐槽检查 70 张地图、核对 Gold ROUTE/TOWN 原始规则、验证 Kanto 例外／坏地图拒绝，以及 9 项故障注入；检查已加入统一门禁前列。维持原飞翔目的地列表和访问解锁条件，不处理独立的城都 Fly 左右轴保留事项，也不改 Teleport。
- [ ] **手机验收**：黑暗洞穴双区、冰之通路／烧焦塔、宝可梦中心／门房提示“不能在这里使用飞翔”；室外 Route40／城都仍能打开飞翔目的地。无需重复烧焦塔 B1F 骑车或旧落洞视频。
- [ ] **仍需用户工程验收**：四目标 RGBDS ROM/MAP，ROM0≥64B，旧存档；本轮 AI 不编译 ROM、不执行 Commit/Push。其他开发待办 ESCAPE-01、WHIRL-01、VIS-DARK-01/02 保持。

---

# REF-374E@｜VIS-DARK-01 Gold 暗洞石头与黄色洞口（开发候选，待设备验收）

- [x] 按 `pokegold_1.01` 还原城都黑暗洞穴未照亮时的 `PAL_OW_ROCK` 近黑与黄色洞口 Gold RGB5，严格隔离两片 Dark Cave；不改变主角、文本、Flash 原入口、其他山洞或碎岩逻辑。
- [x] 增加 Gold 颜色、两个地图稳定 ID、暗态开关及 Kanto 隔离的专项静态检查和 7 类负向注入；项目统一检查入口提前执行。
- [ ] 手机验收：暗洞石头／主角／黄色洞口、Flash 后恢复、两片洞穴的重进及白天／夜间；Red/Blue/TEST 四目标 ROM/MAP、BANK0≥64B 仍由用户检查。
- [x] 用户已实测 REF-374D BIKE-01：烧焦塔 1F 禁骑、B1F 合法地面可骑、跳崖自动越过、楼梯不可骑，不再重复请求验收。ESCAPE-01 / WHIRL-01 等待办未启动。
- [ ] `VIS-DARK-02` 其他山洞独立视觉核对仍保留；详见 `docs/REF374E_DARK_CAVE_GOLD_DARK_PALETTE_DEV.md`。

---

# REF-374D@｜BIKE-01 烧焦塔 B1F 合法地面骑车（开发待手机验收）

- [x] 依据 Gold `BurnedTowerB1F=CAVE`、`BurnedTower1F=DUNGEON`，将 B1F 独立接入 `IsBikeRidingAllowed`；只允许 Gold 角色 `FLOOR=0` 新上车，其余墙／跳崖／楼梯禁止；1F 不开放。保留已在洞内骑车时原有入图行为。版本更新到 `REF-374D@`。
- [x] 新专项 `tools/johto_burned_tower_bike_374d_audit.py`（9 组 + 6 负向故障注入）纳入统一入口；详见 `docs/REF374D_BURNED_TOWER_B1F_BIKE_DEV.md`。
- [ ] **尚未手机验收**：B1F 普通地板上车／下车、跳崖／楼梯／墙不能新上车、1F 仍禁骑、黑暗洞穴和冰之通路骑车无回归；Red/Blue/TEST ROM/MAP 与 BANK0 空间仍由用户检查，AI 未编译。
- [ ] **保留视觉问题**：黑暗洞穴碎岩石 OBJ 明亮、洞口 BG 变淡有现行调色依据；缺少同洞口同状态的 Gold 对照，未改全局 BG/OBJ 或其他山洞。`VIS-DARK-01/02` 继续待复现。
- [ ] **后续按序**：ESCAPE-01（8 张地图 Dig／绳安全回程）→ WHIRL-01（Route41 4 漩涡）；Waterfall、Fly、月见山广场碎岩、B2F 已落石时机继续按原决定保留。

---

# REF-374C 文档补充｜待办总登记与黑暗洞穴出口视觉（非新开发版本）

- [x] 已将上一轮所有新发现的 Field Moves／Bike 缺口逐条登记到 `docs/REF374C_CAVE_EXIT_VISUAL_AND_FIELD_MOVES_BACKLOG.md`，当前游戏版本仍为 **`REF-374C@`**；只做项目资料维护，不认作功能修复。
- [ ] **BIKE-01：烧焦塔 B1F** Gold CAVE 合法地面骑车未开放；烧焦塔 1F 禁骑保持。
- [ ] **ESCAPE-01：8 张地图的 Dig／离洞绳**：桐树林 1、联合洞穴 3、呆呆兽之井 2、烧焦塔 2；先设计与旧存档兼容的入洞安全锚点，再分批开放。
- [ ] **WHIRL-01：Route41 四处漩涡** `(22,12)/(42,24)/(6,30)/(28,48)`，野外 HM/场地入口尚未实现；漩涡群岛内部不得自动开放。
- [ ] **WATERFALL-01** 尚无野外技能，但当前 70 张城都现役地图尚未确认有需要攀瀑的格子，低优先保留。
- [ ] **VIS-DARK-01：黑暗洞穴未照亮时石头可见、洞口亮度不一致**：石头为明亮 OBJ，洞口为暗 BG；黑暗洞穴两个区域 5 个洞口均纳入静态审核。两张截图的黄／灰褐样本是否同一洞口尚不能确认；先拿 Gold 同状态逐帧复现，再决定局部调色是否必要。别直接改全局 OBJ/BGP 或 Warp。
- [ ] **VIS-DARK-02：对比其他已开放山洞出口**：联合洞穴、呆呆兽之井、冰之通路、烧焦塔及关东岩山隧道等已做源码级调色分流核查；逐点手机视觉验收尚未完成，不能标记为全部设备通过。
- [ ] **继续保留**：月见山广场 Rock Smash 依用户要求先不做、城都 Fly 左右轴及 B2F 已落石首次显示延迟均暂缓；Headbutt 本轮明确排除。Surf/Cut/Strength/Flash/Rock Smash 目前无新增已确认整图缺口，不等于全图逐格验收。

---

# REF-374C@｜补齐 Route40／烧焦塔 1F 五块 Gold 可碎岩石（开发候选）

- [x] 用户要求先做 40号道路 3 块 `(12,8)/(11,7)/(13,6)` 与烧焦塔 1F 2 块 `(4,3)/(16,13)`，月见山广场暂不做；复用 `SPRITE_SMASHABLE_ROCK`、REF-373O 动态边缘震动和原有 11 块的通用处理逻辑。现在源码共 **16/17** 块 Gold 岩石，未引入其他 NPC/剧情/道具。
- [x] 对照提供的 `pokegold_1.01` 原版 ASM，检查 X/Y 宏顺序、5 块对应 FLOOR、Route40 路牌与烧焦塔 14 Warp 序列；新增专项门禁和负向注入，允许 REF-374C 版号通过 REF-373O/374A/374B 检查。
- [ ] 四版 ROM/MAP 与 BANK0≥64B 需用户在 Termux 编译验收；手机测试 40号道路三岩石、烧焦塔两岩石、取消碎岩和重进地图后重生。已发的 `374A.mp4` 不要求再重复验证同一组落洞震动。
- [ ] Route40 的 `(11,7)` Gold 隐藏道具尚未启用；若将来启用需另审碎岩与背景道具的同格交互。月见山广场 `(7,7)` 依用户要求保留。

详见 `docs/REF374C_ROUTE40_BURNED_TOWER_ROCK_SMASH_DEV.md`。本阶段只交 2 份互斥 `.patch` 的单 ZIP，不编译 ROM、不 Commit/Push。

# REF-374B@｜冰之通路 B2F 烟墨侧跳崖空气墙修复（开发候选）

- [x] 依据 `69672.png` 和原版 Gold 碰撞许可确认 B2F Blackthorn `(5,8)` 向右、`(6..9,8)` 向上共五条原本合法的相邻行走被多余的源格 HOP 方向限制拦截；保留原版六条 LEFT/DOWN 跳崖触发。
- [x] 逐格重建五张冰之通路的 Gold `.blk`/碰撞表／生效 role grid，未发现同类其他楼层 terrain false-wall；不等于玩家道具/石头/NPC/存档全覆盖。
- [x] REF-374B 新审计、六项 pytest 和负向故障注入；REF-373O/374A 震动保护保持不变并允许新的开发版号。
- [x] 用户明确反馈“能走了 B2F 已经可以了”，原截图中的空气墙已通过设备复测；其他五条边缘方向和两楼梯没有逐项设备证据。未执行四目标 ROM/MAP 编译链接。
- [ ] B2F 卡吉侧已落石首次显示延迟是独立遗留问题，不在 REF-374B 范围内。

# REF-374A@｜玩家／石头落洞震动的动态 BG 边缘保护（开发候选）

- [x] 从干净 REF-373@ (`c05a4fc9714195983a3c0575c961081e80487ad2`) 出发，烧焦塔落地及冰之通路玩家 PIT 共用落地震动前的隐藏行准备；冰之通路 B1F 怪力石头落洞在独立 quake 前准备。未改 Gold 振幅、步骤、音效或事件位。
- [x] 新增 REF-374A 专项路径/地址守卫与六种负向故障注入；旧 REF-373O 检查和新检查登记在统一验证入口最前列。
- [x] 用户已上传 `374A.mp4`，现有画面覆盖烧焦塔与冰之通路相关落洞过程；抽样审查未见持续性上下边缘花屏，接受该录像覆盖范围的视觉验收，不要求重录。夜间／存档／极端相机状态并未单独覆盖；震动前准备通常增 2 帧，仍需有针对性的异常证据才再次修改。
- [ ] 四目标 ROM/MAP、BANK0≥64B、Bank $38 和两个新调用方的 ROMX 空间待用户在 Termux 构建；本轮 AI 未编译、不提交、不 Push。
- [ ] 保留冰之通路 B2F 首次已落石显示延迟（REF-369U 提前刷新已证实无效）；电梯/战斗 Window、地图道具/NPC/训练师、Fly 左右轴仍不在本轮范围内。

详情：`docs/REF374A_FALL_SHAKE_LIVE_MARGIN_DEV.md`。开发期一个 ZIP 两份互斥正向补丁；不进入正式 CLEAN。

---

# CLEAN REF-373｜碎岩技能、野外表现与动态震动边缘（待正式提交）

- [x] Rock Smash 使用原闲置招式 `$FB`、威力40／格斗／PP15／50%降防；36号道路500元教学；保留 TM08 泰山压顶和 HM05 闪光。
- [x] 城都湛蓝市六块、黑暗洞穴四块、冰之通路B3F一块可碎岩石；独立图形与怪力石头分开。野外交互、震动节奏、逐2帧闪烁和373O动态上下边缘准备已在源码实现。
- [x] 用户提供373O视频中可见的碎岩震动和对话框表现基本正常；**仅限录像出现的场景**，不是所有地图和设备组合的完全验收。
- [ ] 需在用户 Termux 检查 Red／Blue／TEST ROM及新MAP空间，验证其他野外震动、战斗碎岩、旧存档、夜间调色和地图重进。`7号路.patch` 仍独立、不纳入本次收口。
- [ ] 统一源码审计在开发态373O有38项历史失败，正式清理后剩33项（无新增，5项旧版本约束恢复通过），专项373O静态检查通过；参见 `docs/CLEAN_REF373_ROCK_SMASH_FINAL_ACCEPTANCE.md`。
- [ ] Git双提交尚未执行；用户自行使用模式A三补丁两日志材料，不允许同时应用增量和全量。

---

# 以下为历史 REF-372 与更早版本的归档 TODO（非当前版本状态）

# CLEAN REF-372｜TM/HM 与地区形态学习资格正式整理

- [x] TM01／11／12／50、HM05 按最终规则恢复；TM50 玉虹游戏城 7700 代币兑奖与 HM05 二号道路助手保持连通。
- [x] 保留明确决定不恢复的机器技能；补充受历史许可和正向进化规则约束的升级招式。
- [x] 208只普通形态和42份地区形态纳入学习资格静态检查，修复字节错行及其衍生兼容性问题。
- [x] 开发临时版号与说明收束为 `REF-372@`；详见 `docs/CLEAN_REF372_TMHM_FINAL_ACCEPTANCE.md`。
- [ ] **设备尚未验收**：用户在实际 Termux 仓库编译 Red／Blue／两版 TEST，检查 BANK0／Bank $0E MAP 余量，使用通关存档副本验证 HM05 闪光、TM50 兑奖、阿罗拉嘎啦嘎啦及地区形态教学。
- [ ] **提交尚未执行**：正式基线是导出记录中的 REF-371 HEAD `58d15635e269d0e5d51365894decc22935002aec`；实际手机 Git 状态以本地核验为准，按模式A先功能后工具审计两次提交。
- [ ] （REF-372 历史）当时 Rock Smash 未实现；现已在 REF-373 中开发。旧存档迁移仍不包含。

---

## REF-371｜联合洞穴 B1F 怪力与 REF-370 工具合并收口（历史已提交）

> 以下为 REF-371 提交之前的历史基线说明，不作为 REF-372 的当前 HEAD：`93f5bb93ac4cd0ace27f70bdb31d164332f3528f`（REF-370 功能提交）；用户撤销后续 `130a87ed` 工具提交，明确要求把这份工具／审计改动与已实测的联合洞穴 B1F 怪力石头合为 **一笔 REF-371 提交**。原 REF-370 CLEAN 章节仅留作历史记录，不再作为当前提交指令。

- [x] 联合洞穴 B1F `(7,10)`：补 Gold 一块怪力石头；复用既有 Strength、碰撞与烟尘；原 5 个 Warp 与其他地图保持不变，未新增道具、NPC、训练师或遇敌。
- [x] 关东 Surf、双地区 Fly 的 REF-370 功能仍由已提交的 `93f5bb93` 保持；撤销的工具审计、负向测试和收口文档纳入本次合并提交，不重复提交这些游戏功能。
- [ ] （REF-371 历史）当时 Rock Smash 仍待决定；现已在 REF-373 使用 `$FB` 实现，未修改旧存档结构。
- [ ] 城都 Fly 左右轴／白银山仍挂起；冰之通路 B2F 已落石首帧延迟保持现状，不修改。
- [ ] 四目标 Red／Blue／TEST ROM/MAP、ROM0≥64B 与旧 SAV 回归仍待用户本地构建和验证。本轮只有源码、静态审计及用户已报告的联合洞穴场景测试。

## REF-370 历史收口记录（非当前提交步骤）

# CLEAN REF-370｜Surf 与 Town Map/Fly 阶段性收口

> 来源：用户导出的 `REF-370D.zip`；分支 `常规功能备份`，正式 HEAD `7a05ed8accf2aab1d3134ed01f176798841ac067`（REF-369），当前 Worktree 包含 REF-370A～D 未提交改动。正式版号整理为 `REF-370@`；本轮 CLEAN 不改变上述已开发的玩法或地图内容。

## REF-369 → REF-370 实际保留的功能

- [x] **REF-370A 关东 Surf 上岸**：跨 Bank 调用后在关东 `.legacySurfTile` 恢复真实前方地形 `C`；关东正常碰撞表、城都水域和特殊水流逻辑不改。
- [x] **REF-370B 关东特殊 Fly 右/左顺序**：按 ROM-1.46 顺序，保留 RPP 独有月见山广场及原解锁位，另设地理锚点索引；普通 Town Map 不改。
- [x] **REF-370C 城都 Fly 上下列表**：湛蓝位于卡吉前，START 和愤怒之湖向下返回索引同步；普通城都 Town Map 的 45 地点顺序已与 Gold 一致。
- [x] **REF-370D 愤怒之湖 Fly 文字**：`Lake of_Rage` 两行显示，规避单行 12 字符越过 11 格窗口。左右轴不修改。
- [x] **冰之通路 B2F 已落石显示延迟**：用户本轮明确要求保持现状；不是 REF-370 的功能修复目标，不再反复添加已证明无效的预刷新。

## 下一阶段：继续山洞（不在本 CLEAN 开发）

- [ ] **建议从黑暗洞穴两片区域开始**：先核查 Gold 的 5 个道具球、1 个隐藏道具、1 名赠送黑色眼镜的 NPC、4 块碎岩石和野生遭遇，再单独决定启用范围。现有 Surf、Flash、Bike、跳崖、洞口、Dig／离洞绳先冻结，不和道具事件混改。
- [ ] **备选：联合洞穴**：现有三层通道已开，Gold 道具／训练家／周五拉普拉斯等另起开发批次，不预先标记完成。
- [ ] **冰之通路额外内容**：Gold 道具、碎岩石、野怪等尚未实施，但当前用户决定冰之通路基础功能阶段性收口，不作为 REF-370 的阻断项。

## 保留的已知风险和 TODO

- [ ] **城都 Fly 左右轴**：目前只有愤怒之湖，与上下列表重复；白银山未开放。用户要求左右先不改，保留现状。
- [ ] **REF-370D 手机画面**：REF-370C 的改动已获用户实测认可；REF-370D 文字越框补丁的独立手机验收没有明确记录，不能视为已实测。
- [ ] **四版本构建/MAP**：Red / Blue / TEST Red / TEST Blue 的新 ROM/MAP、ROM0≥64B 及全 Bank 容量仍需用户构建核实；未由 AI 编译。
- [ ] **旧 SAV**：REF-369A 曾碰到 D855（Fly／Articuno）事件位，历史污染不自动恢复；注意备份。
- [ ] **历史审计冻结**：多份 REF-369 专项工具仍以 `REF-369@` 作固定条件；升级版本后会导致统一入口失败。不得据此宣称新功能坏掉，亦不得把所有其他历史失败都标为无害；详见 `docs/CLEAN_REF370_SURF_FLY_ACCEPTANCE.md`。
- [ ] **各地图全面设备回归**：Surf 海岸、双子岛、Ice Path 四坑四石、关东推石等全组合未完成，不等于本轮静态审计成功。

## 正式提交材料（模式 A，两笔，提交由用户在真实仓库完成）

- 正式 HEAD `7a05ed8a...`，游戏 `REF-369@` → `REF-370@`；累计差异既有运行 ASM 也有 `tools/` 测试/审计，因此拆功能提交、工具/文档提交。
- 01 增量：用户已应用 REF-370D 的工作区 → CLEAN；或 03 全量：确认 HEAD REF-369 → CLEAN，01／03 二选一。随后 02 隔离工具与文档，完成第一笔功能提交；再 `git apply -R 02` 恢复工具与文档，完成第二笔提交。
- 源项目 ZIP 不含 `.git`，当前提供的是可验证的提交补丁及日志，不代表已在用户仓库执行 Commit/Push。

---

## REF-369V@｜玩家踩洞取消门声音效，撤销无效 B2F 预刷新（源码待验收）

- [x] Burned Tower 与 Ice Path 玩家 PIT 复用原黑色换层但绕过 GO_INSIDE/GO_OUTSIDE 门声；保留 Gold skyfall KINESIS/STRENGTH。
- [x] 已确认 REF-369U B2F 提前 `UpdateSprites` 在手机上无效，撤回；保留原存档石头状态同步与洞穴灰紫调色板、黑屏过渡。
- [ ] B2F 已落石头仍晚于玩家落地显示，需要另行定位加载生命周期；Seafoam 独立 HideObject/ShowObject，不推断其首次显示正确。
- [ ] 新版本 ROM/手机、门声与落洞音轨以及 B2F 状态验收；当前保持 REF-369V@ 未提交。

## REF-369U@｜统一玩家落洞黑屏、Gold ICE 石头灰色及下层首帧落石（源码完成／待实测）

- [x] 烧焦塔玩家落洞由旧白屏专用淡入淡出，改成与冰之通路共用普通黑色洞穴过渡；保持 Skyfall 动作和原音效，不新增专用淡入标志。
- [x] `JOHTO_ICE_PATH` 采用既有洞穴夜间 OBJ 调色板；可推动/落下石头使用灰紫色 ROCK，关东同一 sprite ID 的白天色板不受影响。
- [x] B2F 落石从地图加载阶段的事件位同步进一步提前到第一次对象刷新，避免已落下石头在玩家落地后才出现；未落下石头仍不得闪现。
- [x] 加入专项/故障注入源码审计；没有改动烟尘、震动、音效及关东 Seafoam 事件逻辑。
- [ ] 手机验证烧焦塔黑色玩家落洞、B2F 首帧已落石/未落石、ICE 石头调色、4坑+存读档；四目标 ROM/MAP 空间检查。详见 `docs/REF369U_SHARED_PIT_FADE_CAVE_STONE_FIRST_FRAME_DEV.md`。

## REF-369T@｜冰之通路玩家 PIT 视觉／落石首帧／滑冰速度（三项源码修正，待手机验收）

- [x] 四个 B1F 玩家洞口改复用普通洞穴黑色退出/进入淡入，保留已有坠落角色动作；烧焦塔旧白屏行为不变。
- [x] B2F Mahogany 首次呈现前就同步落石事件位，未落石头同时清除当前显示帧和碰撞坐标；保存后零图片 ID 的旧风险仍受保护。
- [x] 自动滑冰按 Gold `STEP_ICE -> fast_slide_step` 使用已有 B 加速分流，目标 60 FPS 时 8 显示帧／格，普通走路、骑车、非 ICE 不变。
- [x] 新增 REF-369T 独立源码门禁和负向测试；详见 `docs/REF369T_ICE_PATH_PIT_FADE_SPRITE_SLIDE_DEV.md`。
- [ ] 四洞落点/首帧石头/滑冰速度真机复测、四版本 ROM/MAP 构建、ROM0/ROMX 安全及旧 SAV 回归；通过前不要正式 CLEAN。

## REF-369S@｜Gold 冰之通路玩家踩洞（本轮开发源码完成，设备验收未完成）

- [x] 四个 B1F Gold PIT 单向传送→ B2F Mahogany 四个真实落点；复用烧焦塔玩家坠洞动画，只在 PIT 启用。
- [x] B2F 落点只接收，防止反向触发／重复传送；原楼梯、四块石头／存档与 Gold 烟尘逻辑保留，烟尘不再调整。
- [x] 增加 Warp、落点、玩家角色碰撞与掉洞动画负向审计。
- [ ] 四坑玩家真机踩洞、B2F 掉落动画与安全落地；四石头、存读档、滑冰、楼梯和 B2F Save 无花屏回归。
- [ ] 四版本 ROM/MAP 重构及 ROM0≥64B、ROMX、旧 SAV 兼容审查；历史冻结测试失败另行确认。

## REF-369Q@｜Gold 烟尘石头对象跟随修复（开发态）

城都怪力烟尘现在记录推动开始时的石头编号及方向，在动画存续期间依据同一石头的实际屏幕坐标更新；石头进入洞口隐藏后定格最后位置，不再采样玩家方向键，也不提前锁在目标洞口。保留关东去闪白、文字提示、震动、存档与碰撞。源码实现待ROM/手机与Gold视频复测。

## REF-369P@｜落洞消息与临时烟尘清理（开发态）

[x] B1F 落洞文字改走 `DisplayTextID` 对话生命周期：地图文本 ID5 在 4 个石头对象之后，等待 A/B 并在关闭时恢复地图/精灵，避免 START 叠加旧文字。 [x] START 入口及落洞文字前清理临时烟尘。 [x] 烟尘从接受推石起产生，缓存目标格坐标，不再跟随已隐藏的石头。 [ ] ROM/MAP、手机确认文字提示、菜单烟尘残留、Gold 烟尘逐帧一致性仍需验收；玩家踩洞功能未开放。

## REF-369O@ | Gold 推石到坑即时衔接 / 音效 / 烟尘寿命（开发态）

[x] 核查 RPP 60FPS 石头移动需要约 32 显示帧（16 个 30Hz 逻辑步），并确认 DelayFrames 只刷新 OAM、不推进 NPC 移动；因此移除旧有人工阻塞等待，改为在 NPC 真正完成后立即处理 PIT；Gold 烟尘 2×移步时长对应 64 显示帧，修复此前 32 帧提前消失；烟尘动画相位按 30Hz 逻辑步换算为每四显示帧变换；城都不再额外播放 RPP `SFX_CUT`，保留普通推动和落洞各自的 Gold Strength 音效，关东仍保留原调用。**[ ] 手机／模拟器逐帧＋音轨验收未完成**；尚未声称全部 Gold 特效精确一致，也不更改 Gold 已对齐的落洞震动。见 `docs/REF369O_GOLD_PUSH_DROP_TIMING_AND_SOUND_DEV.md`。

## REF-369N@ | Gold Strength 四象限烟尘源码修正（开发态）

[x] 对照 Gold 原版 FacingBoulderDust1/2，修复城都 1×8×8 错误烟尘为 4×8×8 组成 16×16，并修正两帧切换起始相位；[ ] ROM/MAP、普通推动与落洞后烟尘手机逐帧验收；[ ] 多石头连续推动与设备回归。关东去闪白和冰之通路震动保持不变。见 `docs/REF369N_GOLD_STRENGTH_FOUR_QUADRANT_DUST_DEV.md`。

## REF-369M@ | Gold Ice Path dust palette and isolated 2px earthquake (development)
[x] Correct Johto transient dust CGB palette index from 7 (rock) to 5 (Gold EMOTE / RPP EMOJI); keep Kanto quiet legacy animation untouched. [x] B1F `earthquake 80` now uses isolated 16-step +/-2px SCY quake and 16-frame static wait, with exact pre-quake pause and immediate stone hide from prior versions preserved. [ ] Gold-vs-device frame/palette comparison; [ ] ROM/MAP checks, save/strength/Kanto acceptance. No AI ROM build/Commit/Push. See `docs/REF369M_GOLD_DUST_PALETTE_ICE_QUAKE_DEV.md`.

## REF-369K@ | Ice Path B1F palette flash suppression (development)

[x] REF-369L: Johto Strength now uses Gold's original two-frame dust art with independent frame lifetime; Kanto Strength no longer toggles global `rOBP1`. [ ] Gold exact dust timing, sprite palette, multi-push overlap, phone/ROM/MAP acceptance remain unverified. [ ] Gold earthquake amplitude/cadence and player PIT remain separate. No commit. See `docs/REF369L_JOHTO_GOLD_STRENGTH_KANTO_QUIET_DEV.md`.

## REF-369J@ immediate Gold stone disappearance (development)
Four B1F boulders now set rendered frame C1x2=$ff immediately after a confirmed PIT hit, in addition to existing C2x4/x5 off-map coordinates, before pause/SFX/quake. Gold reference `maps/IcePathB1F.asm` does `disappear` before `.FinishBoulder`; REF-369I previously only changed map coordinates, so OAM could display the stone during wait/quake. This change preserves C1x0 nonzero picture IDs (REF-369E) and existing saves. Static tests cannot replace device verification. Generic dust flicker, exact quake pacing/amplitude, player PIT and four-hole completion remain open.

## REF-369I@｜Gold 冰之通路落石震动节奏校正（开发候选）
Gold `pause 30` 在脚本解释器中为 60 显示帧；`earthquake 80` 是打包参数 `$50`，其低六位规定 16 步震动＋16 步静止，高两位规定幅度 2，并非 80 步连续震动。已把此前五次 16 步震动改为一次，随后静止 32 帧；保留落洞一次性触发、存档状态和碰撞。复用 Burned Tower 震动的幅度与 Gold 仍可能略有差异；需手机比对，未编译 ROM。旧 TODO 的通用怪力推石闪白／烟尘问题仍独立待办，禁止一并改通用 OAM。详见 `docs/REF369I_ICE_PATH_GOLD_QUAKE_TIMING_DEV.md`。

## REF-369H@｜冰之通路 B1F 推石撞固定岩石（开发态）
用户手机截图确认 REF-369G 可推动石头能与固定岩石/墙体重叠。根因是 stock `GetTileTwoStepsInFrontOfPlayer` 的 D/E 只代表前方一格（当前石头位置），旧 Ice Path 包装误当二格目标，导致所有源石头 FLOOR 格被误判为合法推动。现在根据 `$ffdb` 朝向再推进地图坐标一格，才查 Gold WALL/FLOOR/ICE/PIT；保留 sprite 碰撞、已满坑禁止、存档位、落洞演出，玩家 PIT 仍关闭。新增 20×36 四方向逐格参考检查、墙/边界/坑专项与负向故障注入；详见 `docs/REF369H_ICE_PATH_PUSH_TARGET_COLLISION_DEV.md`。待新版 ROM 手机验收。

## REF-369G@｜冰之通路四块怪力石头落洞反馈（开发态）
以 Gold `IcePathB1F.asm` 原版石头落洞演出为依据，补上四块石头落入未填 PIT 后的 30 帧停顿、Strength 音效、80 步地震和文字提示，继续保留独立 PIT/石头事件位、源图隐藏与下层静态落石显示。REF-369E 保存花屏修复和 REF-369F 边界修复不变；玩家踩洞仍封闭，四块石头完整实机碰撞和落洞流程仍需测试。详见 `docs/REF369G_ICE_PATH_BOULDER_FALL_FEEDBACK_DEV.md`。

## REF-369F@｜修复冰之通路外围岩石边界（开发态）
按 Gold 地图属性核对，B1F 与 B2F Mahogany 地图对象边界块应为 `$19` 岩石，却被早期 REF-367K/368A 误设成 `$09` 地面。只修正两处 Border Block，保留 REF-369E 隐藏精灵修复、不动 `.blk`、Save、事件位、碰撞及 BANK0；新增五层及负向审计。详见 `docs/REF369F_ICE_PATH_GOLD_BORDER_CORRECTION_DEV.md`。用户已确认 REF-369E B2F 保存后不再花屏；本轮地图边界仍需手机验收。

## REF-369E@｜冰洞 B2F 保存返回隐藏落石精灵 ID 修复（开发态）
撤销 REF-369D 无实机效果的 Save 返回图块重载；修复 B2F 四块未落石头（及 B1F 已掉落石头）将 Sprite ID 写 0 的逻辑。由于 HOME CloseTextDisplay 后的 InitMapSprites 会读取全部对象图片 ID 并减一，零 ID 下溢到 $FF 越出 SpriteSheetPointerTable。仅用非地图坐标 $FF/$FF 隐藏，保留合法 SPRITE_BOULDER 图片 ID 与分配槽，事件位及碰撞策略不变。尚须手机复测，不能宣称花屏已修，详见 docs/REF369E_ICE_PATH_HIDDEN_SPRITE_RELOAD_DEV.md。

# REF-369D@｜保存后花屏当前复测阶段

- [x] 用户新版 `67695.mp4` 证实 REF-369C Save 后花屏仍存在；此前“重载 helper”修复不在 Save 的实际返回路径上。
- [x] REF-369D 把仅 Ice Path 的现成 tileset reload 接到 `StartMenu_SaveReset` 的 Save 返回路径，移除 REF-369C 无效的旁路分支。
- [x] 新增真实控制流 gate 与对“错误入口修复”的故障注入，用于避免源代码看似存在但实机根本不运行。
- [ ] **手机实测必需**：确认版本 REF-369D，B2F Save → 返回地图立即不花屏，移动/楼梯/重启存档/普通地图保存。
- [ ] 用户本地核验 4 ROM 构建与最新 MAP ROM0≥64B；AI 不自行编译、提交。
- [ ] 前版 REF-369B 事件位旧档风险及 Strength/PIT WIP 均保持原样，不算验收完成。

详见 `docs/REF369D_ICE_PATH_SAVE_LIVE_RETURN_DEV.md`。

## REF-369C｜保存后花屏（待手机验证）

- [x] 根据 REF-369B 视频复现证据，恢复 START Save 后缺少的 Ice Path 图块图形重载（限 Ice Path/Save 的 full-restore 关闭路径）；采用 ROMX helper，调用现有 `ReloadTilesetTilePatterns`。
- [x] 门禁验证补上地图范围、图鉴菜单偏移、full-restore HOME tail、原 SRAM Save 路径及 LCD 安全图块载入；包含 10 项故障注入检测。
- [ ] 用户在新版 ROM 实测 Ice Path B2F 保存立刻返回地图，并测试 B1F/1F、重启读档和楼梯；无／有图鉴菜单分别关注索引 3/5。
- [ ] 手机确认修好前，不清理／提交；REF-369B 的旧 D855 风险、石头 PIT WIP、玩家 PIT 未启用均保持。

# REF-369B@｜分阶段开发：第一阶段存档事件位隔离

[x] D852–D855 全位所有权清查与命名；[x] PIT flags 改到 D852 bits 2–5；[x] 迁移签名 D852 bits 6–7；[x] D853 bits 4–7 保留为源石头状态；[x] 一次性迁移保留 Seafoam／Ice Path escape bits、不触碰 D854/D855；[x] 新增静态审计、错误注入与 65,536 组字节模型测试。

[ ] **WIP：**四块石头推行和完整碰撞；[ ] 石头落洞；[ ] B2F 落石显示/读档；[ ] 玩家 PIT 传送与动画；[ ] 旧 REF-369A 存档 D855 人工恢复评估；[ ] ROM/MAP 与手机实测。以上功能代码保留，但不视为本阶段已完成。

详见 `docs/REF369B_SAVE_FLAG_ISOLATION_STAGE1.md`。

## REF-369A@｜历史 WIP 代码（未验收）

[WIP] 四块石头对象、Strength 接线、碰撞、石头 PIT 与 B2F 显示代码保留；不代表功能已完成。用户反馈已发现推石碰撞、落洞、玩家 PIT 和存档显示问题，需在 REF-369B 后续阶段逐项修复与实测。REF-369A 的 D855 存档位错误已由 REF-369B 第一阶段隔离；玩家 PIT 仍关闭。详见 `docs/REF369B_SAVE_FLAG_ISOLATION_STAGE1.md`。

# CLEAN REF-368｜冰之通路五层及冰面滑行动画正式收口（Git 双提交材料）

- 基线：`常规功能备份`／`cd88452a05e9399b469f12fe2c6c89dd532dfcfb`（正式 REF-367）；最新用户上传 `REF-368G.patch` 工作区，目标正式游戏版本 **REF-368@**。
- 五层 Gold 冰之通路、70 张活动图、188 条方向 Warp；保留楼梯、跳崖、洞穴逃离、合法地面自行车、自动滑行以及步行滑行固定脚步帧。额外保留用户手机工作区五处 `jr`→`jp` 跳转修正，绝不回退到上轮 AI 版本。
- **骑车边界明确保留**：ICE 上不能新上车；已骑车从 FLOOR 进入 ICE 仍保持骑行，不会自动下车（当前自定义策略，不等于 Gold 原版严格 DUNGEON 下车规则）。用户观察到骑车动画并表示可接受；如需强制下车应另起运行代码开发与手机复测。
- **尚未完成**：Strength 推四石头、PIT 四落洞、碎岩、道具、NPC 等；无本轮四版本 ROM/MAP 和 ROM0 空间证据，不宣称冰洞所有玩法或全量历史审计已经完成。
- 累计未提交变更既有游戏功能又有 `tools/` 审计/测试，按最新规范 **模式 A**：单一 ZIP 内三份补丁、两份日志；01（已安装用户 REF-368G → CLEAN）与 03（干净 REF-367 HEAD → CLEAN）互斥；再用 02 暂时撤回工具/文档进行功能提交，反向恢复 02 后提交工具/文档。Git Commit/Push 由用户自己执行。
- 详细基线、测试命令、历史失败、实测边界与交付步骤见 `docs/CLEAN_REF368_ICE_PATH_SLIDE_FINAL_ACCEPTANCE.md`。

# REF-368G@｜冰之通路滑行固定脚步姿势
[x] 五层自行车复核：818/251/44/36/75 个 Gold FLOOR 可新上车格，673 ICE 格不允许直接上车；[x] 步行滑行时固定脚部帧，保持方向与正常地图移动；[x] 已骑车状态保留原骑车动画；[x] 47 条相关测试与 Gold ICE/Bike 静态门禁通过。[ ] RGBDS 四版本 ROM/MAP、ROM0≥64B 与手机逐帧验收；[ ] B1F Strength 四石头 + PIT；[ ] 历史迁移审计 35 项失败继续梳理；[ ] CLEAN 提交。详见 `docs/REF368G_ICE_PATH_SLIDE_FIXED_POSE_DEV.md`。

# REF-368F@｜冰之通路连续滑行接入（仍为开发候选）
[x] 五张活动地图真实步进完成后才记住 ICE 方向、帧间强制保持朝向；[x] 撞墙/NPC/石头停止滑行、换图/战斗/脚本安全清零；[x] 跨 Bank 坐标 ABI 防护、浮动 ROMX 驱动；[x] 157/157 冰洞回归，当前静态门禁前16组通过。[ ] B1F Strength 四石头 + PIT；[ ] RGBDS 四版本 ROM/MAP、ROM0≥64B、手机冰面/楼梯/跳崖实测；[ ] 旧迁移审计 35 项失败；[ ] CLEAN 提交。详见 `docs/REF368F_ICE_PATH_LIVE_AUTO_SLIDE_DEV.md`。

## REF-368D｜B1F 楼梯／跃崖／山洞通用动作修复
[x] 第八梯 Gold `(11,27)`、正确唯一对象、碰撞放行以及原第七梯不变；[x] Ice Path 两图全部十个方向 HOP 的公共移动入口；[x] 五图自行车公共入口；[x] 两侧洞口源记录与 Dig/逃洞绳安全出口；[x] 152 Warp/Field entry 静态门禁、15 条新回归与故障注入。[ ] 用户四版 ROM/MAP（ROM0≥64B）、楼梯、跳崖和两侧退出的手机实测；[ ] ICE 自动滑行、四块 Strength 石头和 PIT、碎岩/道具/NPC/剧情；[ ] 历史冻结审计继续清理；[ ] Commit/Push。见 `docs/REF368D_ICE_PATH_STAIR_HOPS_FIELD_FIX.md`。

## REF-368C｜冰之通路五张 Gold 地图全部接入（开发态）
[x] B2F Blackthorn ID97、两对双向梯、定向 HOP/UP_WALL 碰撞、70 图/188 Warp；[x] 新地图 152/152 Warp/入口检查与 48 相关测试；[ ] 旧迁移门禁 35 条冻结失败／旧全套 83 条测试失败待分步梳理；[ ] 冰面持续滑行、Strength 推石/PIT 与来源传送；[ ] RGBDS 四版本、MAP ROM0≥64B、手机往返/碰撞实测；[ ] 用户自行 Git Commit/Push。详见 `docs/REF368C_ICE_PATH_B2F_BLACKTHORN_FINAL_MAP_DEV.md`。

## REF-368B｜冰之通路第四层 B3F 候选
[x] B3F ID98 地图、普通步行及 B2F Mahogany 双向梯子；[ ] 手机 RGBDS 四版本构建／MAP ROM0≥64B／实际两向楼梯、存档和图块体验；[ ] B2F Blackthorn ID97 与其未接楼梯；[ ] Strength、PIT、ICE 滑行、B3F Rock Smash／道具。详见 `docs/REF368B_ICE_PATH_B3F_FOURTH_FLOOR_DEV.md`。

## REF-368A｜冰之通路 B2F Mahogany 单区开发候选
[x] B2F Mahogany ID96 与 B1F 两向楼梯已接入候选；[ ] 手机 RGBDS 0.5.2 四版本编译和 MAP ROM0≥64B、旧模拟器缓存重载、两向楼梯实测；[ ] B2F Blackthorn ID97、B3F ID98；[ ] Strength 四石头、PIT 到达点与滑冰另批施工。
详见 `docs/REF368A_ICE_PATH_B2F_MAHOGANY_WALK_STAGE.md`。

# CLEAN REF-367｜冰之通路 1F 与 B1F 分层收口（正式提交材料）

- 上次已确认正式 HEAD：`a95ac8d1ddaf47575bc4f08935033d014bfa58cf`（分支 `常规功能备份`，显示 `REF-366@`）。当前开发候选 `REF-367M@`，正式清理目标 `REF-367@`。游戏运行 ASM 与地图数据均不重新设计，只去掉开发版字母。
- 67 张活动地图、180 条注册 Warp；冰之通路 1F / B1F（ID70 / ID95）、两组双向楼梯、两处室外出入口、Gold 专用图像与地点牌、合法地面自行车、四块静止可见石头与安全对话纳入本次收口。
- **明确未完成**：B2F 两区／B3F 尚未活动；冰面按普通步行；四块石头不可推动；四个 PIT 和 B2F 两处楼梯封闭；Rock Smash、NPC、野怪、剧情不做。用户反馈通过金手指穿过石头检查其他区域未见异常，不等于正常怪力流程已经验收。
- 游戏运行变化仅正式版本标签；工具方面更新冻结在 65/172 的黑暗洞穴全局数量合同至当前 67/180，保留逐格/方向/跃崖/Field Move 审计，并增加故障注入。更早迁移工具仍含多个旧里程碑断言，真实失败与缺少的 ROM/MAP 必须记录，不能宣称全绿。
- 累计未提交改动涉及游戏与 `tools/`，因此按模式 A 两次提交：清理增量 `01`（REF-367M→CLEAN）或 HEAD 累计 `03`（REF-366→CLEAN）二选一；再用 `02` 从 CLEAN 临时撤下工具与文档提交游戏，反向恢复 `02` 提交工具。AI 不编译 ROM，不 Commit/Push。
- 验收边界、工具命令及操作顺序见 `docs/CLEAN_REF367_ICE_PATH_1F_B1F_FINAL_ACCEPTANCE.md`。

## REF-367M：冰之通路 B1F 固定石头误入宝可梦中心对话的修复（待设备验收）
- 根因：REF-367L 的四个 `STAY, NONE` 静止石头采用文本索引 `$1..$4`，但 `JohtoIcePathB1FTextPointers367K` 原来是空表；按 A 触发 `DisplayTextID` 会将随后的对象/路由字节误读为文本指针，可能打开完全无关的 Heal/Cancel 宝可梦中心菜单。
- 只新增四个同 Bank 的合法文本指针，统一指向有限的普通提示 `A heavy boulder. / It won't budge.`；保留四个可见对象、固定格子硬阻挡、两组 1F↔B1F 双向楼梯及原版 Warp 编号。
- 不给石头设置 `BOULDER_MOVEMENT_BYTE_2`，所以不会被 `HandleBoulderInteraction` 识别成可推的怪力石头；本次不开放 Strength、滑冰、PIT、B2F。
- 新增长度及同 Bank ASM 断言，B1F 源码门禁检验四个文本索引、有效文本终止、同 Bank 与普通文本初始化；新增漏指针、错指针、无终止符、跨 Bank 保护缺失、提前启用怪力等负向用例。此前只查碰撞和可见石头，完全没有审计对象文本索引。
- ROM 替换后模拟器中已加载的地图对象/文本指针 WRAM 可能仍保留旧内容；应先在室外普通存档，再用新 ROM 进洞，或退出并重新进入地图；不将此误认为补丁自动刷新内存。本批未增加自动热重载逻辑。
- 仍须由用户用 RGBDS 0.5.2 完成 ROM 编译/MAP ROM0≥64B 与手机 A 键交互、两组双向楼梯、石头阻挡、出洞验收；本轮不 Commit/Push。

## REF-367L：B1F 空气墙可视化已修，怪力推动仍待施工
- REF-367K 在 Gold B1F 四个固定石头坐标 (11,7)/(7,8)/(8,9)/(17,7) 提前实施硬阻挡，未生成对应可见对象，导致手机上看到无遮挡地面却撞墙。
- REF-367L 仅新增四个原版 SPRITE_BOULDER 静止对象，保持原版坐标及已有硬阻挡；未启用 Strength 推动/落洞和滑冰。专项审计增加对象数、坐标与阻挡一致性反向测试。
- ROM 编译、MAP ROM0≥64 B、手机显示与楼梯返回仍必须由用户验收。

## REF-367K｜Ice Path B1F 分层验收任务
- Ice Path ID95 B1F（10×18 block／20×36 8x8 格）开放 Gold 资源、独立碰撞、Ice Path B1F 地点牌，1F ↔ B1F 两组 Gold LADDER 双向传送（1F #3/#4；B1F #1/#7），保持 Gold ordinal。
- B1F 四个 PIT、两处 B2F 楼梯保持封闭；四处 Gold Strength 石头坐标作为固定阻挡，暂不生成可推动对象。ICE 仍普通行走。ROCK SMASH、剧情、NPC、野怪未启用。
- 待用户 RGBDS 0.5.2 四版本编译、MAP ROM0≥64 B 与手机双方向楼梯/阻挡验收，不 Commit/Push。

## REF-367J｜本次只处理 Ice Path 1F 楼层与自行车（开发期，待手机验收）
- [x] 冰之通路 1F（Stable ID70）地点牌沿用关东 `wMapNameSignFloor`，明确显示 `Ice Path 1F`；地图身份、Town Map 名称、Warp 均不变。
- [x] `IsBikeRidingAllowed` 对 ID70 新增独立分派：新上车仅允许 Gold `FLOOR` 和 `WARP_CARPET_DOWN` 格，冰面／墙／梯／跳崖不允许在该格新上车；已有骑车状态跨入洞穴维持。当前冰面仍普通行走，**未启用自动滑行**。
- [ ] **延期、已记录但本轮不改**：联合洞穴 1F/B1F/B2F、呆呆兽之井 B1F/B2F、烧焦塔 1F/B1F 的城都地点牌楼层标记。冰之通路 B1F/B2F（两张区域）/B3F 楼层标记待各层真正激活时再单独接入。黑暗洞穴两区域同层不加楼层；宝可梦中心保持所属城市名。
- [ ] 1F 手机待验：新 Red/Blue/TEST 构建及 MAP（ROM0>=64B）、Ice Path 1F 牌、合法 FLOOR 上下车、ICE 格无法新上车、已骑车进洞后图像正常、原路退出与楼梯封闭；本批不接 B1F、滑冰、Strength、Rock Smash、NPC、遭遇、剧情。

## REF-367I｜Ice Path 1F RGBDS tilepal 宏缩进修复（2026-11-11，待手机构建验收）
- 本轮 Red 构建日志确认 `color/tilesets/johto_ice_path_1f.asm:4` 的 `tilepal` 顶格导致 RGBDS 0.5.2 报 `syntax error, unexpected number`；`map_palette_assignments.asm:59` 的长度断言是前一条宏调用无法展开的连带失败。
- 只给第 4 行补充缩进，**不改 96 项调色值、Palette Sets、图像、Tile ID、地图碰撞、Warp、地点牌或普通行走行为**。游戏候选 `REF-367H@` → `REF-367I@`。
- 旧冰洞审计通过 `strip()` 丢失行首空白，无法发现非法宏；新增对原始 ASM 行的未缩进 `tilepal` 检查，并新增缺缩进故障注入用例；仍不能代替 RGBDS 真正汇编。
- 依项目要求开发期交一个 ZIP 严格含 01 增量（已应用 REF-367H）与 02 全量（干净 REF-366 HEAD `a95ac8d1ddaf47575bc4f08935033d014bfa58cf`），二选一且不可叠加。无新 ROM/MAP、无手机验收，不执行 Git Commit/Push。


## REF-367H｜Ice Path 1F 画面调色与地点牌修复（待设备复测）
- REF-367H 门禁收口：统一 `tools/validate_current_project.py` 现将 Ice Path 1F **实际调色表/图块/地点牌检查**与地图名审计提前到旧 Dark Cave 冻结合同之前；`tools/johto_surf_coverage_audit.py` 支持从 `maps/johto_ice_path_stage/` 读取真实活动 `.gold.blk`，避免新地图目录使主审计崩溃。新增缺字段、错调色和错名称的负向测试。
- 根因一：Tileset ID41 已活动，但 `MapPaletteSets`/`MapPaletteAssignments` 都只到 ID40；`LoadTilesetPalette` 按 `$60 * 41` 读取越界调色分配，地图图块和颜色显示错误。新增 Gold 原版 `ice_path_palette_map.asm` 的 96 项、独立 CAVE 调色 8 项，更新两张表的长度 ASSERT，不改 1F 的 Gold 图形原始字节、块表或地形碰撞。
- 根因二：`engine/overworld/map_name_sign.asm` 未分派稳定地图 ID70，落回 `.JohtoUnknownName` 显示 Johto；新增 Ice Path 专用地点牌字符串，独立于已存在的 Town Map 名称。
- 旧 `tools/johto_ice_path_1f_367e_audit.py` 只查 GFX/Block/表注册与 Warp，没有验证真正的 CGB palette index 上界或地点牌的运行分派。本次加 Gold 96 项逐格调色、完整运行索引长度、地点牌路径及负向破坏检测，并复用既有统一验证入口。
- 仍只开放 1F 普通行走与两处室外出口。滑冰、B1F 楼梯、Strength、Rock Smash、NPC、野生遭遇和剧情不做；本轮未构建 ROM、未确认新 MAP 空间、未做手机复测、不 Commit/Push。版本为 REF-367H@ 开发测试版。

## REF-367G｜1F 编译语法修复（开发候选，待用户 RGBDS 验证）
- 修复 `engine/johto_pilot_runtime.asm` 第 2079 行未加 `;` 的普通说明文字：`(17,3)/(17,31) are WARP_CARPET_DOWN;` 被 rgbasm 当指令解析，产生 `syntax error, unexpected (`。现只加注释符号，**不改 Warp、地图、冰面、碰撞、到达动作和地下层封闭行为**。
- 将游戏版本标签由 `REF-367F@` 变更为 `REF-367G@`，便于区分此前不能汇编的开发 ROM；不升级正式 Git 版本号（仍以 REF-366 HEAD 为基线）。
- 在 `tools/asm_symbol_preflight.py` 加入对行首裸 `(` 的保守静态检查，并用错误注入测试证明漏写 `;` 会被拦截。此前的检查只管局部标签，**不会识别这种 RGBDS 语法问题**；静态通过不等于完整汇编成功。
- 本次未自行编译／链接 ROM。用户须重建 Red/Blue/TEST 与新 MAP，核对 ROM0 余量，再进行 REF-367F 既定的 1F 双室外入口、普通步行与两处楼梯封闭验收。Rock Smash/Strength/自动滑冰仍不启用。

## REF-367F｜Ice Path 1F 单层普通行走开发候选（尚待 ROM/手机验收）
- **本批只激活 1F ID70**：66 张活动地图／176 条注册 Warp，游戏标签 `REF-367F@`；独立 Gold 图块、Block、40×36 角色数据、Header、Town Map 和背景音乐已接线。**冰面 234 格暂按普通可走地面**，不启用自动滑行或此前暂存的滑行状态机。
- Route44 洞口 `(56,7)` ↔ 1F `(4,19)`；烟墨市 `(36,9)` ↔ 1F `(36,27)`，室外出洞自动向下走一格；两个 B1F 楼梯（Gold #3/#4）保持 `$ff` 封闭，ordinal 不压缩。两片 1F 区域无法直接互通，不能虚构新通路。
- **本轮不做** B1F/B2F/B3F、滑冰、Strength 推石、Rock Smash、NPC、野怪、剧情和物品；Dig／离洞绳未专门开放，不能把不支持写成已验收。
- 构建需用户本机 RGBDS 0.5.2 四版新 ROM/MAP 与 ROM0≥64 B 复查，手机实测双洞口正反往返、退出迈步、正常步行、楼梯封闭。此前的 REF-367A-E 是历史资源和机制准备，并非 ROM 已运行。

# REF-367E｜Ice Path 1F 按楼层开发（未激活的 Gold 资源/运行骨架）
- [x] 仅 1F：固定 Gold 96 tiles／64 metatiles、独立 20×18 运行块、40×36 角色、12B Header 与 4 个源 Warp 的原始 ordinal；#3/#4 B1F 楼梯保留封闭；原有 1F 图面不变。
- [x] 1F 映射/渲染资源及 Warp 否决式检查加入 `tools/validate_current_project.py`；负向测试覆盖图像损坏、室外落点偏移、提前放开未完成楼梯。
- [ ] **下一批仍只做 1F**：把独立 Gold ICE_PATH tileset 注册、图块加载、有效 WRAM 滑冰方向与玩家真实步进接入。未通过图像/滑行/门口/载入验证前不打开 Route44/Blackthorn 两入口。
- [ ] 1F 单层两端不可直接互通，**须经 B1F** 才能贯穿。暂时不要求 1F 单层 Route44→Blackthorn 直接通行，不私改 Gold 地形。不做 B1F Strength/PIT；后续逐层施工。
- [ ] 游戏仍 REF-366@、65 活动地图、172 Warp；不要把资源审计通过当作手机可玩。Rock Smash、NPC、遭遇、剧情和物品事件继续暂缓。

# REF-367D｜原生 ICE 滑行状态控制（仍不开放）
- [x] 原生 ASM 保存/恢复方向的纯寄存器状态控制接口；只在实际走完一格 ICE 后才可记录朝向，已保存朝向会覆盖冰上转向，碰到墙解除，非法地图/方向清零。
- [x] 对 3,060 格 × 四方向执行 ASM 分支审计，添加错误注入测试并接入统一项目验证入口。
- [ ] 完成安全 WRAM 存储选择与实际步进/输入/切图/Continue/脚本调用链，然后才可将本 ASM 加入 ROM。不要占用 `wUnusedD71F`，它被道具代码使用。
- [ ] 接入五张图图形、Strength 四石头/PIT、22 Warp、楼梯及双室外出口，完整验收后才开放。Rock Smash、NPC、剧情、遭遇暂缓。
- [ ] 仍显示 REF-366@、65地图/172 Warp，不自行 RGBDS 构建、Commit/Push。`docs/REF367D_ICE_PATH_NATIVE_SLIDE_HEADING_DEV.md`。

# REF-367C｜冰之通路原生地形探针（未链接 ROM）
- [x] 使用 Gold 角色表在 LR35902 原生 ASM 做步行/冰面/上下方向墙/跳崖方向/PIT 前进判定，原有 Python 模型不代替 ASM 代码；两个功能入口暂不进入 `main.asm`。
- [x] 新增解释器运行真实判定分支并逐格对照五图、四方向；新增错改冰面/方向/非法指令/提前 INCLUDE 负向测试，已接入统一验证入口。
- [ ] **真实游戏下一阶段**：方向惯性和逐帧运动接玩家输入，处理状态/动画/图形；Strength 四石头和 PIT 单向落洞 + B2F 落石，五张地图 Header/Warp/外部入口/回程、安全存档与 Gold 图块/调色全部完成后才开放。
- [ ] 依然 REF-366@／65活动图／172 Warp，禁止把本轮当作 REF-367 可玩版。Rock Smash/NPC/遭遇/剧情暂缓。详见 `docs/REF367C_ICE_PATH_NATIVE_STEP_DEV.md`。

# REF-367B｜冰之通路机制执行规格（暂不激活）
- [x] 已生成五张 Ice Path runtime block grid；与 Gold 原 `.blk` 逐字节一致、未错用 RPP ICE_CAVERN 图块。
- [x] 编写并测试五张地图的独立宽高 Gold 8x8 碰撞 role 查询 ASM 草案（**未 INCLUDE / 未 RGBDS**）。
- [x] 建立真实角色数据驱动的 ICE 滑行、DOWN-only 地毯、B1F 四处 PIT 单向落地到 B2F ICE、Strength 推石落洞的独立动作状态模型；加入强制验证入口与错误注入测试。
- [ ] 尚未实现游戏中的逐帧 ICE 滑行、PIT 掉落、Strength 事件与存读档、画面图块载入／调色、所有 Warp、出洞自动迈步及 Dig/离洞绳；不可提前激活五张地图。
- [ ] 当前游戏保持 REF-366@／65 活动地图／172 Warp，不制作 CLEAN、ROM/地图实测未完成；Rock Smash 等非本期内容继续排除。`docs/REF367B_ICE_PATH_MOVEMENT_SPEC.md`。

# REF-367A｜Ice Path 五图 Gold 原始资源前置（尚未激活，待运行机制）
- [x] 以正式 REF-366@、HEAD `a95ac8d1ddaf47575bc4f08935033d014bfa58cf` 开发；Gold 五个 `.blk`、独立图块/64 metatile/碰撞定义及 3,060 格角色表已加入工程暂存目录，记录 22 Warp 和室外两入口；有完整哈希合同及负向检查。
- [ ] **还没有运行图和可玩的 REF-367 ROM**：活动仍 65 图，注册 172 Warp，游戏仍显示 REF-366@；必须后续实现冰面连续滑行、4 PIT/4 对应 B2F 落点、4 Strength 石头、独立 Gold 图块和调色板，最后才允许同时开放全部五图与 Route44/Blackthorn 出入口。
- [ ] 不做 NPC、野怪、剧情、物品球及 B3F Rock Smash；**不能因 Rock Smash 延期而删掉 B1F 必须的 Strength**。后续所有入口需逐端验证 Warp、自动迈步、Bike/Dig/离洞绳和存档，并用四版新 ROM/MAP/实机确认。详见 `docs/REF367A_ICE_PATH_RESOURCE_STAGE.md`。

# CLEAN REF-366｜联合洞穴 B1F ⇄ 阿露福遗迹两洞口（待用户正式提交）
- [x] REF-366A 候选两对双向 Warp 与外部安全自动迈步保持不变，正式版本号 `REF-366@`，活动地图 65，方向 Warp 172。
- [x] 游戏变更与工具/审计变更隔离成两笔提交范围；本地只准备补丁和中文提交日志，不替用户 Commit/Push。
- [x] 清理文档记录用户“已经能进入”的手机反馈；**未证明**全部两对 Warp 正反向、ROM/MAP 和所有旧动作已验收。
- [ ] 用户本机 Red/Blue/TEST Red/TEST Blue 构建和同版 MAP（ROM0≥64 B）、两个侧口双向及自动下迈、南北区域限制、旧 B1F 楼梯／Surf／Bike／Save→Continue 回归。
- [ ] Rock Smash、野外遭遇、NPC、剧情、道具仍排除本期；遗留主迁移及全仓库旧冻结测试失败单独维护，不为凑绿改动洞穴功能。

# REF-366A｜联合洞穴 B1F 阿露福遗迹侧双洞口（开发中）
- [x] Gold B1F #1 (3,3) ↔ Ruins #7 (6,19)、B1F #2 (3,11) ↔ Ruins #8 (6,27) 的两对双向 Warp 已接入 RPP；外口 CAVE STEP_IN、内口 DOWN-only；外口着陆自动下移一格，洞内着陆地毯停留。
- [x] 保留65活动地图、扩到172登记方向 Warp；未触及 Cave 核心碰撞和 ROM0。
- [ ] 用户 Red/Blue/TEST 新 ROM/MAP + 手机上、下两口独立出入、错误方向、不自动弹回、B1F→1F/B2F 原楼梯、Surf、Bike、Save/Continue。
- [ ] 完整工具回归和其他历史审计失配仍需确认；Rock Smash、NPC、剧情、遭遇暂缓。

# CLEAN REF-365｜黑暗洞穴地图与工具审计正式收口（准备双提交，2026-11-10）
- [x] 保留已由用户反馈正常的 REF-365C 洞内出入口与 Bike 游戏行为，正式版仅换成 `REF-365@`；65 活动图、168 注册 Warp，Rock Smash 继续延期。
- [x] 将黑暗洞穴 8 条进出方向、Gold 双图地形和公共 Bike 入口及到达自动迈步的强制检查统一纳入工具，故意删除分派／迈步／安全落点时测试应失败。
- [x] 累计既含游戏也含工具修改，按模式 A 分成游戏功能与工具审计两笔提交；`01` 基于 REF-365C 游戏候选但**尚未应用新增工具门禁**的工作区，`03` 基于 REF-364 HEAD。
- [ ] 用户自己验收四版新 ROM/MAP（ROM0≥64B），逐入口 Dig／离洞绳、旧档 Save/Continue、Flash／Surf／跳崖和跨图；当前证据仅覆盖用户反馈的洞内 Warp 和 Bike。
- [ ] 原强制迁移审计尚有 15 项旧版合同失败；全仓库 pytest 另有历史失配，已在正式验收文档列明，不能伪称全绿。
- [ ] 用户自行按文档安装 3 份补丁中的正确路线并执行两笔 Git Commit，未授权 AI 代提交；Rock Smash／NPC／遭遇／剧情另行开发。
# REF-365C｜Warp 到达与 Field Moves 入口强制审计（工具阶段）
- [x] 将 `johto_warp_field_entry_gate.py` 纳入 `validate_current_project.py`；冻结 REF-365C 的 65 图、168 Warp 历史库存，后续新增必须登记独立评审。
- [x] 洞内外 8 条方向路由的真实 Objects ordinal/坐标、落点动作执行、非法地面自动迈步、相邻格、Bike 公开入口检查，并加入负向故障注入测试。
- [ ] 其他历史路由仍属“库存受监控”而非 168 条全部 CPU/ROM 验收；新增地图要扩充门口碰撞与其全部适用 Field Moves 专项检查。
- [ ] 原有主迁移审计有 REF-364 固定数量/封口合同失配，须独立维护；本次不改现有游戏 ASM，也不以静态测试代替手机 ROM/MAP 验收。

## REF-365C@ 设备反馈修复｜洞内返程自动迈步与烟墨侧自行车（开发测试）
- 用户在 REF-365B 实机确认室外 Route45 进出正常，但同层洞内返程落点不会自动迈步；源码根因是 `JohtoPilotGateArrivalStep` 对 ID190/ID99 一律直接返回，漏判洞内返回目标。现在仅 **ID99 `(3,25)` → ID190 `(17,1)`** 的到达格在 Gold `CAVE` 上自动向下走到安全 `FLOOR (17,2)`；ID190 的 Route31/46 室外入口地毯和 ID99 的 `(3,25)` / `(23,3)` 都不额外移动（ID99 `(3,26)` 是墙，不能照搬）。保留方向限定和不连环 Warp。
- 用户反馈 ID99 无法使用自行车；根因是 `IsBikeRidingAllowed` 外层只分派 ID190，尽管 ROMX `JohtoDarkCaveBikeFloorAllowed349` 已兼容两张地图。已将 **ID99** 加到相同分派；仍仅 Gold FLOOR/合法地毯能上车，水、墙、跳崖和洞口不放行。ROM0/Bank0 未修改；场景走现有洞穴动画保护。
- 维护 `tools/johto_dark_cave_365_audit.py` 的两条实际调用链检查和错误注入测试，原 `test_rom0_relief_349.py` 的旧哈希比对通过剥离两张图专用新增分派恢复历史不变体，避免旧合同误报。使用 `jp z, .gateTop` 避免到达函数增长后潜在 JR 跳转过长。
- **保持不变**：65 张地图／168 条 Warp、31/46/45 室外路由、两个洞内方向触发、Surf/Flash/跳崖/Dig/离洞绳、Rock Smash 技能与碎岩物件延期；无遭遇、NPC、剧情。需要手机重新构建四版、审查 MAP、实测洞内返程和骑车，才可验收。未自行 ROM 编译／Commit／Push。

> **REF-365B@ 开发候选（2026-11-10）**：依据用户真实 REF-365A 工作区编译日志，修复黑暗洞穴 ID99 地图索引的非法 `sbc hl,de` 指令，改用合法 16 位加法和位移；静态审计增加 30×36 全坐标与非法指令错误注入防回归。Rock Smash 仍延期；未经用户 RGBDS 重新构建、MAP 和手机验收，不视为 CLEAN。详情：`docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md`。

# REF-365A｜黑暗洞穴同层双区域与 Field Moves（开发候选，等待本机 ROM/设备验收）
- [x] 按 Gold 完成 ID190→ID99 同层入口 `(17,1)` STEP_IN、ID99→ID190 `(3,25)` DOWN 地毯；保持 ID190↔31/46，增加 ID99↔45 外口的门碰撞与返回自动迈步。活动地图 **65**、注册 Warp **168**；独立 30×36 碰撞/源块/运行块。
- [x] ID99 Gold 120 WATER、14 HOP、49 UP_WALL，接入既有 Flash/Surf/上岸/Bike/方向墙流程；洞内两区角色表不互相串用，切区保留明暗状态。
- [x] Dig／Escape Rope 针对黑暗洞穴记录 31／46／45 的户外来源，洞内跨区不覆盖来源；旧档没有有效锚点时拒绝使用，不误回治疗中心；复用存档内未使用 event flag bit，不扩充存档结构。
- [x] **本期不做 Rock Smash**：不创建四块可碎岩对象、不新增技能、不写破石事件/碎岩遭遇；Gold 位置只作为延期记录。也不做 NPC、野怪、钓鱼、剧情和道具球；Gold 无 Strength 石头，不虚构。
- [x] 运行源码已变，版本 `REF-364@` → `REF-365A@`；增加独立 Gold 逐格及方向入口/回程静态审计和 Flash 分支解释测试。
- [ ] **必须由用户执行**：RGBDS 0.5.2 编译 Red/Blue/TEST Red/TEST Blue，检查新 MAP ROM0≥64B 和紧张 Bank 余量；My OldBoy 实测 31/46/45 三入口、两向内部洞口、Surf/Flash/跳崖/Bike、Dig／离洞绳及旧档 Save/Continue，确认无自动回弹。
- [ ] 主迁移审计和旧 Stage2/Surf Manifest 的 REF-364 冻结数量／入口封闭测试仍需后续维护；记录为旧基线测试失败，不能声称主审计已通过。**不为凑测试修改游戏核心逻辑。**
- [ ] 验收前不要制作 CLEAN 三件套／Git Commit／Push；本次仅交含两份互斥 `.patch` 的开发期 ZIP，不附完整工程或额外说明文件。详见 `docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md`。

# REF-364 后续｜黑暗洞穴同层内洞口 + Field Moves 施工待办（2026-11-09，未施工）
- [x] 已核对 Gold `DarkCaveVioletEntrance`、`DarkCaveBlackthornEntrance` 双图 `.asm`、`.blk` 与 `cave_collision.asm`：**黑暗洞穴没有 B1F/B2F**，桔梗侧 ID190 (40×36) 与烟墨侧 ID99 (30×36) 通过洞内跨区口配对，而不是从一个洞口通往二层。
- [x] 已确认内部两端类型 **不对称**：ID190 `(17,1)` Gold #2 是 `CAVE`、**STEP_IN** → ID99 `(3,25)` Gold #2；返程 ID99 `(3,25)` Gold #2 是 `WARP_CARPET_DOWN`、**DOWN** → ID190 `(17,1)`。不能把两边都实现成室外 DOWN 出口；须防到达目的地反复触发/卡死。
- [x] 五个洞内 Gold Warp：ID190 `(3,15)`↔Route31、`(17,1)`↔ID99、`(35,33)`↔Route46；ID99 `(23,3)`↔Route45、`(3,25)`↔ID190。Gold 1 基编号（ID190 #1/#2/#3；ID99 #1/#2）必须换成 RPP 0 基 ordinal（0/1/2；0/1）；**保留 ordinal1 不压缩**。
- [x] REF-364 现状确认：ID190 已开放室外 31/46 两对双向路由（四方向记录）；ID99 未激活，跨区 ordinal1 仍封闭，整洞 R2 **未完成**；原 REF349 Stage1 JSON 的 Route46 INACTIVE 为历史快照，不能当作 REF-364 现状。
- [ ] **P0 / 本期 Field Moves**：ID190 四块碎岩 Rock Smash `(16,14)/(27,6)/(7,14)/(36,31)`（非 Strength、不加碎岩野怪）；Dig/离洞绳按真正户外入口 Route31/46 记忆与安全返回（跨区开放后含 Route45），覆盖旧存档、Continue、不可用负向路径。
- [ ] **P0 / 洞内通路**：完成 ID99 独立 30×36 地形/角色表、120 WATER、14 HOP、49 UP_WALL、Flash/Surf/上岸/Bike；新增 ID190 ordinal1 ↔ ID99 ordinal1，Route45 ordinal0 ↔ ID99 ordinal0 **四条方向路由**；保持 31/46 已验收行为、不出现连环 Warp。
- [ ] **本期全回归**：31/46/45 三室外入口、两洞内方向触发、正确落点、黑暗与 Flash 切区、Surf/HOP、Dig/Escape Rope 从三入口原路返回、存读档及 Red/Blue/TEST ROM+MAP/ROM0≥64B/手机实际往返。NPC/剧情/物品球/隐藏道具/普通野怪、钓鱼、碎岩遇敌 **本期不做**；无 Gold 推石对象不造 Strength。
- [ ] 在用户实机与构建完成前，这些都是**待做任务**；本轮只写需求与 Gold 地图事实，不改 ASM/ROM、版本号、Git Commit/Push。完整坐标和验收合同：`docs/JOHTO_DARK_CAVE_TOPOLOGY_AND_FIELD_MOVES_REF364.md`；机器可读数据：`docs/JOHTO_DARK_CAVE_TOPOLOGY_REF364.json`。

# CLEAN REF-364 TOOL-CLEANUP｜单次 Git 提交收口
- [x] 使用最新 Termux `REF-364.patch` 声明的 `d4e06edc1cd8d7c76b030c87fd34bc47a5237d24` 为累计基线，两轮工具清理改动合为一次 Git 提交，不制作双提交隔离补丁。
- [x] 确认本次变更不含游戏 ASM、地图数据、版本和构建配置；工具清理不要求 ROM/MAP/游戏内复测。
- [x] 本轮全项目测试 939 通过、3 项因缺少野外数据源失败、189 跳过；不宣称全绿。Gold 逐格对照未执行，保留 Collision-340。
- [ ] 在真实 Termux 项目中确认 HEAD/变更清单，应用三件套中匹配状态的一份补丁后一次提交；不重复应用旧轮次补丁。
# CLEAN REF-364 TOOL-CLEANUP-2｜Union Cave 与 REF-364 现行审计收口
- [x] 以本轮重新上传的 REF-364 ZIP 为第二轮基准；确认第一轮去重和 B1F-339 归档已在基线中，活跃 Python 文件仍为 233。
- [x] B2F 审计移除 REF-343 / 60 maps / 142 warps 固定断言，改为当前活动地图/source count、描述符 ASSERT 与 Warp 记录格式检查。
- [x] UNION-260 更新为 1F/B1F/B2F 三层现行路由、到达不自动迈步、LADDER/地毯触发和内部楼梯碰撞拒绝。
- [x] 更新 RPP header registry、Surf、Town Map、Browse Index、音乐、Map Name Sign、Map Script Bank 与 REF-348 审计：64 张活动地图、164 条注册 Warp。
- [x] 修正 Bike、Burned Tower、Pokecenter、南部跳跃、ROM0 Surf、室内注册、迁移 fixture 等旧源码锚点。
- [x] Collision-340 保留；外部 Gold 源码未提供，Gold 对照未执行。
- [x] 验证：受影响测试集合 128 passed/31 skipped/36 subtests；B2F 审计 23/23；统一静态验证迁移审计 1,538/1,538 通过。
- [x] 全仓库 pytest：939 passed、3 failed、189 skipped、106 subtests。3 项失败来自 ZIP 未提供的 `data/wildPokemon/` 60 个 include 文件；未用占位或 skip 掩盖。
- [x] 当前计划中的第二轮、也是最后一轮工具清理完成；后续只补齐野外数据并做 ROM/MAP/设备验收，不计划第三轮清理。

# CLEAN REF-364｜图鉴地点去重完成与地区形态 AREA 后续
- [x] 中文历史 #054：每个陆地／水面遭遇组最多记录一个地图编号，保留终止符和原逻辑地点；正式版本 `REF-364@`，相关静态审计及截图范围见 `docs/CLEAN_REF364_POKEDEX_HABITAT_ACCEPTANCE.md`。
- [x] 调查确认：地区形态产生端按 `(MapID,来源,槽位)` 选择 Form，但图鉴 AREA 查询仅按 `wd11e` 物种编号，因此普通与地区形态的地点尚未解耦；本版只调查，**不修改形态运行代码**。
- [ ] 下一独立任务：形态 AREA 的操作入口、每槽位过滤、无野外来源处理、普通/困难、Route20/Seafoam、缓冲预算和实机验收。
- [ ] 维护者核对最新 Red ROM/MAP（ROM0≥64B，Bank `$03` 剩余）；Blue/TEST 根据差异另行编译核验。现存 MAP 是旧 REF-363 的，不能作为 REF-364 新构建证据。

# CLEAN REF-363｜双方训练师退场同步与调色板保护（REF-361～363 一次提交）
- [x] 用户已撤回 REF-362 的独立提交；本次以 `REF-363.patch` 标明的 `ab52a4620d5b262ede727d1a663995cf41192677` 为已提交基线，合并 REF-361～363。原中间阶段文档作为历史保留，不另做 Commit。
- [x] 玩家左退场 A=9、对方右退场 A=8 均使用 7 行 VBlank tile-only `$87`；分别复制 BG row 5～11 / row 0～6；每步 2 帧，保存、关闭、恢复原 AutoBG 状态。
- [x] REF-361 曾误用普通按 Tile ID 查 palette 的复制路径，导致训练师及对方 Pokémon 局部绿色/粉红跳色；改为只更新 BG Tile ID 并保留战斗 CGB 属性，给 tile-only 跨 VRAM 页步进增加高字节进位。原因保存在 `RPP_DEVELOPMENT_PITFALLS.md`。
- [x] 用户上传 `363.mp4`：三次对方训练师向右退场均无明显头身撕裂或局部跳色，移动步进符合每步两帧；此前 `362.mp4` 已覆盖男女玩家退场颜色。验收范围见 `docs/CLEAN_REF363_BOTH_TRAINER_EXIT_ACCEPTANCE.md`。
- [x] 当前工作区完整 pytest：908 passed，35 failed，196 skipped，98 subtests passed；现有失败仍需独立处理，不记为全绿。
- [x] 制作 CLEAN REF-363 三件套：01 用户提供 REF-363 工作区→CLEAN 文档增量；02 用户补丁声明的 REF-360 HEAD `ab52a462…`→CLEAN REF-363 累计补丁；中文提交日志仅写从 REF-360 到 REF-363 可从代码核实的改动。01/02 不可叠加。
- [ ] 维护者仍需归档 Red、Blue、TEST Red、TEST Blue 新 ROM/MAP，核对 ROM0≥64B、Bank `$0F` 与浮动 ROMX 空间。这里不冒充已完成构建，也不代 Commit/Push。

# CLEAN REF-362｜玩家训练师左退场 CGB 属性保护（用户已完成男女主角录像验收）
- [x] 根因确认：REF-361 普通 7 行复制进入 `WindowTransferBgRowsAndColors`，该 helper 按 Tile ID 查询 `W2_TilesetPaletteMap`；战斗实际使用 `W2_TileBasedPalettes=0` 的屏幕坐标 palette map，导致错误属性可能写入 VBK 1。
- [x] 修复为 `H_VBCOPYBGNUMROWS=$87` tile-only：只复制 7 行 BG Tile ID，保留已经建立的 CGB 属性图；补齐 32-byte VRAM 行步进跨页进位。保留玩家每步 2 帧、敌方右退场原路径和既有 BG 自动刷新状态恢复。
- [x] 明确不移植中文历史 #012 的 Palette ID、颜色表、缓存同步或 loader；沿用 REF 自身 RGB555 与 `W2_BgPaletteData` / `W2_SprPaletteData` 调色板体系。
- [x] 用户提供 `362.mp4`，确认男、女主角均已实测；录像中未再观察到此前绿色/粉红局部跳色，玩家左退场流畅度保持。验收范围和证据边界见 `docs/CLEAN_REF362_BATTLE_TRAINER_EXIT_ACCEPTANCE.md`。
- [x] REF-362 定向静态测试 `40 passed, 1 skipped`；完整 pytest `908 passed, 35 failed, 196 skipped, 98 subtests passed`。仍有 35 项历史失败，不宣称全仓库全绿。
- [ ] 维护者归档 Red/Blue/TEST Red/TEST Blue 最新 ROM/MAP，并核对 ROM0≥64B、固定 Bank `$0F` 与浮动 ROMX 空间；本轮没有收到四种构建/MAP 产物，不能标记完成。
- [x] 此前曾制作 CLEAN REF-362 三件套；用户随后撤回该独立提交，当前以 CLEAN REF-363 合并提交为准，旧补丁不再应用。

# REF-361｜玩家训练师向左退场分行撕裂（开发候选；待设备验收）
- [x] 用户已实测 REF-361：左退场流畅度有明显改善；随后女主角录像发现退场过程中玩家及对方 Pokémon 局部颜色异常。颜色复制路径已在 REF-362 单独修正，REF-361 不再作为当前交付版本。
- [x] 与中文历史 #012 对照，确定该提交包含三个独立视觉项目，本轮只补玩家左退场的 7 行单 VBlank 提交，既有入战白闪修复不回退，另外的 OAM 头部属性与 Battle Window 揭屏不改。
- [x] 原 `$0F` 调用标签桥接至浮动 ROMX；`jpab` 入参 A/HL 改用 hSlideAmount/DE 转发，玩家保存/禁用/恢复 AutoBG；敌人右移逻辑和两个帧等待保持原样；版本升级 `REF-361@`。
- [x] 新增专项静态回归测试与故障注入，保留项目先前已验收 REF-360 源码。静态 PASS 不代表游戏帧表现。
- [ ] 用户在实际 Termux 仓库应用候选补丁后，分别编译 Red/Blue/TEST Red/TEST Blue 并检查最新 MAP ROM0≥64B、Bank `$0F` / 新浮动 Bank 余量和 RGBDS 报错。
- [ ] 手机/模拟器逐帧复测：玩家左滑 9 步的头身完整（野外/训练家/旧档，尽可能 CGB/DMG）、敌方右滑 8 步无回归、两帧节奏、入战白闪不再出现、战斗后 HUD / 地图恢复。未得到验收视频前不制作 CLEAN 三件套或提交。

# CLEAN REF-360｜Player PC 主菜单人物遮挡修复（用户已确认录像，正式清理完成）
- [x] 用户明确确认 `360.mp4` 是 REF-360 ROM 实测；视频所覆盖的 Player PC 父菜单不再出现人物压住底部提示框，已测道具存入/取出/丢弃、数量确认、返回及退出地图路径正常。
- [x] 父菜单原有唯一一次 `UpdateSprites` 位于底部固定提示框 `TextBoxBorder`/`PlaceString` 之后、BG 传输开启之前；不增加刷新次数、不修改其他 PC/列表/数量框逻辑，游戏版本 `REF-360@` 保持不变。
- [x] REF-354～REF-360 相关定向测试 128 项通过；全仓库基线与当前测试对比没有新增失败，但全仓库仍有历史失败，详见 `docs/CLEAN_REF360_PLAYER_PC_MENU_ACCEPTANCE.md`。
- [x] 已制作一次 Commit 清理三件套：当前 REF-360 工作区增量、REF-356 HEAD 累计全量（互斥二选一）及中文提交日志；不拆功能/工具提交。
- [ ] 用户在真实仓库应用其中一份补丁并自行 Commit；助手不操作 Git Commit/Push。
- [ ] 维护者归档 Red/Blue/TEST Red/TEST Blue 新 ROM/MAP，并检查 ROM0/ROMX 余量；本次未获得可独立核验的四种构建/MAP 产物。

## REF-360 实施记录（已纳入上方 CLEAN REF-360）
- [x] 用户确认仅道具 PC 四选项父菜单曾有人物压在提示框上；Withdraw/Deposit/Toss、数量确认及宝可梦 PC 主/二级菜单不是本次复现故障。
- [x] 将父菜单既有 `UpdateSprites` 移至固定提示框 `TextBoxBorder` 和 `PlaceString` 之后，确保遮挡检查读取完整 TileMap；未增加调用次数。
- [x] 用户确认 `360.mp4` 为 REF-360 ROM 实测，当前菜单问题已按视频覆盖范围验收。
- [ ] Red/Blue/TEST Red/TEST Blue 新 ROM/MAP 与 ROM0/ROMX 空间归档仍待维护者完成。详见 `docs/REF360_PLAYER_PC_MENU_SPRITE_CLIP_DEV.md`。

## REF-359 历史实施记录（已纳入 CLEAN REF-360；独立组合验收仍保留待办）
- [x] 已逐行注释 Withdraw／Deposit／Toss 三条旧问题调用链（调用、包装、正文），当前道具说明直接绘制；游戏显示 `REF-359@`。
- [ ] 设备复测首次/再次进入、数量取消、B 返回、光标、Bill’s PC；重编 Red/Blue/TEST ROM 与 MAP。`docs/REF359_PLAYER_PC_ITEM_QUESTIONS_DEV.md`

## REF-358 历史实施记录（已纳入 CLEAN REF-360；完整构建证据仍保留待办）
- [x] 找回 `357修复.mp4` 尾部 `GBPK-INPUT-LOG`，按 B-down 与解码父菜单首帧比较：宝可梦 PC 约0.20秒，道具 PC 三次0.57～0.60秒，录制缓冲仍影响绝对值。
- [x] 父菜单优先绘制，B 松开校验移至显示之后；固定两行提示直接画出；游戏版本提升 `REF-358@`，旧文本路径注释保留。
- [ ] 用户手机重编译／MAP，验证 Withdraw、Deposit、Toss 长按 B 不连退且立即显示父菜单；Bill's PC 存取/放生、TM 说明及 REF-356 数量框回归。

## REF-357 历史实施记录（已纳入 CLEAN REF-360；图鉴前后新旧档专项仍保留待办）
- [x] 图鉴前卧室 PC 允许 Player's PC 道具存取/丢弃，继续限制宝可梦盒子与 Oak/League 等完整 PC 功能；图鉴后复用原完整 PC 入口。领取图鉴音效后，大木博士补独立英文提示，说明家中 PC 升级并可存取宝可梦。
- [x] 旧“暂时无法使用”的调用、标签及正文逐行保留为 ASM 注释；不修改公用 PC 逻辑、数量框、商店或其他移植项目。
- [ ] 本机实测新游戏图鉴前、领取图鉴时的独立英文提示与音效、提示后博士原剧情、图鉴后完整 PC，以及旧存档的卧室 PC 开关、存取/丢弃、退出地图恢复；分别检查 Red/Blue/TEST 构建及 MAP。
- [x] 用户决定：本轮仅做 #45；不实施 #43/#55 菜单速度、#57 钓鱼随机等待、#58 Fly 教学，后续不作为自动移植计划。
- [x] 发现并修复 REF-355 Player PC 说明缓存 `$CCD3` 与 `wParentMenuItem` 重叠；转用 `$CD0A` 非战斗临时缓存，B 返回父菜单先等松键，避免下方乱光标及连续退出。
- [ ] 用新 ROM 复测 `357.mp4` 对应的 Withdraw/Deposit/Toss 单次 B 退一层、光标保留所选行，以及 Bill’s PC 存入/取出/放生列表 B 退一层与返回的光标；未在本地执行模拟器验证。

# CLEAN REF-356｜数量框长按与 BUY 余额限购（用户已验收，完成收口）
- [x] 对照 ROM-1.42H #47，统一数量框上下 ±1 / 左右 ±10 的首次40帧、之后每5帧重复；A/B 只认新按。↑/↓ **持续按住到1或上限后停住**，松开并再次按下才允许首尾回卷；←/→ 只截断不回卷。
- [x] 商店 BUY 使用 BCD 余额和单价计算 `min(99, floor(money/price))` 上限；买不起1件时不进入数量框；保留结账余额二次检查及 SELL、PC、背包各自原数量限制。
- [x] 用户反馈 REF-356 最新长按、松开重按回卷及左右同频操作已测试无问题；相关 141 项定向 Python 测试通过。保留未逐项上传的机型、存档、输入组合与边界测试证据限制。
- [x] 两份互斥补丁（用户本轮 `REF-356.patch` 工作区→补入左右同频测试与正式清理，或干净 REF-355 HEAD→同一最终状态）及符合 `feat(menus):`、`Version: REF-355 -> REF-356` 格式的中文提交日志；功能、测试和文档只做一次 Commit，不拆批次。
- [ ] 在用户仓库归档最新 Red/Blue/TEST Red/TEST Blue 四种构建与 MAP，核对 ROM0 / ROMX 余量；静态测试与用户操作反馈都不代替可独立核验的构建记录。`docs/REF356_QUANTITY_REPEAT_DEV.md`
- [x] 参考移植取舍：#45 已转入 REF-357 开发；用户明确不需要 #43/#55、#57、#58，保留历史差异记录但不安排实现。

# CLEAN REF-355｜Player PC / SELL / Flash（已清理；后续验收保留）
- [x] Player PC 三操作和商店 SELL 复用道具说明，SELL 不再弹出旧问候语；旧问候的**调用/包装器/正文**已完整逐行注释保存，既可追溯又不占 ROM。`docs/REF355_MART_SELL_DESCRIPTIONS_DEV.md`
- [x] Flash 只允许关都 Rock Tunnel 1F/B1F（暗场6）与城都 Violet Dark Cave（暗场12）未照亮时使用；非暗场提示 `It's not dark here.`，必须释放旧 A、重新按 A 才结束。地区徽章检查和成功路径不变。`docs/REF355_FLASH_DARK_CAVE_ELIGIBILITY_DEV.md`
- [x] 用户已反馈 REF-355 候选 PC、SELL、Flash 使用与 A 键确认正常；本地 87 项相关专项静态测试通过。
- [ ] 补齐可独立核验的 Red/Blue/TEST Red/TEST Blue 构建及 MAP；扩展实机矩阵仍包括 SELL 翻页/SELECT/Cancel/数量框、TM/HM、PC/BUY 回归，以及 Flash 暗洞/非暗洞、徽章边界、A/B 输入和转场。
- [x] 正式清理三件套：当前已打 REF-355 工作区→最终增量、干净 REF-354→最终累计（**两份互斥**），附中文单次提交说明；不改变候选的运行 ASM。Commit/Push 由用户执行。

# REF-354｜正式清理后的战斗遗留问题 / 待验收（2026-11-07）

> **下次继续修战斗系统，先读 [`docs/REF354_BATTLE_FOLLOWUP_BACKLOG.md`](docs/REF354_BATTLE_FOLLOWUP_BACKLOG.md)。** 本轮只记录，不实施下面的待办。已确认的 Spark 威力寄存器、扩展 ordinal 错动画和分类表长度断言已经在 REF-354 修好，不要重复打旧修复补丁。

- [x] **已修复**：`ResolveDynamicMoveCategory` 保存并恢复 DE；普通 Spark 65 基础威力不再被动态分类的地址操作覆盖。`EXT02` 专用动画保留，其他 EXT 根据兼容动画字节播放，不再拿扩展 ordinal 去碰普通专用动画表；255 项表长 ASSERT 已加入。
- [ ] **MCLS-003 / OPEN-001（扩展前置，暂不触发）**：扩展分类分支未来遇到 `DYNAMIC` 时尚未调用统一动态解析器。当前 40 项扩展类别都为 Physical；**新增扩展 Dynamic 前修**，并测双方 Attack > / = / < Special、烧伤未折半 Attack、菜单/伤害/Counter。
- [ ] **MCLS-004 / OPEN-002（扩展前置，可构造风险）**：Sucker Punch 查询**目标方**选招尚不读取目标 sidecar 完整身份。EXT14/18/28/39 当前扩展表为 Physical，低字节对应普通 Status，未来若能作为目标选招，可能被误判为非攻击；当前正式遭遇尚无确证。**正式启用扩展来源/特殊/变化招式前修**，双方、槽位和派生路径需对称验证。
- [ ] **MCLS-005 / OPEN-003（规则待定，禁止擅改）**：Counter 对 Seismic Toss、Super Fang、Bide 释放及其他固定伤害的反击资格，先由用户明确规则，才改效果筛选/测试。维持已冻结的实际 Physical、本体 HP 真实损失、最后一次命中等规则。
- [x] **REF354-ANIM-001（当前设计已明确，不当成故障）**：扩展招式的兼容动画字节默认仅选**原生基础动画**，不自动复用普通专用配方，如 EXT13/27/36 不调用 `WingAttackDedicatedAnim`。若未来要求“与普通招式完全相同的专用动画”，再立需求，并用兼容 ID 而非 ordinal 做查询。
- [ ] **运行验收剩余**：REF354 录像已观察 22、23、24、26、27 基本符合预期；**25 敌方 Special Spark 尚缺出招录像**。烧伤、平局、Counter、Metronome/Mirror Move、其余六个 ordinal 动画撞号、EXT27/36 兼容动画也不能当作实测通过。
- [ ] **构建证据**：Red/Blue/TEST Red/TEST Blue 的当前完整 ROM、MAP 和 ROM0/Bank 空间验证未齐；已有 Red MAP 只能作为部分线索。正式构建与本机 ROM 验收仍需用户在仓库完成。

# REF-354 复核待测试
- [ ] TEST Red/Blue 重新编译；用 docs/REF354_TEST_SCENE_ACCEPTANCE_GUIDE.md 验证22–27的开场配置、Spark首击扣血与 EXT 动画。
- [ ] 生成新 ROM/MAP，检查银行与空间；记录设备录像，确认后才做一次提交清理。

## REF-354 Spark / EXT 动画开发候选待验收
- [ ] 本机 RGBDS 0.5.2：`make red blue test-red test-blue`，核验四套 MAP ROM0≥64B、Bank `$3A` 及测试夹具浮动 Bank 空间。
- [ ] TEST 独立 SAV：Pokey → SELECT TEST → TRANSFORM TEST，第8页的22–24和第9页的25–27逐项验收；对比双方 Spark 65 威力及物理/特殊伤害、EXT13 Wing Attack/EXT04 Tackle兼容动画，普通 Spark专用动画不变。
- [ ] 另做烧伤、平局、能力阶段、Metronome/Mirror Move、其他6项扩展ordinal碰撞和普通技能动画回归。静态测试不等于逐项实际扣 HP 测量。
- [ ] Counter 固定伤害/Bide 资格规则待产品决定；Sucker Punch目标方扩展身份和未来扩展DYNAMIC在正式投放前独立处理，不顺带改变现有规则。
- [ ] 用户验收满意后按既定指示：功能、测试脚本、文档**一次 Git Commit**，不制作工具隔离批次。

## CLEAN REF-353｜山洞共用房门转场清理（2026-11-07）
- [x] 以 `REF-352.zip` 已提交干净 HEAD `d5c2bba00ad769b8fbab0cc749578f1826601446` 为正式基线，最新 `REF-353.patch` 从 HEAD 应用成功；修复后的两个淡出读取游标都是 `+11`，不用叠加任何旧开发补丁。
- [x] 用户上传 `353修复.mp4`：岩山隧道正常进洞 4 次（17 连续黑帧），无 Flash 出洞 2 次、有 Flash 出洞 2 次（均20 连续黑帧）；过渡无整屏白闪、残留地图块或黑色人物剪影，技能 Flash 动画另计。
- [x] 定向测试、必需静态主审计与暗洞淡出指针回归防护；详细执行结果在 `docs/CLEAN_REF353_CAVE_SHARED_DOORWAY_ACCEPTANCE.md`。
- [x] 只清理文档，不改本次已录像验收的游戏 ASM；功能、工具、测试和文档按用户特批一次提交。清理增量/基线全量互斥，不制作隔离补丁。
- [ ] 用户在真实 Git 工作区核对修改并自行 Commit/可选 Push。
- [ ] 用 RGBDS 0.5.2 重构 Red/Blue/TEST Red/TEST Blue，并用 REF-353 对应新 MAP 证明 ROM0≥64B及ROMX余量；旧 REF-352 Red MAP 不可代替。
- [ ] 独立复测 Johto Dark Cave 的 Route31/Route46 两洞口、Flash、不同机型、音频、普通房门 REF-352 速度、特殊 Warp/战斗和旧存档；此次 Rock Tunnel 录像不覆盖这些路径。

## CLEAN REF-352｜351C 普通房门安全图形上传：收口提交准备（2026-11-07）
- [x] 核对最新干净 HEAD `2d3942cfddfb22e7568e842bc29d800b5c4ac8b3`；历史 REF-351B 已提交，旧 351B 清理三件套不可重复打入。
- [x] 用户对 351C 视频表现满意，要求本版清理收口；已按正式版本规则准备游戏内 `REF-352@`，无新增地图、Warp、音效、存档或独立 DMA 修改。
- [x] 保存视频口径：351C 连续全黑进门 5 次均16帧、出门 19–20 帧；汉化版对应23/27帧；RPP 参考视频白闪5–6帧。该口径只覆盖已上传录制场景。
- [x] 保留 REF-351A/351B 专项合同，并对普通房门 guard、寄存器、旧 VBlank 回退、版本号加防回归静态测试。
- [ ] 用户本机构建 Red/Blue/TEST Red/TEST Blue、检查新 MAP：ROM0≥64B及所有受影响 ROMX 空间（REF-351B Red MAP 252B 只是旧证据）。
- [ ] 用户按需复测门口无白闪、文字框／主角／NPC 图块、音效音乐、不同地图 Tileset；特殊洞穴/Flash/Warp Pad/战斗回图、菜单/战斗和旧档 Continue 仍为未穷尽覆盖。
- [ ] **一次 Git Commit**（可选 Push）由用户在真实仓库执行；功能/版号、3 个 `tools/tests` 脚本和全部文档同批提交。ZIP 内为两份互斥正向补丁＋一份中文拟提交日志，不再隔离工具或文档。详见 `docs/CLEAN_REF352_DOORWAY_FAST_COPY_ACCEPTANCE.md`。

## CLEAN REF-351B｜普通房门 CGB 渐暗与 LCD-on 安全加载正式清理
- [x] 以用户最新 `REF-351B.zip` 的实际 Worktree 为当前清理前置；分支 `常规功能备份`，正式 HEAD `30bbe52a96ffe8d8238159a855fa1b1002d7fee3`，HEAD 游戏版本 `REF-350`，当前游戏版本 `REF-351B`。
- [x] 确认当前 Worktree 相对正式 HEAD 的41个文件差异可由导出 `current_worktree.patch` 反向重建；不把未提交 Worktree 冒充 HEAD。
- [x] 冻结游戏运行代码：保留 REF-350 LCD-on / HBlank DMA、REF-351A 双字节安全复制、REF-351B CGB RGB555 普通门渐暗；清理阶段不修改 ASM、地图资源、SRAM/存档结构或游戏版本号。
- [x] RGBDS 0.5.2 查表对齐问题的最终源码方案为完整16位表基址 + `add hl,de`；不再使用两张查表的内联 `ALIGN`。本轮未运行 RGBDS 汇编/链接，不能写成编译已通过。
- [x] 相关门房专项回归：84 passed、1 skipped；修改过的工具/审计测试集合：131 passed、6 skipped、4 subtests passed。
- [x] `asm_symbol_preflight.py`：1850 ASM 文件通过；`johto_table_assert_preflight.py`：3张表 ASSERT 通过；`johto_pilot_migration_audit.py --project .`：1538/1538 `PASS_STATIC_ONLY`；`johto_rom0_space_preflight.py`：`PASS_STATIC_ONLY`。
- [x] ZIP 附带 REF-351B Red MAP：ROM0 余252B（≥64B）；ROMX `$2A` 余15001B、`$2C` 余771B。该证据只覆盖附带 Red MAP，不代表 Blue/TEST 新构建。
- [x] 按模式A准备正式清理三件套：当前 Worktree→清理增量、清理最终状态→仅功能状态的工具反向隔离、正式 HEAD→最终状态累计全量；附功能与工具两份中文提交日志。
- [ ] 用户本机使用 RGBDS 0.5.2 构建 Red、Blue、TEST；确认汇编/链接成功并提供同版 MAP。
- [ ] 核对 Red/Blue/TEST 的 ROM0 均≥64B及相关 ROMX Bank 余量；特别关注 `$2A`、`$2C`。
- [ ] 同设备复测普通房门进出、BG/OBJ 同步渐暗、无白闪/单帧跳色、音乐连续性、不同 Tileset/屋顶及旧存档。
- [ ] 回归 Rock Tunnel、Dark Cave、Flash、Warp Pad、战斗回图等特殊路径。
- 本轮不编译/链接 ROM，不执行 Git Commit/Push。全仓库 pytest 未完成，不声明全量测试全绿。详见 `docs/CLEAN_REF351B_ACCEPTANCE_AND_HANDOFF.md`。

## REF-351A｜LCD 开启期间双字节安全 VRAM 复制（开发候选）
- [x] 以用户最新干净 REF-350 HEAD `30bbe52a96ffe8d8238159a855fa1b1002d7fee3` 为本轮正式基线；只移植 REF-350G `CopyData` 双字节安全窗口实现，不应用旧 HEAD 全量补丁。
- [x] `CopyData` 仅在普通门安全标志有效且目标起始地址位于 `$8000-$9fff` 时启用：奇数首字节单独处理，剩余字节每个 mode 0/1 窗口最多连续写2字节；非VRAM与 LCD-off 快速路径不变。
- [x] 保留 `FarCopyData` / `FarCopyData2` ROM Bank wrapper，不改 SP；保留 REF-350 的 CGB Attribute + Tile 单格配对与 HBlank DMA 上传。
- [x] HBlank DMA 末尾4字节的 STAT 轮询改用 `ldh`；不改每行16字节 HDMA、4字节安全尾写、12列不写的边界。
- [ ] 用户本机重新构建 Red/Blue/TEST 与 MAP；确认 ROM0≥64B、ROMX Bank 空间及链接成功。
- [ ] 实机复测普通门进出、同/跨 Tileset、Snowy/Gold 屋顶、玩家精灵、音乐连续性、旧存档；并回归 Dark Cave、Rock Tunnel、Warp Pad、战斗回图。
- [ ] 用同设备/同帧率录像比较 REF-350 与 REF-351A 黑屏驻留和完整转场；350G历史数据不能代替本轮实测。
- 属性地图生成/上传的进一步组织优化留作下一独立批次；不与本轮双字节 CopyData 混合。
- 本轮不编译/链接 ROM、不 Commit/Push；开发候选仅交两份互斥正向补丁。

## REF-350｜普通房门 CGB 黑屏转场与 HBlank DMA（阶段性提交候选）

- [x] 普通房门进出采用黑色渐变；目标地图在 LCD 保持开启时加载，避免 LCD 关闭造成的白闪。
- [x] CGB 安全加载保留原 LCD-off 快速路径；普通门路径在 WRAM Bank 2 暂存 20×18 BG Tile 与 Attribute 两平面，每行前16字节使用一块 HBlank DMA，末尾4字节逐次检查 VRAM 可访问模式；12个非显示列保持不写。
- [x] 保留 ROM Bank shadow 同步、VBK/SVBK 恢复，以及 VBlank 期间旧地图 BG/OAM 写入保护；Dark Cave、Rock Tunnel、Flash、Warp Pad 和战斗回图继续使用各自原路径。
- [x] 用户提供的 350G 录像：普通进出门画面恢复正常，未观察到白闪、地图乱码或黑屏死机；录像逐帧统计约进门25帧、出门30帧。
- [x] 源级检查：`python -m pytest -q -rs tools/tests/test_doorway_lcdon_upload_350.py tools/tests/test_johto_dark_cave_stage2.py tools/tests/test_johto_dark_cave_stage_349.py tools/tests/test_johto_gate_music_bike_259.py` 为 67 passed、1 skipped（跳过项需要 Gold 源码做环境对照）；`python tools/asm_symbol_preflight.py` 检查1850个 ASM 文件通过。
- [ ] 用户本机为 Red、Blue、TEST 重新构建并提供 REF-350 MAP；核实 ROM0 至少64B及相关 ROMX Bank 余量。当前 ZIP 附带 MAP 仍是 REF-350F，不能当作 REF-350 新链接证据。
- [ ] 用户继续实机回归普通房门多地图往返、旧存档、Dark Cave／Rock Tunnel、Warp Pad、战斗回图及保存/继续。当前视频只证明所录普通房门路线。
- [ ] 黑屏停留仍略长于汉化版：约进门25帧／出门30帧，对照录像约23帧／27帧；后续可继续优化，但不得以减少安全检查或造成地图数据错误换速度。
- 本轮为阶段性提交候选，不代表最终转场定版。助手不编译/链接 ROM，也不执行 Git Commit/Push；由用户决定并执行提交。

## CLEAN REF-349｜最终版本修订（新三件套）
- [x] 游戏显示版号 `REF-348@` → `REF-349@`，Red/Blue/TEST 统一读取 `GameVersionText`；原有64活动地图/164 Warp、31/46双出口、Surf/跳崖/Flash/骑车源码不改。
- [x] 更新版本关联的审计和历史测试夹具；重新生成模式A三份补丁、两份不含验收数据的中文 Git 提交日志。
- [ ] 需本机构建新 REF-349 Red/Blue/TEST 并检查 MAP；用户上传的386B Red/Blue ROM0来自修改版本前的 REF-348 构建，不能等同新构建证明。
- [ ] Route46、自行车、旧档与完整设备验收仍待确认；既有全仓库测试失败与执行记录保留在 `docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md`，不放进Git提交日志。
- 以下 CLEAN REF-349 旧清理段落和开发记录保留为历史；本段为最新事实。

## CLEAN REF-349｜黑暗洞穴双出口 / Gold骑车收口（2026-11-06）
- [x] 已核实用户最新 `REF-348.patch`（HEAD `3a53f2d3`）并按实际未提交工作区进入清理，不混用先前开发候选；64活动地图 / 164登记 Warp / 游戏显示 `REF-348` 不变。
- [x] 31号道路及46号道路 ↔ Gold桔梗侧黑暗洞穴双向接线在源码中；Surf/26 HOP/Flash/黑暗主角/正常白色入洞/骑车权限保留。用户确认 Surf 与 HOP 实机正常，**未明确报告Route46与自行车完整设备验收**。
- [x] 本轮 Red/Blue MAP `20261106_192350` 的 ROM0 均386B≥64B；Bank1剩4B、Bank4剩23B，须保护紧张Bank。只有Red/Blue，无同版TEST MAP。
- [x] 将四个历史中心审计的旧162条Warp总量合同更新为164，保留专项与负向错误注入；准备模式A清理三件套与两份中文提交日志，用户自行Commit/Push。
- [ ] 设备补测：两室外洞口反复双向、洞口自动DOWN、骑车道具/SELECT/合法地面/水边禁骑、Flash/Surf/HOP与旧档连续状态、Red/Blue/TEST真ROM及MAP对应性。
- [ ] 全仓库pytest回归：本次846通过、69跳过、54失败（另113子测试通过）；需另批清理旧阶段断言/夹具。不可把Gold静态1715/1715当作完整pytest全绿。
- [ ] 后续R3/R4独立批次：碎岩、3道具球、隐藏Elixer、野生与钓鱼遭遇、Gold专用动画；烟墨侧ID99尚未接线；Dig/Escape Rope必须先做洞口来源安全回程，不得直接放行旧特殊传送。
- 详见 `docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md`，此清理无任何运行ASM/ROM游戏版本改动。

## REF-349｜Dark Cave 新地点通用功能审查：Gold 骑车（开发候选）
- 当前基线：用户已确认跳崖/冲浪正常，最新 Route46 双向出口开发补丁已交付；正式 Git HEAD 无新证据，仍为 `3a53f2d3`。本次在双出口工作区之后增加**一项独立的骑车修正**，不更改活动64地图、164 Warp、显示版本 REF-348。
- Gold `data/maps/maps.asm:148` 指定 `DarkCaveVioletEntrance` 的环境是 `CAVE`；Gold `engine/events/overworld.asm:BikeFunction.CheckEnvironment` 允许 `CAVE`，但上车时要求脚下为 `FLOOR_TILE`。Gold `FLOOR` ($00) 与 `WARP_CARPET_DOWN` ($70) 均属于 FLOOR 权限；`WATER/WALL/HOP/UP_WALL/CAVE` 不是。
- RPP 特有的 `JOHTO_DARK_CAVE` 保持 `INDOOR` 图块动画标志防止洞内图像被通用 CAVE 动画写坏，但只对**现役稳定 ID190** 在 `IsBikeRidingAllowed` 里开放骑车：从步行上车时调用 Gold 40x36 角色表检查当前地面（0/6）；已在骑车状态跨图抵达时允许继续骑，符合 Gold 保留 CAVE 骑车状态的行为。未激活 ID99、其他室内、门房、关都规则及通用 BikeRidingTilesets 白名单不变；同一调用点覆盖背包自行车、SELECT 和骑车精灵重载。全程不改 Surf 状态与 Hop 规则。
- **常规功能对照**：31/46双向出口、暗场/Flash、Surf及合法上岸、26处定向HOP、地名和音乐已经有运行接线；Fly/Teleport在本洞不可用，Gold不要求 Cut/Strength；4块可碎岩、3个道具球、隐藏 Elixer 仍属R3；野生遭遇/FISHGROUP_LAKE 及后续事件属R4，不因R2地图通行自动开放；Gold `TilesetDarkCaveAnim` 仍待独立移植。
- **明确阻断**：Gold 的 Dig/Escape Rope 可从 CAVE 返回入口，但当前 RPP `CanUseEscapeRope` 白名单不含该洞，旧 `SpecialWarpIn` 的 bit6 走上次治愈中心（黑屏／Fly 表），不具备按31/46入口来源安全返回的城都实现。禁止仅追加 `EscapeRopeTilesets` 后宣布开放；未来需独立设计路线来源、两洞口回程、旧档及实机验收。
- 开发期按 `docs/JOHTO_CONTENT_BACKLOG.md` 第5节逐项检查：地图/资源/音乐/骑车/场地技能、完整负向审计、ROM0≥64B，Red/Blue/TEST 新链接 MAP、My OldBoy 从两入口骑车、禁骑格、SELECT、Flash、Surf、跳崖、Save/Continue 及旧档仍须用户验证。AI不编ROM、不Commit/Push；交付为一个ZIP内两份互斥的增量与HEAD累计正向补丁。

## REF-349｜Dark Cave 第二个室外出口（Route46，开发候选）
- 用户实机确认上一轮 Surf 与跳崖已正常；本轮只接通 Gold 第二个室外出口，保留此前动作与视觉代码。
- Gold 洞穴 Warp ordinal0 Route31、ordinal1 Blackthorn 独立洞穴、ordinal2 Route46；本轮仅开放0和2，保留ordinal1不可达占位，不压缩序号。
- Route46 Gold 入口 `(14,5)`，从 `(14,6)` 面向 UP 触发；洞穴 `(35,33)` 是 DOWN carpet。返回46号道路 `(14,5)` 后自动 DOWN 一步；31号道路不变。
- 活动仍64地图，登记Warp从162增至164；Blackthorn房间、NPC、道具、遭遇未接通。需本机Red/Blue/TEST编译/MAP与ROM0/ROMX、My OldBoy双向往返及旧存档验收。AI不代编ROM、不Commit/Push；只交开发期互斥增量/累计补丁。

## REF-349 设备反馈：黑暗洞穴 HOP 前置碰撞拦截（待手机验收）
- Surf 已获用户实机确认；26个 Gold HOP 起跳点虽然已调整到原格，但第一层 `JohtoPilotIsClosedOutdoorEdge` 提前把前方 Gold WALL 判为碰撞，导致所有跳崖都不能启动。本轮把该早期守卫改为只查 Dark Cave 40×36 边界；第二层先调 `HandleLedges` 再判 Gold 地形，不修改跳崖坐标或冲浪路径。
- 待用户完成 Red/Blue/TEST 构建、ROM0/Bank41 MAP 检查与实机从上下左右坡道起跳、落点、不反跳、水边上岸/再跳、B键连续操作、旧档验收。源码静态通过不算设备通过。

## 2026-11-06｜REF-349 Dark Cave Surf／跳崖运行闭环修复候选（待设备验收）

- 输入：`REF-348(2).zip` 工作区＋已交付的 `REF349_DARK_CAVE_VIDEO_FLASH_HOTFIX_DEV.zip` 最终状态。可追溯正式 HEAD `3a53f2d3a38e9b0c1ae89d5f4f722a00369d0ad4`，**未出现新的 Git HEAD 证据**。游戏显示 `REF-348` 及活动 64 图 / 162 Warp 均不变。
- **Surf 主因**：Gold Dark Cave 运行图块动画为静态 `INDOOR`，原 `home/overworld.asm:LoadPlayerSpriteGraphics` 在 Surf 对话框关闭后把 `wWalkBikeSurfState=2` 错误重置为 0，坐骑精灵消失、不能游动。修复仅对 `wCurMapTileset=JOHTO_DARK_CAVE` 且冲浪状态 2 放行；`engine/menu/summary_return_helpers.asm` 的 LCD-off 返回走同一合同，其他室内/关都不放宽。
- **Surf 上/下岸**：`engine/items/items.asm:ItemUseSurfboard` 再次使用道具下船不再查只含 `$ff` 的旧 passable tile 表；仅在 Dark Cave 使用 `JohtoDarkCaveSurfDecision`，允许合法 Gold LAND（含定向 HOP/UP_WALL），拒绝 WATER/WALL/未开放口，仍按原脚本模拟上岸一步；方向键冲浪与现有 Surf/WATER 分派保持一致。
- **Surf 徽章**：Gold 原版使用 Fog Badge（Johto bit3）。新增 ROMX 共享 `JohtoSurfBadgeAllowed349`，按 A 和队伍菜单两个入口共用。已开启的 Dark Cave 接受 Fog；原有 Soul Badge（关都 bit4）暂作为旧存档兼容；其他地图继续原 Soul 规则。若日后 Johto Gym 正式开放，须移除/迁移兼容条件，不能标称当前徽章规则为严格 Gold。
- **26 个跳崖**：原表按 HOP 之前一个格登记，RPP 的两步模拟因此停在 WALL。现在每条表记录都是 Gold 实际 HOP 象限 `(x,y)`：第1步越过相邻 WALL，第2步落在 Gold 非墙地格。特别是水格 `(8,12)`、`(8,13)` LEFT 应先上岸到 `(7,12)`、`(7,13)`，下一次 LEFT 才启动跳崖，不能在水上提前跳。复用全项目的 `HandleLedges` 与 `JohtoSouthHopLandingGuard`，不改跳崖阴影计时、B 键保护和其他地图表。
- **审计**：升级 `tools/johto_dark_cave_stage2_audit.py` 由 Gold角色推导26个原始HOP坐标及真实两步路径，并检验两个 Surf 精灵加载入口、Surfboard 上岸、两个徽章入口；`tools/tests/test_johto_dark_cave_stage2.py` 增加错误注入。当前这些仅为源级静态合同和模拟的路径断言，未进行 RGBDS 链接/设备行为验证。
- **ROM预算及交付**：ROM0 新增小型静态动画例外，Bank `$04` 把旧 Surf bit 试验替换为 `callab` 跳转（容量非常紧）；旧 MAP 不能作为新 ROM 的空间证据。Red / Blue / TEST 新编译 MAP、ROM0≥64B、Bank `$04` 和其他 Bank 的实际剩余字节，以及 My OldBoy 手机上 Surf 坐骑/四向游动/合法上岸/26跳崖/反向输入/旧档/反复进出洞，全部**待用户验证**。本轮不由 AI 编 ROM／Commit／Push。
- **开发期补丁**：01 仅从上一轮 VIDEO_FLASH_HOTFIX 最终源码到本修复；02 从上述正式 HEAD 累计全部 REF-349 未提交改动至同一目标。互斥，不可叠加；交付 ZIP 只包含两份正向 `.patch`，不提前提交清理日志。

---

## REF-349｜用户视频二次修复：人物可见／正常白色入洞淡出／不露紫洞（待用户实机）
- [x] 对照 Gold(前) / RPP(后) 约24.76秒录屏，辨认 Gold 正常白色门洞淡出与 RPP 错误出现的紫色完整洞穴帧。
- [x] 增加 Dark Cave 专用 BGP暗／OBP正常映射 `FE/E4/E4`，独立于 Kanto Rock Tunnel 旧 `FE/FE/FE`。
- [x] 进洞执行 Gold 白色淡出；未照亮状态离洞先白屏隐藏旧洞穴，然后在 LCD 关闭的新地图装载阶段清除临时暗偏移、准备颜色；保持 Gold 洞口自动迈步与 Flash 原逻辑。
- [x] 扩展 Gold Dark Cave 静态审计及负向测试，新增视觉状态／调用顺序／Kanto 隔离约束。
- [ ] 待用户本机编译 Red/Blue/TEST，生成新MAP，确认 ROM0≥64B／Bank4；新补丁未实机验收。
- [ ] 用户手机复测人物在暗洞持续可见、Gold 原有白色入洞淡出、无整图紫闪、出洞自动向下步、Flash 明/暗循环、旧存档与普通室内/岩山隧道回归。
- 游戏显示版本继续 REF-348；两份开发期互斥补丁，AI 不执行 ROM 编译、Commit/Push。

## REF-349 第二批实机反馈热修（开发候选，尚未 ROM/手机验收）
- [x] 对照同包 Gold 源码修正 Dark Cave `PALETTE_DARK` 的 CGB 洞穴 NITE RGB5 基色；原有 `wMapPalOffset=6/0` 仍处理暗态/照亮。
- [x] Route31 `(34,5)` 洞口返回复用 `PlayerStepOutFromDoor` 自动 DOWN 一步；不扩展到其他毯砖或洞内 `(3,15)`。
- [x] Flash 只允许在未照亮的桔梗侧 Dark Cave，检查城都 Zephyr Badge；Johto 道馆尚未接通，暂保留既有 Boulder Badge 作为已玩存档兼容通道；旧 Kanto Flash 条件不改。
- [x] Surf 上岸接受 Gold FLOOR／CARPET／方向许可的 UP_WALL／HOP_DOWN／HOP_LEFT，禁止逆向及墙体；角色表限定稳定 ID190，防止未来烟墨侧读错尺寸。
- [x] 登记 Dark Cave DungeonTilesets（未来同 Tileset 跨洞换层可正确加载目标坐标）；扩展现有静态审计和故障注入。
- [ ] 用户本机构建 Red/Blue/TEST、新 MAP 与 ROM0≥64B / Bank4 空间；手机复测洞口、暗/亮颜色、Flash、Surf 和旧档。
- [ ] Gold 专用洞穴背景动画/水色动画、Route46及烟墨侧、NPC／道具／遭遇本轮未接入，不能当作完成。
- 游戏显示版本继续 REF-348；不由助手编译链接 ROM、Commit/Push。详见 `docs/REF349_DARK_CAVE_VIOLET_STAGE2.md`。

## REF-349 黑暗洞穴桔梗侧第二批（运行候选，需玩家构建／实机）
- [x] Gold桔梗侧20×18地图、64 WATER、41 UP_WALL、26定向跳崖、黑暗／Flash、Surf和31号道路双向入口；活动地图64、登记Warp162。
- [x] 完成 Palette／tile palette／Town Map／Music／Warp tile pointer等表扩展；主综合静态审计1715项通过，Gold参考核对通过。
- [ ] 用户本机编译 Red/Blue/TEST、生成最新MAP并核对ROM0及各Bank空间；实机完成Flash、Surf、跳崖、进出洞、存档回归。
- [ ] 第三批再开放46号道路及烟墨侧，其余NPC／道具／遭遇继续暂缓。
- 游戏显示版本暂维持REF-348；未提交或推送。详见 `docs/REF349_DARK_CAVE_VIOLET_STAGE2.md`。

## REF-349｜黑暗洞穴桔梗侧第一批（资源已冻结，入口未开放）
- [x] Gold 原版 20×18 block、专用暗洞图像、cave metatile/collision alias、`PALETTE_DARK` 和三条 Warp 语义冻结；41方向墙、26跳崖、64水格逐格核查。
- [x] 保留原有63图/160Warp/REF-348；ID190仍未激活。新增冻结资产/未开放状态审计和故障注入。
- [ ] 第二批：Flash-aware 黑暗显示/场地 Flash、Surf、方向墙/跳崖、Route31双向入口及实机/MAP 验收。
- [ ] 第三批：烟墨侧与Route46逐口开放；NPC/道具/野怪后置。

## REF-348 主综合审计适配（2026-11-06）
- [x] 主审计 34 项旧合同失败已逐项更新：63张活动地图、160 Warp、烧焦塔1F/B1F地点名与存档城市名区别、联合洞穴楼梯及烧焦塔定向跳崖。
- [x] Gold源码主审计 **1709/1709通过、0失败**；相关回归 **47通过、10跳过**，联合洞穴16项故障注入通过。
- [x] 全量 Python 测试相较此前同一源码 **50失败→27失败，没有新增失败**；其余27项旧专项测试仍待后续整理，不宣称全量全绿。
- [ ] 本轮无ROM编译/新MAP/新手机验收；此前ROM0 421B与用户已有实机结果不变。TEST构建和烧焦塔所有路线完整设备验收仍待补。

## CLEAN REF-348｜当前定版验收与提交准备（2026-11-06）
- [x] 使用最新 `REF-348(1).zip` 当前 Worktree，确认分支 `常规功能备份`、基线 HEAD `239ff32653c9087da8786532e36c189366ff209e`，以 ZIP 自带 `current_worktree.patch` 重建差异。
- [x] 跳崖阴影独立32显示帧计时和强制两步后碰撞保护已存在；用户此前反馈普通及 B 键反向回走、黑影滞留的复测均未再复现，仍保留长期偶发观察。
- [x] REF-349 五组 ROM0 迁移与 REF-350 玩家精灵复位迁移已完成；用户反馈骑车、Fly/Teleport、队伍菜单、TM/HM、训练师音乐、旧档重复操作及三项玩家精灵回归通过。
- [x] 用户最新 Red/Blue MAP 显示 ROM0 各剩 421B；最新项目 ZIP 自带 Red MAP 再确认421B、ROMX `$2A` 余15,020B、Bank `$01` 余4B。不再把421B称为预算估算。
- [x] 模式A两笔提交准备：功能与工具/文档分离，01清理增量（当前Worktree→最终）、02工具反向隔离（最终→仅功能）、03基线全量（HEAD→最终）。
- [ ] 用户决定执行正式 Git Commit/Push；本轮不代执行。
- [ ] TEST 构建/空间与实机仍未有本轮证据；烧焦塔11 PIT、5个接收落点、回程梯、怪力及旧综合审计的遗留范围不得因为ROM0验收而自动勾选。

> 下方 REF-349/旧 CLEAN-REF348 与 REF-348 视频条目是当时阶段的开发记录，含过期待测清单；以本节及 `docs/CLEAN_REF348_ROM0_FINAL_ACCEPTANCE.md` 为最新状态。

## ROM0-RELIEF-349｜HOME 低风险函数迁移（待用户新 MAP 验收）
- [x] 以 `MAP_20261105_202506.zip` 为准：Red/Blue ROM0 各余67B；Bank `$2A` 余15,424B。
- [x] 将室外判断、骑车许可及其 tileset 表、Party 状态初始化、TM/HM名称生成及前缀、训练师音乐及分类表迁往 Bank `$2A`；旧逻辑主体未改。
- [x] 所有旧近调用改为 `callab`/`jpba`；GetMachineName 调用保护 A/BC/HL，标志返回和 DE 合同保留；查找表与读取代码同 Bank。
- [x] 更新门房/骑车审计的 helper 路径，新增 `test_rom0_relief_349.py`。
- [ ] 用户本机编译 Red/Blue/TEST 并生成新 MAP；静态预算预计净释放314B，ROM0约381B，须确认≥64B且 Bank `$2A` 链接成功。
- [ ] 实机回归：普通骑车/门房禁骑规则、Fly/Teleport室外判断、START/Battle Party进入与返回、TM/HM背包名称、训练师遭遇音乐；重点确认 Bank 恢复与音频不中断。
- [ ] 未完成新 MAP 前，不宣称实际释放314B；游戏版本仍 REF-348，未 Commit/Push。

## CLEAN-REF348｜烧焦塔两层收口（跳崖单独排期）
- [x] 核对用户 `REF-348.patch` 与 REF-344 HEAD、Gold 资源、11 PIT/5接收落点/双向楼梯/怪力/色板/活动地图表。
- [x] 当前版过时 REF-347 音效/地图断言与历史 REF-345/346 封闭阶段测试隔离；Gold Surf manifest补齐烧焦塔1F/B1F无水格；烧焦塔相关31测试通过。
- [ ] **单独修复（本版不改）**：1F掉洞／B1F连续跳崖黑影偶发长留；按B跑跳崖立即按UP可走回。不要盲打之前两份跳崖热修。
- [ ] **阻断项**：用户独立审查显示 Red/Blue REF-348 ROM0只剩59B (<64B)；TEST同版MAP未核验。后续必须修足至少5B并以新Red/Blue/TEST MAP证明预算，不能用仓内旧MAP代替。
- [ ] 新ROM三版空间/旧存档/11 PIT/楼梯/怪力实机回归；主迁移综合审计现有旧57图/134 Warp断言单独升级。
- [x] 模式A清理三补丁＋双中文日志整理，版本不升、用户自行Commit/Push；本次游戏ASM无更改。

## REF-348 Gold落洞动画节奏二次核对（手机待验收）
- [x] Gold版视频和新348RPP视频实际帧差：Gold天降可见落位、场景上下震动每2显示帧更新；RPP先前每1帧，视觉速度约2倍。
- [x] 复用现有 `DelayFrames`，正弦落下16步与震动16步每步保持2帧；震后16移动步转换为32显示帧。不另造震动/人物/音效系统，保留原Gold音效修复。
- [ ] 用户机上Red/Blue/TEST+MAP，以及同一模拟器设置下对照Gold录屏；检查实际下落、震动、出口/楼梯、怪力和旧存档。

## REF-348 Gold 对照：落洞音效热修（待手机复验）
- [x] Gold 原版 FallIntoMapScript 的两段音效都已有源数据 `Sfx_Kinesis` / `Sfx_Strength`，新增 sound ID 指针引用，不另写音效。
- [x] 保留16+16 Skyfall、16+16 震屏及原跳崖影子逻辑。
- [ ] 用户重编 Red/Blue/TEST，验证 PIT 音效、落地音效、震屏、跳崖阴影与旧存档；仍为 REF-348。

## REF-348 汇编断言热修（仍需实机验收）
- [x] Town Map 两张槽位索引、GSC音乐槽位补齐第63张图；B1F图块断言纠正为trim后65×16。
- [x] 增强 Gold 专项静态审计，覆盖63槽音乐/地图/浏览和图块裁剪尺寸。
- [ ] 用户重编Red/Blue/TEST、核查MAP/ROM0/ROMX并实测落洞动画与存档；本次不声称已经编译成功。

## REF-348｜烧焦塔 B1F + 原版落洞通行（开发候选，待手机验证）
- [x] 1F→B1F 的11个PIT、5个独立落点及第13号楼梯接入；B1F只有第5号楼梯能返回，落点0–4绝不登记返回触发。
- [x] 复用现有 Strength 推石头原始逻辑，B1F仅添加 Gold 精确坐标禁推检查；不新增技能引擎。
- [x] 复用原电梯 `hSCY` 波形、Gold 16帧掉落坐标、16帧落地震动；无NPC、道具、剧情或野怪。
- [x] 补齐 B1F 独立 Gold CAVE/DAY 静态图块/色板/碰撞登记，修复PIT重复解析引发软复位。
- [ ] 用户本机 Red/Blue/TEST 编译并检查 ROM0≥64B、ROMX余量、旧存档；实机测11个PIT、回程梯、角色与岩石贴图、推石头和震动时序。

## REF-346｜烧焦塔两层运行资源候选（仍不可进入）
- 基线干净 Git HEAD `02a65db8`（用户 `REF-344.zip`）。REF-345 为已制作但尚未获用户应用证明的资源阶段；开发期两份正向补丁须分别基于 REF-345 与 REF-344 HEAD，不能叠加。
- [x] Gold 两张地图专用 96 tile DAY 色板与 runtime Header/Objects、14+6 原版 Warp 槽位、11个 PIT → 5个 B1F 落点、B1F Gold(17,4)原有 Strength 物件全部生成并审计；`REF346_*_candidate.asm` 故意不被 main.asm include。
- [ ] 下一批实现并实际接入 PIT 动画/即时换层、上下方向墙/跳崖、DAY Tileset/碰撞、圆朱市入口后才登记ID177/178。当前仍61图/144 Warp，游戏REF-344。
- 用户自行进行Red/Blue/TEST ROM/MAP和手机/旧存档验收；AI不编译ROM、不 Commit/Push。

## REF-345 烧焦塔资源第一阶段（仅准备，不开放）
- [x] 从最新干净 HEAD `02a65db8` 开始，冻结 Gold 烧焦塔 1F/B1F 的 2 张 10×9 原图与 720 个逐格碰撞角色、全部原版色板来源，未占 ROM0。
- [x] 核查 1F 的 11 个 PIT + 1 个 LADDER + 2 个 DOWN carpet；B1F 前 5 个 Warp 只是落点，只有第 6 个 LADDER 可以触发返回。离线审计及负向故障检查详见 `docs/REF345_BURNED_TOWER_STAGE1.md`。
- [ ] **未开放**：独立 DAY/TOWER 图块调色、B1F DAY、落洞动画与落点、26 UP_WALL / 29 HOP、双层 Warp、安全入口与怪力石头。只有源级与实机都通过才能激活 177/178；不提前增加活动地图与 Warp、不改 REF-344 版本。

## CLEAN-REF344｜呆呆兽之井验收清理（怪力专项手机通过，其余待证）
- [x] 按用户要求准备模式A三补丁双中文日志；最近核实已提交HEAD仍为0a676cb4/REF-338，未将REF-344当成Git提交。
- [x] 清理仅变更工具ROM0碰撞表预检21字节、维护文档与验收状态；游戏ASM、61图、144Warp、版本REF-344不变。
- [ ] Gold-backed主审计的旧REF-338冻结断言仍不适配当前地图数，本次不可声称综合全绿。

## REF-344 呆呆兽之井 B2F / Gold B1F 怪力石头（开发完成）
- [x] 复制联合洞穴共享 Cave 实现，激活 B2F（稳定ID185/slot60）；61张图、144条注册Warp；B1F ↔ B2F 楼梯双向。
- [x] Gold B2F 地图块和 100 WATER / 31 UP_WALL 坐标逐项对照；复用现有 Surf、方向墙、楼梯与地图标签。
- [x] Gold 的怪力石头在 **B1F (3,2)**：使用现有 `SPRITE_BOULDER + BOULDER_MOVEMENT_BYTE_2` 与 RPP 原 Strength 推石头机制，不复制新系统。原游戏需要会 Strength 且有现有 Rainbow Badge 条件；未改成 Gold Plain Badge。
- [x] REF-344 专项静态审计与负向故障注入；Gold 素材逐字节校验。
- [x] **2026-11-05 用户手机反馈**：REF-344 的怪力石头可正常推动；仅此操作确认实测通过，不推定远距离所有方向墙、三个构建版本、旧存档均已验收。
- [ ] **用户本机**编译 Red/Blue/TEST，逐一检查新MAP的ROM0≥64B/ROMX余量与旧存档，手机实际测试 B1F ↔ B2F、Surf/上下方向墙、B1F 石头四向推动、远距离 UP_WALL 推动及阻挡；当前不能算实机通过。
- [ ] B2F NPC/道具、B1F 其他剧情仍不做。通过本阶段测试后才扩下一座洞穴。

- [x] REF-343 compile hotfix: move `johto_south_portals.asm` from packed Bank `$4E` to empty Bank `$4D`; last successful MAP had only `$10` bytes slack in `$4E`, while the Slowpoke Well portal addition required 17 bytes.
## REF-343 呆呆兽之井 B1F 单层验证（当前）
- [x] 以 REF-342 当前 Worktree 为基线，只激活 `SlowpokeWellB1F`（稳定 ID184 / 活动 slot59）；活动地图 59→60，注册 Warp 140→142。
- [x] 只开放 Azalea Town Gold #6 `(31,7)` ↔ Slowpoke Well B1F Gold #1 `(17,15)`；B1F `(7,11)` 的 B2F 楼梯保留画面但不登记触发/路由，继续关闭。
- [x] 复用已验收 `JOHTO_UNION_CAVE` Cave 资源；Slowpoke B1F 的25种 Gold metatile 全部已被现有洞穴 blockset 覆盖，不新增8×8 tile/blockset。
- [x] 标准 Cave 水域/UP_WALL/尺寸改为按稳定地图 ID 选表；Slowpoke B1F 为20×18 cell、32 WATER、29 UP_WALL，不复制一套地图专用碰撞引擎。
- [x] 60张活动地图 Surf manifest 已从 Gold 原始数据重新冻结；Union B1F/B2F 与 Slowpoke B1F 共享 Cave water helper，但各自保留独立 Gold WATER 表/尺寸合同。
- [x] Map-name 合同补齐 Union B1F/B2F 与 Slowpoke B1F；地牢批量预检继续覆盖8组28图。
- [ ] 用户本机 Red/Blue/TEST + 新 MAP 验收；手机重点测试井口往返、站在楼梯上不重触发、岩壁空气墙、Surf上下岸、B2F楼梯保持无效、旧档存读。
- [ ] 只有 B1F 实机通过后再做 Slowpoke Well B2F；不要顺手加入火箭队、钢铁、呆呆兽、道具或野生遭遇。

## REF-342 地牢批量转换加固（工具/交班，不改游戏版本）
- [x] 横向盘点 Gold 8组28张主要城都地牢：Warp 触发、方向墙/跳崖、水/瀑布/漩涡、ICE/PIT、border、NITE/DARK/DAY。
- [x] 修正工具对 Gold tileset 文件名的错误假设；`TILESET_DARK_CAVE` 等共享 Meta/Coll 通过真实 `gfx/tilesets.asm` 别名解析。
- [x] 新增 `tools/johto_dungeon_batch_preflight.py`，并挂入批量转换与主迁移审计；失败时禁止继续把山洞候选当安全输入。
- [x] 写入 `docs/REF342_JOHTO_DUNGEON_BATCH_HANDOFF.md` 和 `RPP_DEVELOPMENT_PITFALLS.md`，以后批量转换先看 profile 再动地图。
- [ ] 下一验证：`SlowpokeWellB1F`，目标是只填数据/表、不再新增 Union-Cave 专用引擎分支。一次一层，用户实机通过再继续。


## REF-342 联合洞穴 LADDER 触发语义修复
- [x] 按 Gold `CAVE` collision 区分 `LADDER` 与 `WARP_CARPET_DOWN`，不再把所有联合洞穴 Warp 当成站立碰撞触发。
- [x] 1F `(5,19)/(3,33)`、B1F `(7,19)/(3,33)/(17,31)`、B2F `(5,3)` 作为 LADDER：仅从相邻格踏入时立即换层。
- [x] 人物已站在 B1F/B2F 楼梯上时，撞墙/其它方向不得再次触发；1F `(17,3)/(17,31)` 继续保持 Gold DOWN-only 地毯。
- [x] B1F `(3,3)/(3,11)` 遗迹方向地毯继续关闭，不因本修复被误开放。
- [ ] 用户手机复测三层全部楼梯“踏入触发、站立不重触发”、旧档与 Red/Blue/TEST MAP 空间。

## REF-341 联合洞穴楼层 Warp 落点修复
- [x] 将 `JOHTO_UNION_CAVE` 纳入 `DungeonTilesets`，保证同 Tileset 跨楼层仍按目标 Warp 重建坐标。
- [x] B1F `(17,31)` → B2F 应落在 `(5,3)`；不再把源坐标带到 B2F 水池边。
- [x] 同时修正 1F `(5,19)` ↔ B1F `(7,19)` 的两格落点偏移；另一组 `(3,33)` 坐标相同，行为不变。
- [ ] 用户手机复测 Red/Blue/TEST、三组楼梯、旧档与 MAP 空间。

# REF-340 联合洞穴碰撞热修（当前）

- [x] 重新逐格审计 1F/B1F/B2F 的 Gold 16×16 collision role；确认旧转换把 `UP_WALL` 错当整格实墙，三层合计造成大量空气墙/错误放行。
- [x] 不改地图像素、楼梯、边框或固定暗色；改为运行时精确恢复 `UP_WALL` 北边界语义，并恢复 B1F `HOP_RIGHT` 两格的普通落脚。
- [x] B2F 仍是本阶段唯一新增楼层；训练师、道具、Lapras、野生遭遇继续延期。
- [ ] 用户手机复测三层靠墙通道、B1F 跳崖、B2F 水边上岸和旧档。

# REF-340｜联合洞穴 B2F 单层测试候选（当前优先，待用户验收）

> 用户已确认 REF-339 联合洞穴 1F/B1F 的楼梯、边缘和固定暗色显示正常。本轮继续遵守“一层一验收”，只接 B2F，不顺手开放遗迹出口或补人物事件。

- [x] 仅新增 Union Cave B2F：固定ID115→活动slot58；活动地图58→59，登记Warp138→140。
- [x] 只开放 B1F Gold ordinal4 `(17,31)` ↔ B2F ordinal0 `(5,3)` 一组双向楼梯；B1F到阿露福遗迹的 ordinal0/1 继续关闭。
- [x] B2F 10×18 Gold源地图重新按当前已验收洞穴资源转换；只新增1个32×32运行区块，不新增8×8图块；离线逐像素渲染与Gold一致。
- [x] B2F 168个Gold WATER格接入Surf；沿用联合洞穴固定NITE暗色和已验收Gold纹理边框。
- [ ] 本批不接3名训练师、2个道具球、周五拉普拉斯、野生遭遇或剧情。
- [ ] **验收1：** 用户自行重构 Red、Blue、TEST 并检查新MAP（ROM0至少64B及相关ROMX）；游戏内版本 `REF-340`。
- [ ] **验收2：** B1F新楼梯下到B2F，再从B2F唯一楼梯返回B1F；确认不循环、不黑屏、不软复位。
- [ ] **验收3：** B2F水域Surf/上岸、四周边框与固定暗色正常；NPC/道具/拉普拉斯应仍不出现；旧档继续→保存→读取。
- [ ] **下一轮：** 只有B2F通过后，再决定先补联合洞穴人物/道具，还是转做下一座洞穴/室内。

---

# 当前项目工作总入口｜REF-338 后续规划（2026-11-04，仅文档更新）

> **本节优先于下方大量历史 TODO**。REF-338 提交状态以用户最新 `REF-338.zip` 的实际导出为准；下方旧阶段的“待提交”字样是历史快照，不代表今天还未提交。此次只整理待办/设计，**没有改游戏源码、没有编译 ROM、没有 Commit/Push**。
>
> 长期专题文档：[`docs/JOHTO_CONTENT_BACKLOG.md`](docs/JOHTO_CONTENT_BACKLOG.md)（城都洞穴、室内地图和施工路线）；[`docs/POKEMON_IDENTITY_AND_FORM_PLAN.md`](docs/POKEMON_IDENTITY_AND_FORM_PLAN.md)（物种编号/形态/图鉴身份设计）。

## A｜优先级最高：城都地图内容（独立于第二世代物种接入）

- [x] **静态核对范围**：冻结稳定地图 ID 0–221 共222个；REF-338活动地图57个（33 个室外/地形场景、13 门房、10 中心、1 向导家），尚有 **165 个没有活动登记**。活动洞穴内部只有 **Union Cave 1F**；不把预留ID、Gold素材或单个地形块当已开放。
- [ ] **P0 地图验收基线**：Red/Blue/TEST同版构建/MAP与 ROM0≥64B、旧存档继续→存→读、设备核心路线；验证当前57图实际安全。
- [ ] **P0 联合洞穴地下层**：Union Cave B1F ID114 / B2F ID115；先做楼梯、洞口、双向 Warp、碰撞、音乐、存档，不等野怪系统。现有1F ID8不等于洞穴完成。
- [ ] **P0 早期室内第一批**：若叶镇博士研究所及玩家家庭 ID117–121；吉花商店/居民家及30号道路 ID122/124/126–128；先完成可进入、可退出和基本交互。
- [ ] **P0 桔梗/桧皮室内与塔井**：Violet Mart/学院/住宅 ID129/131/132/134，Azalea Mart/炭窑/钢铁家 ID136–138；Sprout Tower 116/166/167，Slowpoke Well 184/185。道馆/剧情分阶段，不为了这次就写假训练师队伍。
- [ ] **P1 其它地下/洞穴主干**：Ice Path 70/95–98（Route44→Blackthorn 通路）、Dark Cave ID99/190、Ruins of Alph 研究所与内部 ID108–113、Burned Tower 177/178、Mt Mortar 91–94。
- [ ] **P1 城市大量普通室内**：满金、圆朱、浅葱、湛蓝、卡吉、烟墨的 Mart/House/Cafe/Pharmacy 等；逐批开放，不把室外有房屋贴图当室内完成。
- [ ] **P2 大型多层建筑**：Olivine Lighthouse 46–51、Goldenrod Dept Store 149–155、Radio Tower 179–183、Rocket Base 88–90、Underground 186–189；楼层 Warp 和场景旗标各自审核。
- [ ] **P2/P3 大型后期场景**：Tin Tower 158/159/168–176/191、Whirl Islands 52–59、Dragons Den 100/101、Silver Cave 198/201–204、Tohjo Falls 205、Victory Road 206、港口/联盟等。维护封路边界直到全部实际验收。
- [ ] **地图逐层完成状态**：为每图分别记录 `R0素材/ID`、`R1地图资源`、`R2可进出与楼层Warp`、`R3物件/NPC`、`R4剧情/遭遇/训练师`，地图通行通过不能写成剧情完成。
- [ ] **后续填充**：可交互 NPC、商店、道具、洞穴机关、野怪与训练师、道馆徽章和主线剧情独立排期，第二世代未完全接入时优先完成不依赖物种数据的室内/洞穴底座。

## B｜并行研究、暂不动编号：地区形态复用与完整第二世代

- [ ] **冻结现有物种/图鉴编号**，不批量前移、不因合并就立刻复用旧 ID。第二世代新增100只，之前清点已有35、缺65；普通编号空闲41只是编号容量，不等于资源已够。
- [ ] **可解释的合并方案**：尼多家族 6→3（省3）、伊布8种终阶→1（省7）、飞腿郎/快拳郎/战舞郎3→1（省2）、霸王花/美丽花（省1）、蚊香泳士/蚊香蛙皇（省1）、呆壳兽/呆呆王（省1）、肯泰罗/大奶罐（省1，自定义雌雄对应关系），总共**理论16个候选槽位**；不是已安全回收的空槽。
- [ ] **玩家看到的图鉴不变**：关都 #001–#151 仍逐条显示原名称、图像、顺序、独立 Seen/Owned；目标第二世代 #152–#251 也是独立条目。形态合并只发生在内部 `Species+Form`，不是玩家可见“地区形态附属页面”。
- [ ] **架构前置**：实现 `Dex ID ↔ (Species,Form)` 映射、形态独立名称/技能/图鉴/性别/繁殖/进化目标、形态持久标记容量、旧档版本识别与迁移，才考虑旧 Species ID 再分配。
- [ ] **按家族先试点、验证后回收**：建议先霸王花/美丽花，再尼多家族和伊布多分支；关都旧档、PC/队伍/育成屋、训练师、野生、捕获、进化与图鉴需要一起回归。不要按相似动物或御三家跨世代强行挂靠。
- [ ] 第三及后续世代现有物种哪些保留/移除待单独决定，**本轮不删除任何宝可梦**。

## C｜立即执行顺序

1. **先解决REF-338当前ROM/MAP/旧档验收缺口**，不在不确定基线上增加风险。
2. **先开展 Union Cave B1F/B2F + 前期普通室内**，每次最多1–3张关联地图，保证能够进入、返回、存读档。
3. Species/形态映射方案独立研究并做最小试点，**不作为城都室内地图的阻塞项**。
4. 每一批按 `docs/JOHTO_CONTENT_BACKLOG.md` 更新 R0–R4 状态，严禁只按活动地图总数报告游戏完成度。

---

## CLEAN-REF338｜烟墨市中心与城都 Gold 边框收口（待用户双提交）
- [x] 对齐烟墨市已开放 Gold Center 后事件负向注入的审计错误 ID：`only_gold_center_door_open`，保留错误事件必须被拦截的检查。
- [x] 联合洞穴 1F 的 `$21` 运行时边框只改注释，明确是 NPC-243 的不透明、不可通行专用边框，不等于 Gold 原版 `$09` 岩壁像素。
- [x] REF-338 57张活动地图、134条 Warp、十家中心、六处户外错误边框的 Gold 综合静态审计；1672/1672 PASS_STATIC_ONLY。
- [x] 完成模式A三补丁＋双中文提交日志，验证互斥应用与隔离／反向还原。
- [ ] 用户自行按模式A分两次 Git Commit；没有在此轮由助手 Commit 或 Push。
- [ ] 用户本机新构建 Red/Blue/TEST、核对 ROM0≥64B、相关 ROMX Bank 余量以及旧档继续→保存→读取。
- [ ] 若后续仍出现边缘树墙闪变，查 BG/VRAM/地图滚动的动态路径；此轮只核实静态源码，未逐帧验证。
- [ ] 全量 `python -m pytest -q` 本环境中断在约80%时；须在用户完整环境复跑并记录0失败（独立审查旧错误已在专项8/8中修正）。

## REF-338 环境热修｜海岸树林边框全量审计（待实机）
- [x] 57张活动地图逐项扫描 Gold attributes 与运行时对象边框；修正 5个海岸水边框 `$05→$35` 及卡吉镇岩石 `$05→$71`，保留室内、门房、桐树林专用 tileset 重映射。
- [x] 检查吉花市142个水格的4260次 viewport 块访问，确认三块地图边框缓冲区索引未越界；增加六类旧值故障注入。
- [ ] 用户本机 RED/BLUE/TEST 构建与 MAP ROM0≥64B；吉花市相同点连续冲浪/出入水/菜单/Continue，检查西侧及南侧树墙不再错误出现；回归浅葱/Route40/41/湛蓝海岸和卡吉镇边框。
- [ ] 若再现帧间跳变，须记录连续视频/状态，以确认是否还有 VRAM 传输或地图重建层错误（静态 Gold 边框修复不能证明动态问题全消）。

## REF-338｜烟墨市（Blackthorn City）宝可梦中心开发候选（优先于以下历史阶段记录）
- [x] 从 REF-337 正式 HEAD 开发，新增 Gold 5×4 BlackthornPokecenter1F ID85／slot56，启用烟墨市 Gold 门 `(21,29)`。
- [x] 室外 Warp 第三字节为目标室内编号0，不是原版 Gold 第5门来源序号；双地毯 DOWN 出门及回城路由互不串位，原有地图、中心不改号。
- [x] 57张活动地图／134条 Warp，治疗成功记录独立，START 仅关联已解锁的现有 Blackthorn City Fly 点；不开放周边其他建筑或后期两家中心。
- [x] 独立 Gold 资源/门口及故障注入审计、全仓库静态与核心单元测试；本阶段仅开发补丁，不提供正式清理三件套。
- [ ] 用户本机 Red、Blue、TEST 实际构建及新 MAP，ROM0≥64B、Bank 余量与旧档回归；手机检查烟墨市进门左毯、双毯出门、护士治疗、START 与附近已关闭房门。

## CLEAN-5.62.337｜当前清理三件套与验收边界（优先于历史 TODO）
- [x] 用户 `REF-337.patch` 对 HEAD `19c349b2` 独立应用并与窗口 REF-337 候选的3200个文件逐字节一致。
- [x] 用户回复 REF-337 圆朱市／卡吉镇两项落点修复“没问题”；先前 REF-335 两座中心的进出、护士、START 验收保持有效。
- [x] 主 Gold 静态审计和不带重型 Gold 来源的全套 Johto Python 单元测试复跑，修正旧合同与离线审计遗漏，不改任何游戏运行 ASM、地图和版本。
- [ ] 用户实际 Red/Blue/TEST 新 ROM 与 MAP 验证 ROM0≥64B／相关 ROMX；旧存档继续读写及剩余手机路径仍需实际确认。
- [ ] 用户按清理包选择 01 或 03，使用 02 进行工具反向隔离，再自行进行游戏功能与工具审计两笔 Commit／Push。
- [ ] 下阶段三家中心：烟墨市／白银山附近／石英高原，不包含本轮。

## REF-337｜圆朱市与卡吉镇宝可梦中心入场落点修复（待用户构建/实机复验）
- [x] 根据用户《REF336，测试视频.mp4》定位两项问题：圆朱市中心进入黑屏；卡吉镇中心进入后落在右侧地毯。
- [x] 根因是室外 RuntimeObjects 的第三字节是**目标地图的 destination warp ID**，不是 `JohtoRegisteredWarpRoutes` 的来源 ordinal。圆朱市 `(27,23)` 原写4，卡吉镇 `(13,15)` 原写1；两家室内各只有两个一楼入口 Warp，Gold 室外门均指向室内第1个 Warp，因此目标编号都应为0。
- [x] 保留注册路由中的来源序号：圆朱市仍为4、卡吉镇仍为1；保留室内出口回城目标及双地毯独立登记。修复仅把两个室外入口的目标 Warp ID 改为0。
- [x] 新增故障注入：把圆朱目标 ID 恢复为4或卡吉目标 ID 恢复为1，专项审计必须失败；同时从 Gold 原版确认两家入口的 `destination_warp_number == 1`。
- [x] 游戏版本升为 `REF-337`（等长标签），同步当前版本审计合同。未改变地图数量、稳定 ID、Warp 路由来源 ordinal、治疗/START/Fly 逻辑。
- [ ] 用户本机重新构建 Red/Blue/TEST 与 MAP，检查 ROM0≥64B、相关 ROMX Bank 余量；重点确认圆朱市中心不再黑屏，卡吉镇从门口进入落在左侧地毯，左右两个室内出口仍各自回城。
- **边界**：本轮不编译/链接 ROM，不做 Git Commit/Push；静态审计与补丁回放不能替代用户新 ROM 实测。

## REF-332 提交前死代码清理补充
- [x] 原用户工作区与 DEV-339 最终版逐文件一致，仅正式 CLEAN 文档未在用户工作区。
- [x] 移除不再执行的 Kanto 动画末尾 Johto 治疗记录回调及无调用者的旧 helper；审计改为保护 Gold 专用动画结束后记录，加入旧回调复活负向测试；工具 `if False` 死分支删除。
- [ ] **因为移除旧 ASM 指令，应重新构建 Red/Blue/TEST 并核查 ROM0≥64B、ROMX 及必要的 Kanto／Johto 治疗路径**；静态检查并非新 ROM 验收。

## CLEAN-5.62.332｜REF-332 用户验收后的正式清理（2026-11-03）

- [x] 用户确认 **Pokémon → Fly 按 START 定位最后成功治疗地点**在实机正常；过去 `REF331.mp4` 的入口误判已由 `DEV-338` 修正，不能再误写成道具普通 Town Map 的 START 问题。
- [x] 先前用户确认 `Cherrygrove City` Gold 风格室内、护士对话，且 REF-330 地毯/卡顿已正常；DEV-337 的室内分派提前返回不冒充有 profiler 证明的性能修复。其余未单独实测内容不扩大验收。
- [x] DEV-339 更新48张活动地图、107 Warp 的工具合同和失败快照；Gold主审计1518/1518、2104 ASM预检、48图三表、全仓库五组727通过/49跳过/0失败（统一整批执行曾超时）。
- [x] 按模式 A 准备清理三件套：已应用 DEV-339 → 清理版增量、工具审计隔离、干净 HEAD `300e0a4c...` → 清理版累计全量及两份中文日志；清理只改维护文档，游戏运行代码和版本保持 `REF-332`。
- [ ] **用户本机完成两笔 Git Commit／必要时 Push**，并提供更新后的真实 HEAD；清理包本身不是已提交证明。
- [ ] **存量验收缺口**：随包 Red REF-332 MAP ROM0余97B；Blue/TEST同版 MAP、完整设备回归及 Gold 治疗精灵球动画逐帧仍缺独立证据。Teleport、战败返程、其它 Johto Center、PC 存储与 Johto Nest 未开放，禁止将其写为本版完成。
- [ ] **下一阶段**：在提交后逐个使用 Gold 5×4 与共享登记逻辑接其它 Pokémon Center；先做独立功能补丁与设备验收，不把下一座中心混入 REF-332 的清理提交。详情 `docs/CLEAN_REF332_ACCEPTANCE_AND_HANDOFF.md`。

---

## DEV-338 / REF-332 待实机验收

- 视频 REF331.mp4 确认 Pokémon→Fly START 仍在按当前城镇选点（Route29 无动作、Mahogany Town 选 Mahogany）。源码已修改 Fly START 为按已记录的上次治疗地点（目前只支持 Cherrygrove City），保留活动+到访门禁及其他功能。
- 请对照 `docs/DEV338_FLY_START_LAST_HEAL_VIDEO_FIX.md` 进行 Fly START 实机测试，勿以普通道具 Town Map 的 START 代替。确认治后、跨路、飞走后均定位 Cherrygrove；如果失败，读取 `$D795/$D796`，区分记录和菜单。
- 前一版声称的室内“优化”只是分派提前返回，没有帧数测量；用户说 REF-330 已正常，不把它列为新故障。

## DEV-335 / REF-329｜Gold 风格 Cherrygrove Pokémon Center 源码修复
- [x] 从 REF-312 交接包 NPC-243 找回专用 Gold 5×4 室内视觉/碰撞/调色板并做无损 tile-ID 重新编号；共享布局支持未来其它 Johto 中心，不改 Kanto 图块。
- [x] 将 Johto 上次治疗记录从原提前分支调整到 Yes 治疗动画完成出口；Town Map START 校验 magic+ID。No 不写；Kanto 恢复点隔离；仍不开放 Teleport/战败/PC存取。
- [x] 增加 Gold 像素/碰撞/成功治疗路径综合审计、负向用例与 48图数据表检查。
- [ ] REF-329 用户本机 Red/Blue/TEST ROM 与 MAP、ROM0≥64B、ROMX 新 Bank 放置验证；关东中心/Johto中心外观、护士动画、两出口实机测试。
- [ ] 治疗前与 No 后 START 不改变；Yes 后前往 Route29/30 再 START 应回 Cherrygrove City；存档重进后保持。实机未通过不能继续推广别的中心。

## DEV-334｜Cherrygrove City 首座共用 Pokémon Center（REF-328，开发候选）

- [x] 活动地图48张（前47槽不动）、稳定ID123/槽47；`Cherrygrove City`原有`Guide Gent's House`不变；接入中心真实Gold门口和共用7×4 Pokémon Center室内模板、护士治疗、三条双向Warp（累计107条）。
- [x] 按共享地图/门房的登记思路实现复用：新中心只添加地图ID/资源/入口/出口/恢复地点登记，不单独重写护士引擎。 Gold原版5×4室内源文件单独保留，当前视觉是Kanto共用模板，不冒充原版Gold像素版。
- [x] Johto上次治疗中心保存到独立2字节带哨兵记录；不写Kanto`wLastBlackoutMap`。仅治愈后普通Town Map START回`Cherrygrove City`；否则回当前地标。Kanto START保持原语义。
- [x] 新增`tools/johto_pokecenter_334_audit.py`和负向故障注入，连接统一迁移审计。详见`docs/DEV334_CHERRYGROVE_SHARED_POKECENTER.md`。
- [ ] **用户本机Red/Blue/TEST构建＋MAP**：ROM0剩余≥64B，浮动ROMX放置与紧张Bank容量；**手机实测**中心门口UP进入、室内双出口、护士No/Yes、存读档与Johto/Kanto两个地区的Town Map START。已验收旧门房不要求全面重测。
- [ ] 下一阶段：验证可用后改造恢复地点**数据表**并接入其他城市中心；随后才规划Teleport/战败安全回程、PC存储／二楼，不因一座中心可治愈而自动开启。
- **边界**：版本`REF-328`，本轮不由AI编译/链接ROM、Commit/Push；开发ZIP只有两份互斥补丁，英语地名按游戏文本。

## DEV-333｜Kanto Town Map能力移植到Johto（REF-327，开发候选）

- [x] 对照Kanto普通地图、Fly、Nest三入口真实代码；共用Johto 45地标/47活动图/11 Fly门禁，不改变碰撞与剧情。详见 `docs/DEV333_KANTO_TO_JOHTO_TOWN_MAP_FUNCTION_PORT.md`。
- [x] Johto普通地图START快速定位当前玩家Gold地标；SELECT继续回`New Bark Town`；Kanto START仍使用上次治疗地点。**Johto尚无治疗点历史数据，暂不能声称移植“上次治疗点”语义。**
- [x] Johto Fly START仅在当前位置为活动且到访的Fly地点时定位，否则保留选择与轴；SELECT回第一个已解锁候选；LEFT/RIGHT仅在`Lake of Rage`真实解锁后进入特殊地点轴；上下返回城市轴仍验证到访与活动。保留A/B与飞行动画后的双门禁。
- [x] Nest仍使用Kanto原有分布；城都缺乏wild encounter数据，不能把Kanto栖息地位置错误映到Johto。
- [ ] 用户本机编译Red/Blue/TEST检查ROM0>=64B及ROMX空间（用户蓝版旧`$17`只剩29B）；并实机检查`Ecruteak City`、`Route 45`、`Lake of Rage`、`Blackthorn City`的START、SELECT、LEFT/RIGHT、UP/DOWN、A/B与Kanto回归。
- [ ] 后续等真实Gold Pokécenter/LastHeal与Johto野生遭遇数据接入后，再做最近治疗点与Nest完整等价。交付测试阶段仍用两份互斥正向补丁，不编译ROM，不提交/Push Git。

## DEV-332｜Town Map 三入口菜单专项审计（基于 REF-326，工具-only）

- [x] 按用户澄清，今后测试指引与汇报中地点采用**游戏显示的英文名称**（如 `Ecruteak City`、`Olivine City`、`Blackthorn City`），不是要求修改游戏英文或引入汉字字体。
- [x] 蓝版 REF-326 用户反馈“实机测过没问题”；用户提供 MAP 摘要 ROMX `$17` `39 B -> 29 B`（-10B），约1.01MB整体剩余。该摘要不是 Red/TEST 或 ROM0 最新容量证据；不得把已验收项目重复列作本轮必测。
- [x] 为 Item Town Map、Fly、Pokédex Nest 三入口建立独立菜单流程合同，并接入统一迁移审计；检查45地标回卷、Kanto/Johto分派、共享WRAM跨Bank名称、A/B退出、Fly两重解锁和最终Warp校验，以及保留Kanto特殊地点轴。负向测试涵盖误入禁飞目的地和B键路径混淆。
- [x] 设备检查指南采用游戏英语地名，见 `docs/DEV332_TOWN_MAP_MENU_TEST_MATRIX.md`。**本轮未改游戏ASM/ROM/地图/地名/输入规则，游戏版本仍 REF-326。**
- [ ] **产品选择仍待决定**：是否将 Johto START 改为上次恢复地、Johto Fly LEFT/RIGHT 添加特殊地点轴、Nest 加入 Johto 分布。不能把“当前不同”直接算作 Bug 而擅自实现。
- [ ] Red/Blue/TEST 的完整 MAP 容量与未覆盖菜单场景继续按实际构建与设备证据认定；静态工具通过不等于实机通过。开发交付只出两份互斥正向补丁；不编译ROM、不做Git Commit/Push。

## DEV-331｜Town Map 名称复制运行时边界保护（REF-5.62.326，开发待验）

- [x] 在 Bank `$35` 的 `LoadJohtoBrowseEntry` 中对 30B `wBuffer` 限定最多 29 字符并强制写入末尾 `@`；短名行为/坐标返回/保存页调用方的 BC/DE 无改变。47活动槽/45地标/11 Fly 候选及全部地图功能不改。
- [x] 将 DEV-330 的静态名称容量审计升级为运行时截断路径合同；负向测试覆盖计数 29→30、没有终止写入、失去递减、反转结束条件、丢失 BC 栈恢复。保留原静态全表地标最长长度限制。
- [ ] ROM Red/Blue/TEST 本机构建和新 MAP 空间、关都/城都设备抽查仍待用户验证；静态/补丁检查不是链接或实机测试。
- [ ] Town Map START/SELECT、Fly 快捷定位/特殊轴、Nest 城都分布语义仍需先定产品操作规则，本次不改。
- **交付边界**：从 DEV-330 已应用工作区的增量补丁，或从干净 REF-325 / HEAD `300e0a4c4afece275db40a09558b5810d7deb8f4` 的累计全量补丁；二者互斥，只选其一。开发阶段不编译 ROM、不做 Git Commit/Push 或正式提交日志；版本 `REF-326`，测试版标签不变。

## CLEAN-5.62.325｜下一阶段任务：城都／关都 Town Map（城镇地图菜单）功能对比

- [x] 用户设备确认 DEV-329 Route46 门毯左右换道和 Route29 向上入门已正常；本轮 CLEAN 不再修改地图运行代码。
- [x] 重新运行 Gold 综合静态审计 1438/1438、47 张地图三表长度检查与核心 57 项 pytest，均通过。**全仓库本轮复跑因超时未全部结束**，不可把历史数字视为本轮通过。
- [x] **DEV-330 静态调查**：完成道具 Town Map／城都45地标浏览、47槽地标归属、START/SELECT、城都Fly 11项与关都特殊轴、图鉴Nest底图、Bank／菜单退出的逐入口差异矩阵；Gold `landmarks.asm` 城都45项顺序与坐标逐项匹配。详见 `docs/JOHTO_KANTO_TOWN_MAP_PARITY_REPORT.md`。本次没有修改游戏执行指令或47张野外地图的碰撞。
- [x] **DEV-330 工具 P0**：Route44 审计按现行 `jp` 分支恢复绿灯，新增东侧出口误封、南北误开放故障注入；同步修复历史 Surf 测试缺失 Route45 的快照并增加移动分派负向验证；补上 Town Map 30B `wBuffer` 名称终止和溢出防回归。静态工具通过不等于手机/ROM通过。
- [ ] **P0 产品选择**：决定城都普通 Town Map 的 START 是上次恢复地还是若叶镇；Fly 是否支持类似关都的 START 最近恢复地和 LEFT/RIGHT 特殊目的地轴；Nest 是否需显示城都栖息地。未决定前不擅自修改现有操作，且不做野外剧情、洞穴、训练家或碰撞修改。
- [ ] **P0 菜单设备抽查**：关都/城都道具地图初始标记、上下回卷、START/SELECT 与 B退出；圆朱/浅葱/烟墨重复打开、跨 Bank 长名；城都 Fly 已访问城市的 A/B 与图鉴 Nest 返回。详见上面的报告。
- [ ] 用户本机保留最新 Red/Blue/TEST 构建 MAP 证据，ROM0 剩余至少64B；未取得新 MAP 前不声明链接容量已通过。

## DEV-329｜29/46号道路门房双入口与门毯换道修复（REF-325，47 张活动地图）

- [x] Route46 外部双门毯 `(7,33)/(8,33)` 增加左右换道 BeforeStep；AfterStep 用 `E=3`，不得被当成向下碰撞 Warp。
- [x] Route29 门口 `(27,1)` 增加从 `(27,2)` 朝 UP 的精确 DOOR/STEP_ON 阈值；到达 ID74 后保留原版落点与向上穿过门房的门口规则。
- [x] 将门房行为审计、Warp 到达审计和 Gold 门房库存纳入主审计；13 座活动门房、38 个地毯格、ID74 七条 Gold Warp 路由强制检查。
- [x] Field Moves 审计增加 Route45/46 的跳崖落地保护分派检查；Gold 对照 Route45 83 个 HOP 格/88 个安全方向、Route46 19 个 HOP 格/20 个安全方向，全部与运行表一致。
- [ ] **用户本机实测**：Route46 两个外部门毯从左/右互换，确认不传送；从29号道路 `(27,2)` 向上进入门房；门房内向上出 Route46、向下出 Route29，两个方向各走一次。
- [ ] 重新编译 Red/Blue/TEST 并检查新 MAP：ROM0 至少64B，Bank `$53` 有空间；本轮未由 AI 编译/链接。
- [ ] 跳崖无需逐个手机手测108个方向；静态 Gold 对照已逐项核对88+20个合法方向和 Route45/46 落地保护，设备只需抽查连续两层、侧向跳崖与普通下坡各一处。
- [ ] 不新增地图、不改山洞内部、不做剧情或 NPC；活动地图保持47张。

## DEV-328｜南下通路测试（REF-324，47 张活动地图）

- [x] 接入 Route45、Route46、Route29Route46Gate 的原版地图和运行时登记；更新 Surf/跳崖、Town Map、音乐、双向连接、门房 Warp。
- [x] 对29号道路 NORTH 与46号道路 SOUTH 互相加载 Gold 原版显示预览，不提前开放实体边缘直接通行。
- [x] 接入强制南下审计，且故障注入能识别缺失预览、Warp 目标变化和实体边缘误开放。
- [x] Gold 综合审计和所有80个 Python 测试文件分组通过（各组见交接；有跳过），ASM符号预检通过。
- [ ] **用户本机 RGBDS 编译**：Red/Blue/TEST MAP 的 ROM0 ≥64B，Bank 43/53 等剩余空间足够；本轮未由 AI 构建 ROM。
- [ ] **用户实机**：烟墨市 SOUTH→Route45 NORTH、Route45 WEST↔Route46 EAST、46号道路两格门口→ID74门房→Route29、反向可返回；确认29号道路 NORTH 的预览、不穿过地图边界，门房骑车与歌曲一致。
- [ ] 冰之通路内部、城市房屋、训练家／道具／剧情均继续排除，不纳入本轮完成度。

## DEV-327 测试范围 / 设备复验

- 当前仅修复卡吉镇→Route44 跨地图屋顶配色、Route44/Blackthorn Gold `$71` 边框；无新增活动地图或剧情。
- 用户新 ROM 检查连续滚动画面、Route44 南缘岩壁和 Blackthorn 边缘；编译/ROM0 与最终设备效果待验。

## DEV-326｜Blackthorn City 室外地图测试候选（待 ROM 验收）

- [x] 仅接入烟墨市外部，不接冰之通路内部、不接 Route45/46、不做剧情和 NPC。
- [ ] 本机链接 Red/Blue/TEST ROM，检查 ROM0≥64B 和 Bank53 MAP。
- [ ] 走 Route44 EAST↔Blackthorn WEST（Gold 行18..35），确认 SOUTH 只显示原版 Route45 预览不可穿越。
- [ ] 确认 Surf 80 格/跳崖 47 格以及地图名显示。

## DEV-325 Route44 东缘画面修复（待手机验收）
- [x] Gold Blackthorn 西缘显示预览接到 Route44 东侧，保留已有物理阻挡。
- [x] 历史视觉接缝审计覆盖新 Route44，并加入源码和预览数据故障注入。
- [ ] 手机新 ROM 校验右侧岩壁、东边不越界、卡吉镇往返；新 MAP ROM0≥64B。
- [ ] 不接烟墨市、冰之通路、NPC 或剧情。

> **当前优先级（DEV-326）**：只扩城都野外地图，不做剧情。烟墨市外部本轮为测试候选；冰之通路洞内不接，Route45/46 下一轮按单张地图分开做。老的“下一步做湖区剧情”属于历史记录，不适用。

## DEV-324 当前地图扩展开发（REF-5.62.320）

- [x] Route44 ID69 / slot42 Gold 原版地图、角色网格、卡吉镇双向西接缝、Surf/跳崖和地图名称登记。
- [ ] 等待用户本机 ROM 编译、MAP 空间和实际走图验证。
- [ ] 之后继续开放下一张**地图**（冰之通路或其相关地形），不是推进剧情。
- [ ] 本阶段不接训练师、道具、事件和野外剧情。

## DEV-323｜当前 REF-319 工作区的测试门禁加强（开发候选，未验收）

- [x] 以用户新上传 `REF-319.patch` 为工作区来源，原始 `REF-319.zip` 导出确认干净 HEAD `a167b2ad2bc8b12d3cb777c7120c008f7fdf8a5b`；正向可应用、反向可校验。此前另行生成的 REF-320 清理包**不属于用户当前工作区**，不可叠加或作为新 Git HEAD。
- [x] 已复测工作区 REF-319 Gold 静态综合审计与 Python 测试；在此基础上修复历史 `approved_phase` 被注释版号误导和多版本标签放行的风险，并新增负向样例。Lake 移动分支入口增加调用/寄存器/判断顺序断言及故障注入，避免“源码里有调用名称但先 `ret` 退出”仍全绿。
- [x] 删除错误暗示 ZIP 解压覆盖的 `APPLY_PATCH_README.txt`；保留工作区原本的一处湖区 Town Map 名称大小写修正及其它原有修改，**本轮没有再修改游戏 ASM**，游戏内继续 `REF-319`，42 张活动地图。
- [ ] 本轮为**待用户测试的开发版本**，只交两个互斥正向补丁：已应用 `REF-319.patch` → DEV-323 增量；已确认 `a167b2ad...` 干净 HEAD → DEV-323 累计全量。无需反向隔离补丁、中文 Git Commit 日志；AI 不编译 ROM、Commit/Push。
- [ ] 既有 REF-319 的旧 MAP 不能冒充最新编译；若后续计划提交，则按用户确认后的测试结果再做正式收口。下一批湖区房屋和剧情继续等待独立规划与运行验收。

## CLEAN-5.62.319 / REF-5.62.319｜Route43—愤怒之湖室外链正式收口（2026-11-02）
- [x] 用户已实机确认 REF-317 的 ID66 北侧门毯可正常出门、左右换道、向上离开并向下回踩；随后确认 REF-319 愤怒之湖与跳崖“没什么问题”。不再把这些已验收行为列为待测。
- [x] 最终保留 42 张活动地图；ID65/67/66/68 分别为 Route43MahoganyGate、Route43、Route43Gate、LakeOfRage。Route43 北侧与 Lake 南侧按 Gold 五条真实可走线双向连接，其余预览边缘继续封闭。
- [x] LakeOfRage 使用 Gold 20×18 原图、40×36 精确 role grid、300 WATER、5 Cut、6 HOP；ID68 陆地移动已接入精确 role-grid 分派，避免回退通用 tile passability。`(4,28)` 与 `(6,28)` 为连续两层跳崖，不改成普通 FLOOR。
- [x] 正式清理前按用户要求仅跑本轮相关工作区全量：Lake 32/32、Route43 回程 28/28、ID66 46/46、历史接缝 37/37、地点名 132 项、门房音乐/骑车 508 项、3 张活动表 ASSERT、10 个本轮相关 ASM 文件局部符号；Field Moves 42 图/4732 WATER/16 Cut/190 HOP；相关 pytest 137 passed + 5 subtests passed，0 failed。
- [x] 清理采用模式 A 双提交：功能与游戏资源一笔；`tools/`、负向测试和维护文档一笔。当前已确认 Git 基线仍为分支“常规功能备份”HEAD `c4890820e06b5bb361ab663f40680117c59c2e70`，未假定 REF-307～319 已提交。
- [ ] 最新 REF-319 MAP 文件未随本轮清理输入提供；AI 不编译/链接 ROM，因此最终 ROM0 `>=64B` 与相关 ROMX 剩余量仍需下次用户导出 MAP 时复核。REF-318/319 没有新增 ROM0 运行指令，不能据此替代链接后容量证据。
- [ ] 下一阶段：愤怒之湖两栋房屋、红色暴鲤龙、渡、训练师/道具及后续火箭队剧情。若参考文件缺失，直接向用户索取；禁止用网上不完整资料补齐。

## REF-5.62.317 / DEV-320｜Route43 ID66 北侧门毯修复（待设备验收）
- [x] 读取 REF-316.zip，确认内容包含 DEV-319 当前源码，ROM 版本标签此前未同步。
- [x] 修复 ID66 北侧 `(17/18,31)` 门毯：精确 BeforeStep 允许从 `(17/18,30)` 向下回踩、两格之间左右换道；AfterStep E=3 只表示换道，CollisionExit 仍只接受 E=1。
- [x] ID66 北侧角色网格继续 fail-closed；不把两格全局改成可走。ID65 南侧 `(9/10,51)` 不新增 BeforeStep 放行，y=52 森林边界仍负责碰撞返回。
- [x] 更新版本标签 REF-317，更新 ID66 gatehouse profile 和内部防回归测试；审计覆盖重入、换道、E=3 非出口、DOWN/E=1 碰撞返回及侧墙故障注入。
- [x] 内部验证：ID66/Route43 专项 46/46；Route43 返回审计 28/28；纵向门房 profile 审计通过；Surf 活动地图 41 张/19 张水图；12 座门房/36 格门毯；相关 pytest 139 passed、8 skipped、23 subtests。7 项 DEV-312 未来门房测试作为历史快照跳过，不再把已激活 ID66 当作 inactive。
- [ ] 用户设备构建后验收出门、左右换道、上行离开、下行回踩、向下碰撞返回；确认 ROM0 >=64B。AI 不编译 ROM。
## REF-5.62.315 / DEV-317｜Route43 Gold 原版上下邻接画面修复（待设备验收）
- [x] 根因：DEV-316 的 `JohtoRoute43RuntimeHeader` 使用 `db 0`，没有 NORTH/SOUTH 连接预览；仅验证 Route43 自身 270B 原图，未验证邻接地图显示。
- [x] 按 Gold/参考分支恢复北侧 Lake of Rage 与南侧 Mahogany Town 的 11B 连接记录；南侧复用 Bank `$53` 已有 `JohtoMahoganyBlocks`，北侧增加 Gold 原版 360B 只读预览镜像。
- [x] 保持 Route43 北/南物理边界关闭，Lake of Rage 与 ID66 仍 inactive；Route43 南端仅经 ID65 两格 Warp。
- [ ] 用户本机编译 Red/Blue/battle-test 并实测：Route43 南端应显示 Mahogany Town 门房建筑，不再以默认树林填充；北侧预览与 Gold 对齐；确认双向门房 Warp 仍正常及 ROM0 >=64B。
- **交付边界**：本轮只做源码/静态合同，不编译 ROM、不生成 MAP、不 Commit/Push；增量 REF-314→REF-315 与全量 REF-306→REF-315 互斥不可叠加。

- DEV-314（REF-5.62.312）：完成 REF-311 的 39 地图测试合同修正、Warp 顺序合同补齐，以及纵向门房公共阈值运行逻辑；下一步才接 Route43 室外与 ID66。
- 机制说明：`docs/JOHTO_VERTICAL_GATE_RUNTIME_314.md`；ID66/Route43/LakeOfRage 仍未开放。
## REF-5.62.310 / DEV-312｜未来 Route43 门房复用接入准备（tools-only）

- [x] 记录用户反馈：此前六座门房已完成；此前要求复测的门房也已测试，未发现问题。停止反复要求测试旧门房。
- [x] 从 Gold 确认未来 stable ID65 `Route43MahoganyGate` 与 ID66 `Route43Gate`：均为 5×4 `NorthSouthGate.blk`，`TILESET_GATE/GATE`，上端两格 DOOR（UP/STEP_ON），下端两格 WARP_CARPET_DOWN（DOWN/COLLISION_ONLY）。
- [x] 证明未来两图可复用 ID19 的紧凑 5×4 JOHTO_GATE 运行布局及原生 `Gate_Coll` 通用路径；扩展源级 Gate_Coll 执行器为 profile 驱动的任意 stable ID，不再写死 6/19/102。ID65 与 ID66 各完成 218 条源码级相邻步进，Gold 碰撞期望一致。
- [x] 新增 `johto_gatehouse_future_profiles_312.json` 与 `johto_gatehouse_onboarding_312.py`，检查 Gold 布局、门口角色、方向、目标 Warp、到达自动步进、事件数量、通用碰撞分派与 inactive fail-closed。已接入 `johto_pilot_migration_audit.py`。
- [x] 分开保护两座地图事件：ID65 Officer + `EVENT_CLEARED_ROCKET_HIDEOUT` 对话；ID66 Rocket 收费 scene/callback、1000 元收费和相关 event flags。两者不并入共享碰撞函数。
- [x] ID65/66/67/69 保持 stable-slot `$FF`，活动地图数 38；Route43/Route44 未激活，无新增 Warp、地图、NPC 或 ASM 运行代码。
- **版本**：本轮只改 tools/tests/docs，开发包版本 `DEV-312`；游戏内保持 `REF-310`。下一次真正新增并激活门房运行代码时才提升至 `REF-311`。
- **交付边界**：无 ROM 编译、无 MAP 新构建、无 Git Commit/Push。

## REF-5.62.310 / DEV-311｜三座原生 Gate_Coll 门房完整通用碰撞路径源码追踪（工具-only）

- [x] 核实 ID6 桔梗门房、ID19 遗迹北门房、ID102 遗迹南门房仍走 `Gate_Coll`，但并非三套独立代码：三者共用原有 `JohtoOverworldSouthLandDecision` 的 E=2 通用回退、`CollisionCheckOnLand`、`CheckForJumpingAndTilePairCollisions`、`CheckTilePassable` 与同一 `gfx/tilesets/gate.tilecoll`。它们没有使用 REF-303 圆朱专用入毯 helper。
- [x] 扩展受限 ASM 源指令执行器：实际执行 `JohtoOverworldSouthLandDecision`，验证三个 stable ID 均返回 E=2；随后逐条执行 `CheckTilePassable` 的前向 tile 读取、`wTilesetCollisionPtr` 指针解引用、`Gate_Coll` 列表扫描与 `$FF` 终止分支。前向 tile 由当前 `.runtime.blk`、`johto_gate.bst` 和 Gold 坐标计算，并核对四方向 `GetTileAndCoordsInFrontOfPlayer` 的 aCoord 采样偏移。
- [x] 与 Gold walkable roles 比较：ID6=172、ID19=218、ID102=172 条室内相邻移动；现有 South／公园五座 1,019 条轨迹和圆朱 ID23／62 各 172 条模拟继续保留。十座活动门房现均有其实际后端的源级路径追踪或专用 helper 模拟。
- [x] 新增故障注入：破坏 `CheckTilePassable` 比较寄存器、把 ID102 错送入 South role-grid 分支、改动前向 aCoord 探测位置，三种错误均须 FAIL；原有删除 `Gate_Coll` 可走 tile 的数据故障注入继续保留。
- [x] **没有迁移游戏运行代码**：ID6／19／102 本来已经共用同一份 RPP 通用 `Gate_Coll` 引擎，并无三套重复 ASM 可合并。强行改成 Gold role-grid 会增加每图数据／分派并改变已成熟的碰撞和 DOOR/Warp 交互，没有已证明的 ROM 节省或行为收益；保留原生后端更稳妥。
- [x] 用户确认此前六座门房均已完成，且助手此前要求复测的门房也已测过、未发现问题；不再重复安排 ID6／11／13／18／19／102 等旧门房的同一轮测试。源码追踪仍不等于完整 ROM CPU 仿真，但用户已完成相应实机检查。
- [x] 全量测试共 527 项分五批执行：506 passed、21 skipped、100 子测试通过；单次 `pytest tools/tests` 在 300 秒运行限制内约 79% 处超时，而各批次分别完成。该现象属于单进程整套执行的未定位问题，不等同于某项功能测试失败；后续需独立调查测试进程状态／顺序依赖。
- **版本与交付**：仅修改 `tools/`、测试和维护文档；游戏 ASM、地图、图块、版本字符串、ROM Bank 与存档均不变，继续 `REF-5.62.310`／`REF-310`。DEV-311 未提升游戏版本是工具-only 的有意规则，不是漏改。增量补丁以当前已应用 DEV-310 的工作区为前置；累计全量以导出记录的干净 HEAD `c4890820e06b5bb361ab663f40680117c59c2e70` 为基线，累计包括 DEV-307～310 和本轮 DEV-311。两份补丁互斥；AI 不编译 ROM、不 Commit/Push。

## REF-5.62.310 / DEV-310｜Gold 门房配色回归和公园柜台颜色修正

- [x] 用户新 MAP：Red/Blue REF-309 ROM0 各69B，Bank `$4E` 各162B；相较原 REF-306 Red MAP 的143B，核实 DEV-309 节约19B，且 ROM0 满足64B底线。该 MAP 不是 REF-310 新构建证据。
- [x] 十座活动门房区分两组：八座 `JOHTO_GATE` 紧凑重排96张子图与 Gold 像素/颜色标签匹配；两座公园 ID104/105 `JOHTO_PARK_GATE` 为 Gold 原序96图，旧绿色／棕色 palette-set 索引错用了 Kanto 通用室内 RGB（底色与 Gold 不同）。现仅替换两个索引为共享现有 Gold 专用 RGB；布局、Sprite、NPC、Warp、碰撞、禁骑车不改。
- [x] 新增 REF-310 来源级颜色审计、96 张 Gold 原图逐 tile 检查、RGB 核对及颜色回退故障注入；游戏内版本统一为 REF-310，更新旧审计版本断言。
- [x] 用户实机确认公园门房柜台颜色已与 Gold 接近，颜色修正无明显问题；用户此前也已实测圆朱东西门房与公园南/东门房通行、换道和禁骑规则。
- [ ] REF-310 Red、Blue、battle-test 新 MAP 与 Bank 余量仍需本机构建证据；夜间/关都颜色全覆盖若未测，作为普通全局回归保留，不重复测试白天柜台和既有门房通行。详见 `docs/JOHTO_GATEHOUSE_PALETTE_310.md`。

## REF-5.62.309 / DEV-309｜普通门房角色网格公共尺寸尾段（开发候选，待 ROM 复测）

- [x] 对照 Gold 原图、REF-303 双门房入毯引擎和 DEV-307／308 源级轨迹后确认：十座活动门房原本**已经按类型共享碰撞路径**，不应将全部门房强行改成一种碰撞算法或外观。
- [x] 只在 ROMX Bank `$4E` 的 `JohtoSouthSpatialRoleAhead` 合并 **5 个 10×8 角色网格尺寸初始化**：ID11、13、18、23 的相应 South 角色分支与 ID105 的 Gold 角色**数据查询分支**共用 `.gate10x8` 的 `B=10/C=8`。各图自己的 `HL` 角色指针仍独立；ID105 实际步行继续走 `JohtoParkEastGateMatureStep` 专用成熟掩码，**不转用错误的 Gold 角色网格**；公园南门 ID104 继续 8×8。
- [x] 按固定 RGBDS 指令字节长度静态计数，原 5×10=50B、现 4×(3+3)+3+2+2=31B，理论在 Bank `$4E` 减少 **19B**；没有改 ROM0 指令，游戏内版本号由等长 `REF-306@` → `REF-309@`，所以不增加该字符串的 ROM0 长度。**未编译、未链接、未取得新 MAP，不能声称已实测节省 19B。**
- [x] 新增错误注入：将公共宽度误写为 9 时，真实 ASM 步进必须抓到把 (9,1) 墙格错当作越界的现象；统一版本号审计更新到 309，继续保留现有十座门房全面审计。
- [x] 用户提供 REF-309 Red/Blue MAP，确认 ROM0 余量与 DEV-309 Bank `$4E` 节省；用户报告既有六座门房已完成，且之前要求复测的四座（ID23/62/104/105）通行、禁骑及配色均无异常。
- [ ] REF-310 新 MAP 的 ROM0 `>=64B`、Bank `$4E` 及其他紧张 Bank 余量仍待新构建 MAP；不再重复要求既有十座门房走动测试。
- **版本和补丁前置**：正式源码候选 `REF-5.62.309`／游戏内 `REF-309`（普通与测试构建统一标签）；本轮增量基于**已应用 DEV-308 的完整 REF-306 工作区**，累计全量基于原始干净 `REF-306` 上传 ZIP／导出 HEAD `c4890820e06b5bb361ab663f40680117c59c2e70`，累计包括 DEV-307 和 DEV-308。二选一不可叠加；用户未证明 DEV-307/308 已独立提交，不推定有新 HEAD。开发期不生成正式 Git 提交日志；AI 不编译 ROM、Commit 或 Push。

## REF-5.62.306 / DEV-308｜其余门房 South／公园东实际 ASM 行走分支复核（开发中；仅工具）

- [x] 在 DEV-307 的全地图数据级对照之上，对 **ID11／13／18／104** 执行 `JohtoSouthSpatialRoleAhead` 原始 ASM 的地图分派、方向／目标格、边界、行号索引和角色字节读取；对 **ID105** 执行独立的 `JohtoParkEastGateMatureStep` 原始 ASM，包含两字节行掩码及位移分支。全部与 Gold 原版可走／不可走区域比较。
- [x] 源级逐步轨迹新增 **1,019 条室内相邻移动**：ID11=172、ID13=218、ID18=218、公园南 ID104=186、公园东 ID105=225；当前数据与源码均一致。源级执行器不接受未知指令，避免静默套用 Python 理想算法掩盖 ASM 分支回归。
- [x] 增加源指令故障注入：公园东 x9 门毯判断被改坏、South 朝下错误变成朝上、综合审计只改 ASM 不改掩码也应 FAIL。原有 DEV-307 的 624 格／1,581 步**数据解码审计**和 ID23／62 各 172 步共享函数模拟继续保留。
- [x] DEV-311 已补足 ID6／19／102 的 legacy `Gate_Coll` 源码级分派与 `CheckTilePassable` 指令追踪（172／218／172 步）。四个 South gate 的 `JohtoSouthMatureDoorFence` 在源级执行时仍使用已解析闭门列表作外部叶函数；ROM0 调度、室外 Warp、人物碰撞、移动帧和骑车／音乐仍非 ASM 模拟对象，需用户本机触发验证。
- [x] 用户确认此前六座门房已完成；此前助手要求复测的既有门房也已实测且没有发现问题，不再重复要求相同的地毯进出、方向 Warp、墙/柜台阻挡和公园禁骑测试。
- [ ] Red／Blue／battle-test 的 REF-310 新 MAP、Bank 余量和旧存档完整回归仍需单独构建证据；这不影响已确认的门房实机反馈。
- **变更范围与版本**：仅 `tools/` 源级执行器、原审计和测试以及 TODO／踩坑记录。**游戏 ASM、室内地图、NPC、音效、版本均不改变**，保持 `REF-5.62.306`／`REF-306`。DEV-308 增量以已应用 DEV-307 为前置；累计全量以原上传干净 REF-306／已记录 HEAD `c4890820e06b5bb361ab663f40680117c59c2e70` 的真实文件状态为前置。两份补丁互斥，用户未确认 DEV-307/308 已提交。

## REF-5.62.306 / DEV-307｜城都剩余门房行为与各自布局复核（开发中；仅审计，不改变 ROM）

- [x] 重新核对 REF-306 后的开发主线：**先保证其余八座门房的实际地毯／地面／墙壁通行正确**，不把批量补 NPC、对话或比赛事件当成本轮目标；ID23／62 的警员试点正式保留。
- [x] 逐图比对 Gold 原版：普通横向 ID6／11／102、普通纵向 ID13／18／19、公园南 ID104（8×8）、公园东 ID105（10×8）；保留各自原始布局，不追求统一外观。
- [x] 为其余八座补上离线数据级全房间对照：624 个 8×8 地图格和 1,581 次房内相邻目标移动。分别按 legacy Gate_Coll 真实图块探测、South Gold role grid、公园东成熟掩码及四个地毯例外读取；结果进入既有 `johto_gatehouse_behavior_audit.py`，新增走廊地面阻断及柜台放行等错误注入。
- [x] 继续保留 ID23／62 各 172 次**ASM 指令级模拟**；其它八座的新检查是**碰撞数据解码与 Gold 对照**，不是新增八套 ASM 模拟，更不是 ROM／手机实测。
- [x] DEV-311 已将 ID6／19／102 的原生 `Gate_Coll` 控制流纳入源级追踪；它们仍共用原版通用碰撞引擎，不迁移到圆朱专用后端。后续如设备发现方向、步进、Warp 或门房入口异常，再对对应路径做最小运行代码修复。
- [x] 用户确认此前六座门房已完成，并确认此前要求复测的门房均已实际走过、未发现异常；不再重复安排既有门房测试。
- [ ] 仍需在首次激活 Route43/ID65/66 时，对新门房本身进行一次对应布局的实机验收；不能用旧门房验收替代新地图验收。
- **版本**：本轮未修改 ROM、地图、游戏版本号或二进制资源，继续 `REF-5.62.306`／`REF-306`。项目原 `TODO` 的其余 NPC 工作为独立后续事项，本轮不执行。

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

### REF-305 验收清单

- [x] REF-306 已按朝上实际取样登记柜台**左下 tile `$0E`**；REF-305 使用 `$00` 为历史错误，柜台碰撞仍保持阻挡。
- [x] 将玩家正确交互站位改为南侧 `(5,4)` 面朝 UP；柜台 `(5,3)`；警员 `(5,2)` 面朝 DOWN。
- [x] 新增 `SPRITE_JOHTO_OFFICER` `$64`，复用 GuardSprite、使用 Gold `PAL_NPC_RED` 对应的 `PAL_OW_RED`；全局 `SPRITE_GUARD` 蓝色保持不变。
- [x] 修正 `$64` `SPRITE_JOHTO_OFFICER` 的 12-tile 加载分类，并补齐柜台、颜色和 sprite 加载故障注入。
- [ ] 用户本机以 REF-306 重新核对 Red／Blue／battle-test 三种构建均显示同一 `REF-306`，并确认战斗测试功能隔离正确。
- [ ] 生成最新 MAP，核对 ROM0 至少保留 64B 及相关 ROMX Bank 余量。
- [x] 用户 REF-306 实机视频确认 ID23／62 均可在柜台南侧按 A 触发各自不同对话，警员为红色；其他姿态／多 ROM 组合仍另验。
- [ ] 验证关都原有 `SPRITE_GUARD` 仍为蓝色，其他门房、门毯、Warp 和骑车行为不变。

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
- [x] 正式 Red／Blue 与 `BATTLE_TEST_BUILD` 统一使用 `REF-304` 游戏内短标签（项目正式版本为 `REF-5.62.304`）；移除 `TEST-NNN` 显示分支，但保留测试构建宏与测试功能隔离。
- [x] ID23／62 各接入一个 Gold 来源警员对象，独立 TextPointers／对话，使用原版对象加载、精灵显示和 A 键对话路径。
- [x] 新增 NPC 专项审计与九项负向故障注入，检查对象缺失、精灵／坐标错误、跨门房文本指针、错误对话和测试版本号回流。
- [ ] 用户本机重编 Red／Blue／battle-test，确认三个 ROM 的菜单／Options 版本字符串都显示 `REF-304`（对应项目正式版本 `REF-5.62.304`），且 BATTLE_TEST_BUILD 专用功能仍只在测试构建生效。
- [ ] 实机测试 ID23／62：警员显示与朝向、A 键对话、文本完整分页、从门房离开再进入、东西门房来回切换；确认 NPC 不消失、不重叠、不串台。
- [ ] 通过试点后按 Gold 原版逐座恢复其余 6 座普通门房人物；两座公园门房最后单独恢复比赛日／非比赛日 Officer、捕虫大会参赛者与事件回调。
- [ ] 仍属开发候选：静态审计不代替 RGBDS 链接或设备实测；最新 MAP 的 ROM0 至少保留 64B，重点核对 Bank `$51`／`$53` 新对象与文字数据的实际空间。没有本机 MAP 时不得声称空间验收通过。

## TODO｜统一唯一游戏版本标识，取消独立 TEST-NNN 版本号

- [x] **统一版本规则已在源码实现**：正式 Red／Blue 与 `BATTLE_TEST_BUILD` 使用同一 `GameVersionText`（当前 `REF-306`），不再显示独立 TEST-NNN；不同构建是否在用户本机一致仍须实测。
- [x] `data/game_version.asm` 已移除独立 TEST-NNN 文本选择，普通／测试构建读取相同 `GameVersionText`；`BATTLE_TEST_BUILD` 测试功能编译开关保持不变。
- [ ] 保留 `BATTLE_TEST_BUILD` 真正承担的测试隔离功能，包括测试套件、WRAM 测试别名、测试流程、测试专用 NPC／入口等；本任务只取消第二套版本号，不得把测试功能删掉，也不得把测试功能编入正式 ROM。
- [ ] 全量检索并清理当前仍生效的 `TEST-NNN` 版本合同：`tools/` 审计器与测试、版本门禁、`FEATURES.md`、`README.md`、`PROJECT_DELIVERY_RULES.md`、`TODO.md`、当前交接文档及构建摘要。所有当前版本检查统一改为校验同一个 `GameVersionText`，不能再要求同时存在 `TEST-NNN`。
- [ ] 正式版与战斗测试版如需在文件层面区分，只使用 ROM 文件名后缀或独立 build manifest（例如 `release`／`battle-test`）；ROM 内菜单、Options 和版本元数据中的游戏版本字符串必须完全相同。
- [ ] 历史 Commit、旧交接文档和旧 MAP 报告中的 `TEST-NNN` 保留为历史事实，不回写伪造旧记录；但历史测试号不得再参与当前版本选择、构建判定或交付门禁。自动生成的 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 不手工修改，应按项目流程重新导出上下文。
- [ ] 增加正反向测试：普通 Red、Blue 与 `BATTLE_TEST_BUILD` 构建的 `GameVersionText` 必须逐字节相同；测试专用套件只存在于测试构建；正式构建不包含测试套件；所有当前工具均不再依赖独立 `TEST-NNN`。
- [ ] 用户本机重新构建 Red／Blue／battle-test 三种产物，核对游戏内显示、ROM／MAP 元数据、文件名／manifest 与构建类型一致，并按项目要求检查 ROM0 至少保留 64B 及相关 ROMX Bank 余量。

## TODO｜恢复各门房独立的 Gold NPC 精灵、对象与事件

- [x] ID23／ID62 两座活动门房已分别加入 Gold 来源 Officer（各一人）并经 REF-306 视频确认独立对话；**另外八座门房仍待 NPC 恢复**，不能因为共用碰撞引擎就认为这些人物已接入。
- [ ] Gold 原版 10 座门房共有 **31 条 `object_event` 定义**，按稳定 Map ID 分别恢复，不可合并成一份通用 NPC 列表：ID6 `Route31VioletGate`（2：Officer、Cooltrainer F）；ID102 `Route32RuinsOfAlphGate`（3：Officer、Pokefan M、Youngster）；ID19 `Route36RuinsOfAlphGate`（2：Officer、Gramps）；ID11 `IlexForestAzaleaGate`（2：Officer、Granny）；ID13 `Route34IlexForestGate`（3：Teacher、Butterfree、Lass）；ID18 `Route35GoldenrodGate`（2：Officer、Pokefan F）；ID104 `Route35NationalParkGate`（3：比赛日／非比赛日 Officer 条件对象、Youngster）；ID105 `Route36NationalParkGate`（12：比赛日／非比赛日 Officer 条件对象、10 名捕虫大会参赛者）；ID23 `Route38EcruteakGate`（1：Officer）；ID62 `Route42EcruteakGate`（1：Officer）。
- [x] ID23 与 ID62 已保留各自独立的 Gold 对话（新芽镇／PROF.ELM vs. MOUNT MORTAR），REF-306 实机视频已分别触发；共享碰撞引擎不共享人物文本。
- [ ] **共享引擎与人物事件严格分层**：`JohtoGateHorizontalCarpetInbound303` 只负责 ID23／ID62 的下一步门毯碰撞判定；它按 `wCurLocalMapID` 选择门毯坐标，不负责加载人物、脚本或事件。每座地图继续使用自己的 Runtime Header、TextPointers、MapScript 和 RuntimeObjects；NPC 精灵、坐标、移动模式、调色板、脚本和事件标志必须留在对应 Map ID 的独立数据中。
- [ ] 恢复 NPC 时逐条对照 Gold `object_event`：精灵类型、坐标、移动模式、移动范围、调色板、脚本标签、事件条件，以及场景／回调／背景事件均须匹配；所有 Map Header／Object／Script／Text 指针必须符合所在 Bank 与项目既有 far-call 规则。
- [ ] 公园门房必须单独处理：ID104 有比赛日与非比赛日 Officer 切换；ID105 有捕虫大会场景、回调、事件旗标、Officer 切换和 10 名参赛者的动态显示。先实现并审计所需事件状态，再启用对应对象；不得只摆人物精灵而留下失效脚本或错误比赛流程。
- [ ] 新增门房 NPC 审计：逐地图核对 Gold 预期对象清单与 RPP 实际对象清单，检查对象数量、sprite、坐标、movement、palette、script／event flag、重复对象和跨地图串用；加入缺失对象、错 Map ID、错脚本及公园条件对象故障注入。逐座实机交互，并测试地图切换、存档／读档后的对象状态。
- [ ] Gold 10 座门房原版共 31 条对象事件：ID23／62 已恢复 2 条；剩余 8 座门房的 29 条对象事件及公园条件剧情继续明确标记为“尚未接入”，不得宣称全部完成。


## REF-5.62.303｜门房共享入毯引擎与配置表（正式 REF-5.62.303／测试 TEST-234；开发候选）

- 以已提交、干净的 `27a2086219b56238e26844676f3a5328e5b567ee` 为唯一基线；本轮不重复叠加 FIX-301/302、旧工作区补丁或 CLEAN-302 的清理包。
- ID23 圆朱西门房与 ID62 圆朱东门房使用一份 Bank `$53` 的 `JohtoGateHorizontalCarpetInbound303` 和两条坐标配置；西门房 Bank `$4E` 只通过已有 far-call 机制调用。保留两侧向外 Warp、边界、地面/墙掩码、单车规则与已验证的东/西通行。
- 其它 8 座活动门房仍使用各自已验收的 Gate_Coll、Gold 角色网格或公园东门房成熟阻挡掩码，不强行统一不同碰撞后端。公园两门房仍遵循 Gold `INDOOR` 禁骑车，普通 Gold `GATE` 维持原骑车许可。
- 使用统一源级 ASM 解释器覆盖两座门房各172条相邻步进，需验证配置漂移、调用遗漏、方向分支错误故障注入；保留 10 座、32个登记地毯以及音乐与骑车审计。源级结果不代替 RGBDS 重链接或设备验收。
- **版本识别修正**：基于上一版正式 `FIX-5.62.302`／测试 `TEST-233`，本轮显示为正式 `REF-5.62.303`／测试 `TEST-234`，避免用户用新旧 ROM 交叉验收时无法分辨；原测试构建的 `BATTLE_TEST_BUILD` 分支不改变，只更新版本文本。同步更新已有工具中的版本合同与测试。
- 仍属开发候选：只准备从当前已应用 REF-303（旧显示版本）到本轮带版本号候选的增量补丁，以及从确认 HEAD 到本轮带版本号候选的累计全量补丁。两者互斥；不制作正式清理三件套／Git 日志，不执行用户 Git Commit/Push、ROM 编译或链接。

## CLEAN-5.62.302｜门房地毯入毯修复正式收口

- [x] MAP-300、FIX-301、FIX-302 累计源码已进入清理状态；活动地图 35→38，新增 ID62–64 的圆朱东门房、Route42、Mahogany Town 室外，Route43／44、Mt. Mortar 洞口及 Mahogany 室内继续关闭。
- [x] 修复 ID62 东门房地毯上下换道；FIX-302 进一步修正 ID23 西门房与 ID62 东门房从普通地面／室内侧方进入登记门毯的方向性移动，不改变成熟角色掩码、Gold 原图、Warp 目标或外向碰撞守卫。
- [x] 完成 10 座活动门房／32 个门毯格策略审计；ID23／62 各模拟 172 条地图内相邻移动，并对上下及侧向入毯缺失执行负向注入。
- [x] 清理前审计：门房 14/14；MAP-300 83 项及 14 项故障注入；音乐／骑车 386 项；Gold 综合迁移 1013/1013；Surf 38 活动图／18 水图及 2 项故障注入；Field Moves 38 图／4360 WATER／10 CUT／176 HOP；ASM 2092 文件；3 张表 ASSERT 与自测通过；pytest 480 passed、21 skipped、90 subtests、0 failed。
- [ ] 用户本机重新编译 Red、Blue、TEST，并检查最新 MAP 的 ROM0 至少保留项目要求的 64B，以及 Bank `$53` 的实际余量；旧 MAP-300 不是 FIX-302 容量证据。
- [ ] 手机分别测试 ID23／62：Y3 向 DOWN 进入上门毯、Y6 向 UP 进入下门毯、室内侧向进入、上下门毯换道、回到普通地面；核对只有正确外向方向触发 Warp，错误方向不传送，墙格仍阻挡；步行与自行车均测。
- [ ] 对其余 8 座门房做最小进出烟测，确认本轮共用门毯逻辑没有影响 Gate_Coll、Gold role grid 或 Park 专用掩码策略。
- [ ] 用户核对清理三件套并自行执行两笔 Git Commit／Push；本环境不代提交。

## CLEAN-5.62.299｜40号路→41号水路→湛蓝市室外正式收口（2026-11-01）

- **已确认 Git 基线**：分支 `常规功能备份`，干净 HEAD `c7acd823340b298637acec9042f5524cec1e014e`，基线游戏版本 `FIX-5.62.298`。本轮累计差异同时包含游戏运行代码/地图资源与独立工具、测试和维护文档，因此按项目要求使用**模式 A 双提交**。
- **用户实机反馈**：用户已从浅葱方向实际走过新增水路，未发现明显通行问题；Surf 可正常下水/上岸，音乐正确，湛蓝 Fly 能解锁，普通 Town Map 能看到新增区域。该反馈可作为本轮主水路与地图菜单的正向设备观察，但不扩大为 Red/Blue 两版全部边界、所有旧存档或所有封闭入口都逐项验证。
- **功能提交范围**：活动地图 32→35，新增稳定 ID 27–29 的 Route40、Route41、Cianwood City 室外；接通浅葱 WEST↔Route40 EAST、Route40 SOUTH↔Route41 NORTH、Route41 WEST↔湛蓝 EAST；三图采用 Gold 原始 `.blk` 与成熟参考碰撞/水域角色，新增 WATER 466/1699/519 格；接入 Surf、湛蓝 Fly、Town Map/地点名、GSC 音乐和湛蓝屋顶。Route41 漩涡岛洞口/Whirlpool、湛蓝室内及未审计剧情继续 fail-closed。
- **Bank 与 MAP**：新增西海运行层单独放在 ROMX Bank `$52`，避免继续挤 ROM0。用户提供的 `.299` Red/Blue MAP 均标记 `MAP-5.62.299 / TEST-231`；两版 ROM0 都剩 **64 B**，Bank `$4E` 剩 **74 B**，Bank `$51` 剩 **11,578 B**，Bank `$52` 剩 **8,695 B**。因此达到项目 ROM0 `>=64 B` 下限，但 ROM0 仍无额外余量，后续继续优先使用 ROMX。
- **工具提交范围**：把活动地图/水图/连接/Field Moves/Surf/Fly/地点名等累计合同升级到 35 图；新增 `tools/johto_west_sea_runtime_gate_299.py`，锁定 Gold/成熟资源、三组互逆连接、Surf 边界、封闭入口和 Bank `$52`；升级历史阶段测试，使其继续保护原能力而不把旧的 32 图状态误当永久常量。开发者审计仍不挂入用户 Makefile/RGBDS 构建链。
- **清理前复核**：`.299` 专项门禁 68 项 `PASS_STATIC_ONLY`，3 项负向故障注入通过；Surf 门禁 35 张活动图 / 17 张含 WATER 图通过；Field Moves 为 35 图 / 4240 WATER / 9 Cut / 165 HOP 通过；ASM 局部符号 2091 文件通过；Gold 综合迁移审计 `934/934 PASS_STATIC_ONLY`；完整 Python 回归 `469 passed, 18 skipped, 82 subtests passed, 0 failed`。
- **三件套/双提交顺序**：①当前已应用 `.299` 开发候选→最终清理状态；②最终清理状态→仅保留第一笔游戏功能的工具/审计反向隔离；③`c7acd823...`→最终完整清理状态。①与③互斥；先应用②提交功能，再 `git apply -R` ②恢复工具/文档并提交第二笔。Git Commit/Push 仍由用户自行执行。

## MAP-5.62.300｜圆朱东门房→42号路→满金镇开发候选审计补强

- 当前开发候选：活动地图 35→38，新增稳定 ID 62–64 的圆朱东门房、Route42、Mahogany Town；Route43、Route44、Mt. Mortar 洞口及满金镇室内入口继续关闭。正式游戏版本 `MAP-5.62.300`，测试版本 `TEST-231` 不变。
- 对照 Gold 原始 `Route43.blk`（270B）与 NPC-5.62.243 成熟 `JohtoRoute43.blk`（10×27，270B），原始字节一致。满金镇北侧当前三行×10列预览与成熟 Route43 最后三行逐字节一致，因此保留现有 ASM 显示数据；只在 WRAM 边框显示，不激活 Route43、不开放碰撞或 Warp。
- 修复旧 `test_north_gate_wrong_rby_source_fails` 的故障注入：当前运行代码使用 `jp z, .sourceValid`，旧测试仍匹配 `jr`，替换没有发生，导致错误来源修改被误报通过。测试现在按真实 `jp` 指令注入错误来源。
- MAP-300 专项测试的成熟参考路径现在兼容 `JOHTO_RPP_EAST_STAGE77_SOURCE`、项目标准 `JOHTO_RPP_REFERENCE_SOURCE` 和 `NPC_SOURCE_ROOT`，避免按项目标准验证命令运行时静默跳过。
- 强化 `johto_east_runtime_gate_300.py`：直接读取 Gold 与成熟参考 Route43 字节、验证 10×27 几何、三行预览源数据、行顺序、10 列拷贝宽度及 WRAM 三行目标；增加错误字节、错误源行和错误拷贝宽度的负向注入。开发者门禁仍不接入 Makefile/RGBDS 构建链。
- 本次审计补强增量只修工具、测试与 TODO，不改现有 MAP-300 游戏 ASM、地图资源、Bank、存档布局或版本号。静态审计不等于 ROM 链接/手机验收；用户仍需本机按 MAP-300 路线复测东门房双向、Route42 双向、两条 Mahogany 通道、Y=8 封闭、骑车、Cut/Surf/HOP、地图滚屏与旧地图回归。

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

## FIX-5.62.295｜冲浪实机回归

- [x] 诊断`.294`圆朱市Gold水角色表虽注册，但`JohtoOverworldSurfDecision`未接当地ID，之前Surf覆盖审计误报通过。
- [x] 修复ROMX的Gold Surf／安全上岸分派，加入主审计和故障注入。
- [ ] 本机新ROM/MAP：确认ROM0≥64B、Bank $48容量充足。
- [ ] 手机：圆朱市湖边按A启动Surf、背包使用Surf、连续水上移动、返回陆地；检查其他地图Surf无回归。

## MAP-5.62.294｜37号路／圆朱市运行候选本机验证清单

- 在已检验的 MAP-293 Gold 资源基础上，接入 Route37 与 EcruteakCity 运行 Header、双向 NORTH/SOUTH 邻图镜像、稳定 ID/28 活动槽、ROMX $51 同 Bank 脚本、陆地空间角色、边界分派、音乐／Town Map／地点名。保留 Route38 和圆朱西门房为尚未开放的来源候选。
- 新增 `tools/johto_corridor_runtime_gate_294.py` 并挂入综合审计，针对连接源偏移、显示宽度、碰撞实际分派、同 Bank 脚本和封闭入口设负向检查，不以资料来源检查替代真实运行层验证。
- 项目版本 `MAP-5.62.294`、`TEST-231`。此处为待链接与设备确认的运行候选；缺少用户最新 MAP，不证明 ROM0 剩余 ≥64B 或新 Bank 实际可以链接，也不声称手机验收。

## MAP-5.62.293｜37号路／圆朱市共用基线，38号路西线备料（游戏版本仍 FIX-5.62.290）

- [x] 交接ZIP及Gold、NPC-243参考能读取；Route37/EcruteakCity/Route38EcruteakGate/Route38完整原图源及候选阻挡资料已离线核对和分开保存。
- [x] Gold三地图连线源阶段批处理成功；6条预期有向连接偏移已核对；新增强制源审计及故障注入。
- [ ] **运行接入未开始**：先完成37号路(ID21)和圆朱市(ID22) Bank/角色/碰撞/屋顶/Fly/门房与双向通路，再开放ID23/24。
- [ ] 圆朱市Gold候选/NPC成熟2格、Route38 4格阻挡不一致须人工逐格审查；缺少38号路门房同名成熟掩码时必须保持未激活。
- [ ] 正式运行候选完成后重新链接Red/Blue/TEST并用新MAP验证ROM0≥64B，手机测往返/骑车/草丛/Cut/Surf/跳崖/屏幕可视接缝。

## FIX-5.62.290｜CLEAN 收口及下一阶段入场限制（2026-10-31）

- [x] 用户确认35号路北接36号路右上角残留树林消失，已走通的路线暂未报告其他异常；保留此前报告的成熟森林、公园门房修复，不新增未证实的全项目手机验收。
- [x] 最新用户 `FIX-5.62.290.patch` 已含 `TOOL-291`、`TOOL-292`，无需重复应用；差异3个ASM文件14处`jp`必须保护。正式 `FIX-5.62.290`，测试 `TEST-231`。
- [x] 通用连接门禁从真实20条有向边枚举、7处高风险条带；旧Route30/32源偏移及右侧预览错误做了错误注入，新增未经审核连接拒绝交付。
- [ ] 用户设备需要用当前 `.290` 重新编译Red/Blue/TEST并保存对应最新MAP，ROM0剩余≥64B且银行容量正常；本轮没有拿到新的 `.290` MAP，不用旧 `.282` 84B冒充最新结果。
- [ ] 后续如扩37号路或新门房：先取完整Gold/NPC参考；并先审Bank/脚本/对象、边界分派、成熟碰撞、Warp正确槽位、音乐骑车、草丛遮挡、四方向显示条带和防越界，再做开发候选。
- [ ] 用户在本地按模式A检查并提交两笔Git，不由助手执行Commit或Push。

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

## FIX-5.62.288｜公园外围越界、东门房空气墙与长草（待用户新ROM验收）

- [x] 公园及两座新门房实际边界检测接入；东门房成熟阻挡掩码；Park长草遮挡；静态故障注入。
- [ ] 用户本机编译Red/Blue/TEST，新MAP核对ROM0≥64B，检查Bank $4E容量。
- [ ] 实机各门房双向Warp及横移、骑车围栏外围、Park长草遮挡、旧遗迹门房回归、关闭Bike Song音乐续播、Save/Continue。
- [ ] 以上通过才允许进一步扩图或制作清理三件套。

## FIX-5.62.287｜待实机验收

本机编译FIX-5.62.287，核实ROM0至少64B；分别从Route35／National Park／Route36进入和退出两座新门房，回归旧Route36遗迹门房。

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

## FIX-5.62.282｜TOOL-5.62.283｜35号路来源准入（未开放运行地图）

- [x] 复检最新 `.282` 干净 HEAD 与已验收音乐/门毯状态；确认21张活动地图、Gate共享Gold布局20B与35号路Warp/拓扑来源。
- [x] 修复 `johto_rpp_pipeline.py` 的6图旧接入复核白名单：改为核对真实21张Header和稳定ID活动槽，旧错误源可以通过负向测试发现。
- [x] 添加35号路＋满金北门房Gold来源准入、180B道路长度/30B北部预览/Warp/连接偏移和防误开放门房审计。
- [ ] **阻断项**：当前ZIP缺少 Gold `maps/Route35.blk` 完整180B文件及独立Gold/NPC交接压缩包的可读实体；必须取回完整Gold源、运行现有转换/来源审计后才能将2张地图正式接入。此阶段不改ROM正式版本、活动地图数或测试版。
- [ ] 后续再完成35号路与门房的Gold碰撞、音乐续播、自行车、左右地毯、出入方向、场地技能、北接36号路和未开放国家公园入口的真实运行实现与用户手机验收。

## FIX-5.62.282｜CLEAN｜本轮已验收收口、下一阶段准入

- [x] 用户确认 .281 桐树林北门房34号路侧两格地毯可左右移动、骑车不再被阻挡。
- [x] 用户确认 .282 门房音乐问题发生于**自行车＋Bike Song Off**，修复后正常；普通行走之前已正常。保留未测试音乐模式为待复测，不把整体门房音乐宣称全部实机通过。
- [x] 用户于2026-10-31提供 .282 Red/Blue MAP：ROM0 `SLACK=$0054=84B`，双版均超过64B安全下限；版本说明匹配 FIX-5.62.282/TEST-231。
- [x] 更新两项因最新 MAP 失效的旧测试条件：Bank $48 确认装载 Johto Violet Field Skills，而非为空；ROM0 低余量负例动态读取最新 MAP，不能硬编码旧85B。保留32B拒绝断言。
- [x] 本轮按正式清理模式 A 准备功能与工具审计的两笔 Git 提交，不在 AI 环境 Commit/Push，不改 ROM 正式版本。
- [ ] 下一批（独立开发补丁）：接入满金市北门房 `Route35GoldenrodGate` 与35号路 `Route35`；先以 Gold/成熟 NPC 核尺寸、边框、连接偏移、Warp 内外左右通行与 DOWN 碰撞入门、来源音乐续播、骑车许可、Cut/Surf/跳崖/地点名，不得同时开放国家公园未验收入口。
- [ ] 设备上其余五种音乐模式、所有五座门房逐方向、昼夜/场地技能、Save/Continue 与下一批地图实测仍按真实覆盖单独登记。

## FIX-5.62.282｜五座活动门房音乐续播及 Bike Song Off 缓存修复（开发候选）

- 从 `.281` 已修复工作区继续，不重复修改森林门房地毯、34号路／满金市地形。用户反馈门房内应延续进入前道路／城镇的歌曲与播放进度，尤其是最近启用的两座桐树林门房。
- 实际运行问题一：`home/audio.asm` 中 `CompareMapMusicBankWithCurrentBank` 只是 `ret`；骑车并关闭 Bike Song 的路径此前执行 `cp $2`（Carry=1），随后 `bit` 不改变 Carry，导致“当前歌号已播放则直接返回”的检查被 `jr c` 跳过，每次重新发送音乐请求。该存根明确清除 Carry，且不得抑制不同歌曲正常换曲。
- 实际运行问题二：`JohtoPilotLoadMapMusic` 的桔梗市侧合法来源分支缺少 `jp .sourceValid`，落到桐树林南门房校验，结果错误回退31号路主题；仅补回合法分支，不改来源登记及其它地图。
- 扩充既有 `tools/johto_gate_music_bike_audit.py`，通过小型 ASM 条件跳转解释器验证全部5座活动门房的每一个合法来源与错误来源在 RBY、GSC 场景选路中的最终选择；增设 Warp→音乐加载→同曲缓存、Bike Song Off 时 Carry 清理检查与8项专项/反向测试。新门房遗漏来源或续播机制被删会让综合审计失败。
- Gold 原版／成熟 NPC 参考分支仅作为选曲与骑行条件依据，不直接使用旧项目的物理地图编号；旧交接快照没有完整 `tools/` 可执行代码，不能宣称旧审计可运行。
- 正式版本 `FIX-5.62.282`，`TEST-231` 不变。源码静态审计无法测量 ROM 中实际播放指针；未自行编译 ROM 或提交 Git，用户仍需本机重编 Red/Blue、核对新MAP ROM0≥64B，实测五座门房入出双方、步行/自行车 Bike Song On/Off 及五种音乐模式。

## FIX-5.62.281｜34号路门房地毯横向通行与骑行回归

修复两格已注册 Warp 误列入未开放门槛黑名单；增加活动南线Warp与封锁坐标不相交的自动审计。待新Red/Blue ROM、MAP和手机左右横穿／骑行／出入门房验收。

## FIX-5.62.280｜合并工作区的全项目静态复核及正式版本校正（开发候选）

- **版本实际生效**：`data/game_version.asm` 普通版从 `FIX-5.62.276` 修正为 `FIX-5.62.280`，覆盖已经累积的 `.278` 工具及 `.279` 游戏修复；测试 ROM 专用 `TEST-231` 不变。字符串字节长度不变、无新 ROM0 指令，不以旧 MAP 宣称新构建验收。
- **完整开发候选**：以 `.276` 用户实际 Worktree ＋ `.278` ＋ `.279` 已交付内容逐层合并；森林成熟碰撞/Cut/Surf/昼夜配色、跳崖输入清理、桧皮镇西侧补图、34号路四列通行及满金市北部预览均保持原状。
- **飞行解锁防回归**：新增 `tools/johto_fly_visit_audit_280.py` 并接入原城都迁移总审计；交叉核对11个稳定飞行目的地的独立事件、实际地图注册、已访问事件位、飞行切换二次检查和 Gold 原始安全落点。当前五座活动城镇对应真实可走落点；另六座仍预留，不因为地名可浏览而自动解锁。加入错误注入和实际版本/项目标题一致性测试。
- **复核范围**：按 Gold 原图执行全部活动地图的 Surf/Cut/跳崖、南线空间水格、森林成熟模块和昼夜图色、门房音乐/骑车、地点名牌及 Town Map、Route34/Goldenrod 边界、原始编译前符号和三条表长 ASSERT。此处均为**离线审计**，不是模拟器执行或设备验证；未开放室内/Route35 不擅自解锁。
- **实测工具运行结果（Gold源参与）**：迁移总审计314/314；ASM局部标签2084文件；全工具测试318项中317通过、1跳过、0失败；21张地图 Gold 场地扫描统计水格1098、Cut树8、跳崖角色116；南线342处水格专项通过；门房音乐／自行车41项、地点名牌及 Town Map 69项、Fly 50项静态核对均通过。旧室内反向测试因临时夹具少拷贝 `engine/johto_land_collision_gateway_272.asm` 曾报7个 FileNotFoundError，已修正测试复制列表并在 Gold 环境下重跑通过。唯一跳过的测试依赖用户本机生成的RGBDS MAP。
- **容量与真实验收**：随 ZIP 的 `.276` 红版 MAP 为85B ROM0 旧证据；`.280` 仅替换**相同长度的显示版本字符串**，不据此证明新版本四目标可链接。严格新 MAP 与 Red/Blue/TEST 构建、夜间调色动画、Cut前后/Surf上岸、连续跳崖后第三格阻挡、骑车过门房及Fly/Continue仍需用户手机实测。未开放城镇/房屋与35号路不计入可玩范围。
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

## TOOL-5.62.277｜静态测试清理及最新 MAP 验收

- [x] 修正 map-sign 条件跳转 jp/jr 兼容与错误注入。
- [x] 修正银行化门房入口审计与 X25 精确坐标负向测试。
- [x] 将随包旧 MAP 26B 余量显式报告为警告，严格 --require-fresh-map 仍拒绝不足64B。
- [ ] 用户本机构建 Red/Blue 并上传匹配当前 `.276` 源码的最新 MAP；如低于64B，继续处理真实 ROM0 容量，而不是修改门槛。

## FIX-5.62.276｜修复成熟森林运行脚本的链接符号（开发候选）

- 用户本机 Red 构建在 `rgblink` 阶段出现3处 `Unknown symbol`，都来自 `engine/johto_ilex_mature_runtime_275.asm`：`JOHTO_ILEX_FOREST_WIDTH` 一处、`JOHTO_AZALEA_TOWN_WIDTH` 两处；不是 ROM0 / JR 错误。
- 以项目实际定义的 `JOHTO_SOUTH_ILEXFOREST_WIDTH=15` 和 `JOHTO_SOUTH_AZALEATOWN_WIDTH=20` 替换引用，计算方式与运行地图大小不变；不新增 ROM0 逻辑、PNG、2bpp、Bank 或存档字段，不修改用户已验收的 `jp`。
- 扩展成熟复用审计：解析真正 `DEF/EQU` 宽度定义，拒绝缺失的全局常量；增加两种错误名故障注入测试。原有本地标签预检不检查这类全局符号，之前的“静态通过”不能替代链接。 同时把南线几何检查器的游戏版本硬编码白名单调整为按21张活动地图及ROMX屋顶阶段校验，避免每次升版本后误报。
- 本机须重新 `make red`，再跑蓝版及最新 MAP（ROM0 安全余量至少64B），同时复测森林 Cut/Surf 和桧皮镇左侧补图。按项目要求未由 AI 自行链接 ROM／提交 Git；`.275→.276` 增量和确认 HEAD→`.276` 累计全量互斥，二选一。

## FIX-5.62.275｜森林成熟复用与西门房室外边框

- [x] 基于 NPC-243 ILEX-217 原样复用森林96项调色、216字节阻挡掩码及森林独立 Cut 状态语义。
- [x] 修复未砍 `$0f` Carry 泄漏；安全冲浪登岸复用森林实际可走陆地判定。
- [x] 复用 GATE-202 桧皮镇西门房外侧双块显示补丁，作用于完整载图和邻图连接之后。
- [x] Gold转换脚本源审计、新旧 ASM 预检、故障注入和补丁校验。
- [ ] 用户本机重新链接、用最新 MAP 确认 ROM0≥64B；实测未砍/砍后Cut树、昼夜指示牌色、Surf上岸及西门房补图。
- [ ] 用户确认功能完成后再进入清理三件套流程。

## FIX-274｜跳崖结束状态复位

- [x] `_HandleMidJump` 收尾时完整清空两步模拟方向队列与输入索引。
- [x] ROM0 陆地碰撞仅允许 `wd730.7` 活动模拟输入绕过，不再根据旧索引绕过（7字节不增）。
- [x] 新增故障注入与中央迁移审计，保留所有 Gold 跳崖坐标、`jp`、PNG 源文件。
- [ ] 本机编译并查 ROM0 ≥64B，新 ROM 上测 Route33／桧皮镇／桐树林全部跳崖与第三格树木；对照室外门房左边具体缺图位置，当前未修正其显示。

## FIX-5.62.273｜南线跳崖落点与桐树林门房成熟资源修复（开发候选）

- 参考 NPC-5.62.243 的 `ILEX-5.62.217`：保留共用 `HandleLedges`、两次模拟输入和 B 键跳跃保护，Route33／桧皮镇使用原有合法方向列表，桐树林使用已验收的图块对。
- 当前主线在 `CollisionCheckOnLand` 的 `wd736.6` 跳跃路径跳过通常碰撞；专门增加精确 Gold **第二格落点**保护，阻止跳跃状态尚未释放时再次启动第三格移动。三处地图的27个有向跳点纳入专项来源核对，不放宽正常走墙，也不改关都／旧路线的移动队列。
- 两座桐树林门房回用成熟的 `JOHTO_GATE` 图块集、压缩 5x4 地图区块和 `$0d` 黑色边框。原 Gold `.runtime.blk` 保留作审计源，新增 `.mature.blk` 仅供实际门房运行；不覆盖 Gold 原始地图，也不添加构建产物 `.2bpp`。
- 本轮只作静态源码修复和候选交付，不自行编译 ROM，不声称手机已解决多走一格／穿树冻结；必须验证持方向键、B、自行车及跳崖后立即转向，且查新 MAP ROM0 余量≥64B。
- 补丁以用户之前的 `.272` 候选为增量、确认的干净 Git `b4148ccb` 为累计全量，二者互斥；保留用户已修正的 `jp`，`TEST-231` 不变。

## FIX-272｜ROM0 陆地碰撞网关治理

- [x] 将南线陆地碰撞专用分派从 ROM0 移至 Bank `$4F`，不碰 CopyData 和通用关都逻辑。
- [x] ROM0网关124B→25B（静态节省99B），加入预算、三态返回与回归测试。
- [ ] 用户在本机成功生成正式红／蓝最新 MAP，验证 `Home Copy Data` 安置成功且 ROM0≥64B；若未达标，继续结构性外迁。
- [ ] 手机检查33号路／桧皮镇／桐树林跳崖（B键）／34号路／满金市、骑车、门房、原有冲浪、关都回退及Continue。

## FIX-271｜南线成熟分支回归

- [x] 从 NPC-243 对照 Gold 边框 `$05/$35`、森林 ILEX-217 跳跃 B 加速保护及已登记门毯。
- [x] 保留 Gold 角色源文件，在 ROMX 精确封闭26个未开放门槛和森林专属方向；添加失败注入审计。
- [ ] 用户本机链接 ROM，必须提交**新** MAP 核对 ROM0 大于等于64字节安全余量；旧 `.270` MAP 只有26字节，不得据此声称链接通过。
- [ ] 手机实测桐树林跳崖（含按B）、桧皮镇/满金市地图边缘和滚动、往返门房与未开放房门。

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

## CLEAN-267｜用户反馈收口与剩余风险

- [x] 收到用户 `FIX-5.62.267.patch` 并确认分支、HEAD 和工作区来源，保留 `home/overworld.asm` 的 `jp nz,.noCollision`。
- [x] 核实 `johto_modern.png` 为项目源资源；`.2bpp` 为 Makefile 自动转换且受 `.gitignore` 忽略，不纳入正式补丁。
- 已修正 Route33 离线审计及负向测试的 PNG 源文件核对，不再要求 Git 包含被忽略的 `.2bpp`，ROM 游戏代码保持原状。
- [x] 用户报告：联合洞窟进出及朝向正常、33号路不花屏、骑车及 Fly 正常。
- [ ] 用户另有“出去的时候……”未完整说明的问题；获取具体症状后另行处理，不在清理中猜测修复。
- [ ] 用户自行核对新 MAP、正式/TEST 红蓝 ROM 链接及存读档等未逐项反馈场景；不由助手代编译／提交。

## FIX-264｜联合洞穴北口前置 Warp 修复（开发候选）

- [x] 复查用户视频与旧 NPC 分支；发现 `ExtraWarpCheck → JohtoPilotGateExteriorCollisionAllowed` 没有 Union Cave 分支，上一版的最终 guard 虽正确却不会执行。
- [x] 共享最终的 `JohtoPilotGateCollisionExitAllowed` (17,3/DOWN) 检查；防止独立条件日后分叉。
- [x] 加全链路、方向/坐标负向轨迹和删除前置入口/Carry 传递的故障注入；总迁移审计覆盖。
- [ ] 用户手机重新测试从32号路进洞、在(17,3)朝下返回、骑车和 Surf；检查关都及三座门房回归；未验收前不得清理提交。

## FIX-263 联合洞穴北洞口与骑行修复：待本机验收

- [x] 对照 Gold 源码和 NPC-5.62.243 的洞内 WARP_CARPET_DOWN 与 WALL：1F (17,3) 朝下碰撞出口；不做洞内自动步。
- [x] 保留 Route32 (6,79) 到达后南移安全一步；仅保留1F北口，未开放南口/地下层。
- [x] 把 `JOHTO_UNION_CAVE` 加入原有可骑车 Tileset 白名单（不开放 Gold INDOOR 门房）。
- [x] 新增 cave 方向/自动步/骑行/双向 Warp 审计及负向故障注入，纳入总迁移审计。
- [ ] 本机编译链接 Red／Blue／TEST，查看新 MAP 的 ROM0/Bank 余量。
- [ ] 实机检查：进洞站位、(17,3) DOWN 返回、朝上/左右不误传送、(6,80) 安全步、自行车、Surf、Save/Continue。
- [ ] 实机验收后再按真实 Git 基线整理清理三件套；本轮不 Commit/Push。

## FIX-262 ROM0 空间修复候选：待设备验收

- [x] 对照旧 NPC-5.62.243 ROM0 MAP/碰撞表/银行式 Gold Surf 实现；不照搬其 Bank `$01` 菜单主体。
- [x] 只迁出 ROM0 的逐图 Surf 判定到现有 Bank `$48`，保留关都分支、洞穴13字节 unbanked 碰撞、吉花市岸线语义。
- [x] ROM0 源码审计与过时 MAP 检测，加入故障注入；日常迁移审计入口同步。
- [ ] 用户 `make red` 重新连接成功后，以全新 MAP 检查 `--require-fresh-map` 与 ROM0 至少64字节余量。
- [ ] 用户实测联合洞穴进出/冲浪/上岸、Route32/吉花市 Gold FLOOR、关都冲浪；验收前不做清理三件套。

## FIX-261｜联合洞穴GSC音乐表 ASSERT 热修复（待本机编译）

- [x] `JohtoActiveGSCMusic` 从13行补齐到14行，对齐联合洞穴1F新活动槽位13与 Gold `MUSIC_UNION_CAVE`。
- [x] 合并上次单独交付的 `johto_table_assert_preflight.py` 与使用说明，工具加入总迁移审计，并加入缺/多音乐项、删除 ASSERT、删 Town Map 索引的故障注入。
- [ ] 用户本机重新执行正式红蓝／TEST 的 RGBDS 构建并核对最新 MAP；只有构建结果确认后才能视为消除了编译阻塞。
- [ ] 用户手机复测 Route32 ⇄ Union Cave 1F、进出后的实际音乐及原有门房／Surf；本批不提前正式提交。

## UNION-260｜联合洞穴1F双向通路（开发候选）

- [x] 对照 Gold 和旧 NPC 源，登记稳定 ID8／slot13、专属 Cave Tileset/ROM0碰撞及64格 WATER。
- [x] 32号道路 `(6,79)` ⇄ 1F `(17,3)` 双向 Warp，与正确方向／到达自动一步联动。
- [x] 限制 B1F/B2F、Route33、训练师及野怪仍不开放；补全地点栏/Town Map、审计和负向测试。
- [ ] 用户本地构建正式红蓝和 TEST、检查新 MAP 空间；实测门口进出、墙体碰撞、冲浪上下岸、已完成遗迹门房与 Continue。
- [ ] 通过实机验收后才生成 Git 清理三件套；AI 不自行 Commit／Push。

## MUS-259｜用户验收后正式清理（本轮）

- [x] 核对用户提供的干净 `FIX-5.62.256.zip`：分支 `常规功能备份`，实际 HEAD `403e41e5ba763b4d747a7bbc6a03d6da161ab1be`，无未提交 Worktree Patch。
- [x] 用户反馈本轮门房音乐继承、进出及骑车修改“没问题”，据此收口 `.257`～`.259` 最终净变更，不把中间试修按正式历史写入 Git 提交日志。
- [x] 三座活动 GATE 音乐来源、骑车、neutral 地名牌审计已接入迁移总工具；遗迹北门房和36号路已在本轮定稿中启用。
- [x] 下一阶段 Union Cave 资源与底座缺口盘点；洞穴地图本轮不激活。
- [ ] 用户按清理包两笔日志核对实际本地 Git HEAD/index，再自行 Commit；本环境不 Commit/Push，不构建 ROM。

## UNION-CAVE-260｜下一批：首次洞穴地图接入（尚未开发）

- [ ] 以用户下次上传的最新正式 ZIP 为新基线，核对 Gold `UnionCave1F` 原版 180B block、Warp #3/#4 到 Route32、1F→B1F 两条楼梯及 B1F/B2F、Route33出口；先只开放 Route32 ↔ 1F 可往返闭环。
- [ ] 建立洞穴专属 Tileset／blockset／碰撞、ROM Bank 与地图 Header 契约；逐格核对 Gold WALL/FLOOR/WATER，不能复用户外 JOHTO_PILOT 的碰撞表来硬放行。
- [ ] 检查洞穴内是否允许骑车（Gold CAVE 环境＋脚下 FLOOR，不能按名称判定）、地名/Save/Continue、原曲／场景缓存、视野与调色。
- [ ] 为洞穴内 Surf（如有水域）、楼梯方向／自动步进、存档、未完成出口 fail-closed 建立专项正向和负向测试；B1F/B2F、遭遇和剧情暂不激活。
- [ ] 在本机正式/测试红蓝及 MAP 编译通过后逐入口、楼梯边界、撞墙、冲浪岸线、继续游戏实测；AI 不自行编译。

## MUS-259｜城都门房继承音乐、骑车与统一审计（开发待验）

- [x] 三座已激活 Gold GATE 按 Warp 实际来源继承 RBY/GSC 曲目，不在同场景主动重启；不可信门房 Continue 来源回退 Gold 原版门房默认曲。
- [x] 北门房稳定 ID19 加入自行车许可；不放行 Gold INDOOR 自然公园门房或关都建筑。
- [x] 全量活动门房音乐／骑车审计及负向故障注入，纳入迁移总审计。
- [ ] 本机编译正式／TEST 红蓝、检查 MAP、从遗迹／36号路双向测试北门房音乐延续与骑车，并回归南门房、31号门房、存档及自动步进。
- [ ] 用户验收后按 Git 基线净差异生成清理三件套。

## FIX-258｜北门房地点栏与可扩展名称审计（开发待验收）

- [x] `Route36RuinsOfAlphGate` 加入中立门房判断，避免显示 `Johto` 兜底名称。
- [x] 新增动态按当前活动地图登记的地名合同，核对稳定 ID、所有门房中立权限、活动道路的地点弹窗、Town Map／Save/Continue 名称及地区／运行句柄守卫。
- [x] 故障注入：删除北／南门房、删 Route36 跳转、错误 `Johto` 文本、旧合同缺项及 Town Map 名称错配均必须被审计发现。
- [ ] 用户本机编译正式红蓝／TEST，并检查新 MAP；实测遗迹北门房两向进出不出现 `Johto`，出门分别显示 `Route 36` 和 `Ruins Of Alph`，继续确认自动行走、南门房与 Continue 正常。
- [ ] 本机通过后再根据实际 Git HEAD 收口提交；本阶段不 Commit/Push、不附提交日志。

## ALPH-NORTH-001｜遗迹北门房与36号路（开发待验收）

- [x] Gold NorthSouthGate/Route36 原始地图块与紧凑图块逐像素匹配，接入活动 slot11/12。
- [x] 登记 Gold 7条单向北侧 Warp 记录；仅顶端／遗迹 DOOR 落点向下自动走一步，地毯落点不自动行走；南侧双车道回归。
- [x] 封闭36号路未完成的自然公园／35号路／37号路／桔梗市连接，不造假的胡说树 NPC。
- [x] 13张地图的静态表、音乐、Town Map 地标（Route36 原版索引19、Y76/X72）、门房与 Gold 审计更新。
- [ ] 用户本地正式红蓝／TEST ROM 编译并检查 MAP，重点测北门房上下、两车道、DOOR 自动走一步、南门房和旧存档回归。
- [ ] 实机验收通过后再做清理三件套及按真实 Git HEAD 的两笔提交日志；AI 不 Commit/Push。

## FIX-256｜遗迹 Gold 方向跳崖与 Select 修复（用户实机验收通过）

- [x] 遗迹改用 Gold 坐标＋面向方向白名单，登记16条安全有向跳崖；复合转角按 DOWN/LEFT、DOWN/RIGHT 分别处理。
- [x] 排除 `(9,30,DOWN)`：Gold 落点 `(9,32)` 是 WALL，不允许向下跳。
- [x] Select 快捷功能后保留原始按键掩码与 carry，单按 Select 不再误开 Start。
- [x] 用户反馈 FIX-256 实机测试通过；遗迹南侧通路与横向门房也已测试，没有发现问题。
- [x] 完成验收清理：从已提交 `MAP-5.62.253` HEAD `3b163292e7fcedef584c469af3dd744add3f573e` 起整理功能与工具两笔提交。

## ALPH-NORTH-001｜下一阶段：遗迹北门房与 Route36（计划，尚未开发）

- [ ] 接入 Route36（稳定 ID16）与 Route36RuinsOfAlphGate（稳定 ID19），连接当前遗迹外围北门；预计活动地图11→13。
- [ ] 按 Gold 核对上门 `DOOR` 的 STEP_ON/UP、落到 DOOR 后自动 D_DOWN 一步；下门 `WARP_CARPET_DOWN` 仅 DOWN 碰撞触发。
- [ ] 单独实现“依据目标落点碰撞角色”的自动步进合同；验证只走一步、不二次触发 Warp、落点可通行、Continue 不误走。
- [ ] Route36 的 National Park Gate 两个 Warp 与 Route35/37 等未完成出口继续关闭。
- [ ] 完成逐 Warp Gold 合同、负向测试、完整静态审计和补丁正反向验证后，再交给用户本机编译及实机验收。

## FIX-255｜Select 按键修复（跳崖部分已由 FIX-256 替代）

- [x] Select 快捷功能后恢复原始按键掩码，保留返回 carry；阻断 Select 被误判成 Start。
- [x] 原始左端跳崖图块配对试修；此实现已被 FIX-256 的 Gold 坐标／方向白名单替代。

## ALPH-SOUTH-002｜遗迹南侧通路运行时接入（用户已验收）

- 从 ALPH-SOUTH-001 离线候选接入两张新图：Route32RuinsOfAlphGate 稳定 ID102→slot9、RuinsOfAlphOutside ID20→slot10；活动地图9→11，正式版改为 `MAP-5.62.254`，测试版仍 `TEST-231`。
- Gold 原版南侧四对入口按两车道双向登记：32号路 x4,y2/3 ↔ 南门房东侧 x9,y4/5 ↔ 南门房西侧 x0,y4/5 ↔ 遗迹外围 x13,y20/21；保留既有 Route31/Violet 门房与 Route32 冲浪。
- 遗迹外围 Gold 48 格 WATER 接入原有 Surf 三入口及上岸；14格 Gold HOP 在 254 初版曾复用 Route31 图块配对；该触发方式已由 FIX-256 的 Gold 坐标／方向白名单替代；无 Cut 树。门房允许骑车、地点栏/存档名与音乐表同步。
- **关闭范围：** 遗迹内拼图、研究中心、联合洞穴、北门房、Route36、36号路后续出口均未开放；不新增 SAV 字段、不修改关都逻辑。
- 用户已报告南侧门房与遗迹通路测试正常。静态工具也已更新为11张活动地图、19条登记 Warp 的当前合同；用户设备验收与静态报告分开记录。详见 `docs/JOHTO_RUINS_SOUTH_RUNTIME_254.md`。

## ALPH-SOUTH-001 — 阿露福遗迹南侧入口离线准备（历史阶段，已由 ALPH-SOUTH-002 完成激活）

- [x] 对照 Gold 和旧 NPC 工程，冻结遗迹外围、32号路遗迹门房、36号路门房及36号路的原版块数据。
- [x] 保存32号路门房与遗迹外围的 compact 候选布局；登记两端入口和所有待关闭的其他 Warp，新增 Gold 审计和反向测试。
- [x] 本阶段只负责资源准备；运行时激活随后由 ALPH-SOUTH-002 完成。
- [x] Gold 原版资源与后续南侧闭环已按 `docs/JOHTO_RUINS_SOUTH_STAGE_254.md`、`docs/JOHTO_RUINS_SOUTH_RUNTIME_254.md` 接续。

---

## ROUTES-253 / MAP-5.62.253 — 当前活动地图 Field Moves 全覆盖（正式清理，用户已验收）

- [x] **版本前缀校正**：地图及野外地形功能使用 `MAP-5.62.253`，不是误沿用的 `PAL`；旧 `.250` 等历史版本记录不回写，`TEST-231` 不改。仅改版本显示与现行交付文档，不修改已验收功能指令。
- [x] Gold 原版与活动地图清单逐格核对：9 张活动地图、644 个 WATER、7 棵 CUT_TREE、78 个 HOP 碰撞格；未启用的联合洞穴、33号道路、桧皮镇继续保持 staged。
- [x] Surf：NewBarkTown 8、CherrygroveCity 142、Route30 32、Route31 44、VioletCity 140、Route32 278；全部复用既有 Surf 招式／Surfboard／水中移动与上岸入口，未扩大共享图块白名单。
- [x] Cut：Route29 两棵、Route30 一棵、Route31 两棵、VioletCity 一棵、Route32 一棵；按 Gold 地图、坐标、原始块精确处理，只替换目标象限并保留邻接 Headbutt 树。
- [x] 跳崖：Route29 35、Route30 21、Route31 13、VioletCity 3、Route32 6 个 HOP 碰撞格；Route32 按稳定 ID 7 单独派发，不全局放开。
- [x] Route31VioletGate 仅按地区、运行句柄与稳定 ID 6 单点允许骑车；普通室内与关都旧规则不变。Route32 地点栏显示 `Route 32`。
- [x] 用户于 2026-10-29 确认本轮所有本机测试通过：正式／测试红蓝构建、新 MAP、Field Moves、门房、Continue 与关都回归。此为用户反馈；助手没有自行编译／链接 ROM 或运行设备。
- [x] 静态回归：Python 测试 175 项全部通过，无跳过；Surf preflight／Gold WATER 逐格对照 PASS；活动地图覆盖 9/9 PASS；ASM 2,067 文件 PASS；迁移 69/69、门房 12/12、Warp 17/17 PASS。
- [x] 正式清理按模式 A 拆为 `feat(johto)` 与 `test(tool)` 两笔；本轮游戏版本 `PAL-5.62.250 -> MAP-5.62.253`，不改 `TEST-231`。交付 ZIP 含 3 份补丁与 2 份中文日志。
- [ ] 用户核对本地真实 HEAD、工作区及暂存区后自行 Git Commit；AI 不代 Commit／Push。

---

## GATE-ROUTES-252 / PAL-5.62.252 — Gold 门房骑车、29号道路砍树和32号道路冲浪（历史阶段，已由 .253 接替）

- [x] Gold `GATE` 环境允许骑车，但自然公园35／36门房实际为 `INDOOR`；只对当前活动 Route31VioletGate 稳定 ID6 单点放行，不按名称或图块集全局开放。
- [x] Route29 两棵 Cut 与 Route32 278 WATER／1 棵 Cut 按 Gold 坐标登记；Route32 复用原有 Surf 入口及限定岸线检查；Field Skills 代码移入 Bank `$48`，不增加 Bank `$03` 远调用。
- [x] `.252` 阶段静态测试为 153 项运行、151 通过、2 项条件跳过；该数字仅是 `.252` 历史阶段记录，当前完整静态回归见上方 `.253`。
- [x] 本阶段的未验收状态已由用户对 `.253` 的“都测通过了”反馈取代；当前最终功能清单见 `docs/JOHTO_FIELD_MOVES_253.md`。

## ROUTES-251 / PAL-5.62.251 — 30、31号道路 Surf/Cut（历史阶段，已由 .253 接替）

- [x] Route30 32 格水域＋1 棵 Cut、Route31 44 格水域＋2 棵 Cut 接入；使用地图专属水域合同和单象限树木替换，邻接 Headbutt 树保留。
- [x] `.251` 阶段静态测试为 145 项运行、143 通过、2 项条件跳过；其待验状态已由用户对 `.253` 的最终验收反馈取代。
- [x] Route29 Cut、Route32 Surf/Cut/跳崖及 NewBarkTown Surf 已在后续 `.252/.253` 累计候选接入；当前不再按 `.251` TODO 另行推进。

---

## CHERRY-250-ACC-001 / PAL-5.62.250 — 吉花市 Surf 阶段记录（历史，已由 ROUTES-253 累计收口）

- [x] 核对 `.248` 用户上传的干净基线 HEAD `d1d833b6`，恢复 CHERRY-249 + CHERRY-250 的累计差异，复用 Gold 与旧 NPC 金银分支资料。
- [x] 吉花市原版 142 WATER 接入现有 Surf 三路径；西南平台8格 FLOOR 增加限定为吉花市稳定 ID2 的水上登岸／陆上行走判定；保留 `$3C` 墙壁碰撞。
- [x] 将用户反馈的先前登陆失败与修复后要求提交清理记录为本阶段验收反馈；将补丁、反例审计及操作说明整理为功能提交与工具文档提交两笔，不夸大为逐格全地图用户复测。
- [x] 新增的 Surf 合同及 Git 源 JSON 跟踪规则保留；`MISSING_SHORE_PASSABILITY` 需要同时检查水上、陆上执行路径。
- [x] 原 `.250` 两笔提交计划已由顶部 ROUTES-253 的累计双提交清理替代；当前仍由用户自行执行 Git Commit/Push，不再单独提交旧 `.248` 工作区。
- [x] 原 `.250` 两色构建、MAP、岸线与 Continue 验收要求已由用户对 `.253` 的完整测试通过反馈覆盖；这是用户反馈，不代表 AI 独立构建。
- [x] 原计划中的 Route30、Route31、Route32 和 NewBark 水域已在后续 `.251/.252/.253` 接入；未启用联合洞穴、Route33、桧皮镇继续保持 staged。

## CHERRY-250 / PAL-5.62.250 — 吉花市西南岩石平台登陆及 Gold FLOOR 审计（历史故障记录，已由 .253 验收覆盖）

- **故障证据**：用户截图显示在吉花市西南岩石平台南边水域无法登岸。Gold `CherrygroveCity` 地图碰撞定义平台 `(x4..7,y12..13)` 共 8 个格为 `FLOOR`；紧凑运行 Block `$71` 绘制的是 8×8 图块 `$3C`，但 `johto.tilecoll` 不允许 `$3C`。同一图块 `$3C` 在本图还用于 `WALL`，绝不能全局放行，否则穿墙。
- **最小修复**：不改 Gold 水格 142 条、不改 Blockset／碰撞白名单、不改存档、门房和其他地图。新增 `JohtoCherrygroveShoreFloorAhead`，仅允许吉花市稳定 ID2 的这 8 个 Gold `FLOOR` 坐标，水上经 `CollisionCheckOnWater` 停止 Surf 上岸、陆地经 `CheckTilePassable` 放行平台内部的连续走动。其余 `$3C` 仍碰撞。复用原版已有 Surf 状态恢复函数，不另造状态机。
- **工具改进**：`tools/johto_surf_preflight.py --gold` 现在除对照 Gold WATER，还会从 Gold FLOOR／当前 compact `.blk`／Blockset／tilecoll 动态检测“海岸边属于可走 FLOOR，但运行白名单不放行”的连通区域。CHERRY-249 原代码会报 `MISSING_SHORE_PASSABILITY`；只有水陆两条执行路径都正确接入有范围限定的例外，且坐标与 Gold 完全一致，才通过。`tools/tests/test_cherrygrove_shore_250.py` 包含故障反例。
- **当时验收边界（历史记录）**：在 `.250` 阶段，正式 Red/Blue 与 TEST 编译、最新 MAP 空间及平台四周上下岸、步行、回水、存读档仍待用户本机确认；后续用户已反馈 `.253` 的完整构建／MAP／手机回归通过。

## CHERRY-249 / PAL-5.62.249 — 吉花市冲浪接入（历史阶段，已由 .253 验收覆盖）

- [x] 以最新用户上传的 `PAL-5.62.248.zip` 为基线；保留既有未提交累计改动，正式标签更新至 `.249`，`TEST-231` 不变。
- [x] 从 Gold 原版 `CherrygroveCity.blk` 与 Johto collision 表逐格生成 142 个 WATER 坐标（40×18 collision cells）；不使用共享美术 ID 作为全局冲浪白名单。
- [x] 将吉花市专用判断接入 A 键 Surf、Surfboard 和水中移动/上岸三个现有入口；非水分支恢复 `wTileInFrontOfPlayer` 到 `C` 后复用现有陆地通行扫描。
- [x] 更新 Surf 合同、覆盖盘点与故障注入测试；若叶镇东侧水域继续按用户要求跳过。
- [x] 静态检查：122 项测试运行，120 通过、2 跳过；Gold 水格逐格比对通过；ASM 标签 2,067 文件通过；地图迁移 69/69、门房 12/12、Warp 17/17。
- [x] 本阶段的待验要求已由用户对 `.253` 的完整本机测试通过反馈覆盖，包含吉花市岸线、桔梗市与关都回归。
- [x] Route30、Route31、Route32 与 NewBarkTown 水域已在后续候选接入；联合洞穴仍未激活，不计入当前活动地图。

## VIOLET-248-ACC-001｜用户验收及分三笔提交收口（历史计划，已由 ROUTES-253 两笔累计清理替代，2026-10-29）

- [x] 用户提供最新 `.248` 工作区 Patch，基线为已提交的 `.243 / b6102175`；补丁累计包含 SAV-244、Route32-245/246、VIOLET-247/248 和 Surf 审计。
- [x] 用户反馈“测过了，没问题”；此前分别确认 Route32 进出、Cut、跳崖及 Surf 能上岸。按**用户反馈**收录，不称助手已执行模拟器或真实编译。
- [x] 交付三笔独立提交的精确暂存补丁：先 SAV 指针恢复，再地图／地形运行代码，最后测试脚本和文档。功能版本保持 `PAL-5.62.248`、`TEST-231` 不变。
- [x] 原三笔提交计划已由顶部 ROUTES-253 的两笔累计清理替代；用户仍需执行当前两笔 Git Commit，勿重复提交旧 `.248` 补丁。
- [ ] SAV-244 最初故障的具体旧 `.sav` 样本尚无单独的修复前后复测证据；今后遇到历史存档再单独验证，不能无限扩大兼容承诺。
- [ ] 后续开放联合洞穴、Route33、桧皮镇前，先依最新地图和 Surf 合同审计登记新场景，禁止直接打开未验证 Warp。

## VIOLET-248 / PAL-5.62.248 — 修复桔梗市冲浪无法上岸（待本机编译与实测）

- **故障原因**：`home/overworld.asm::CollisionCheckOnWater` 对桔梗市先调用 `JohtoVioletWaterAhead`。当目标不是 Gold WATER 时，旧分支直接进入 `.checkIfNextTileIsPassable`，没有把 `wTileInFrontOfPlayer` 重新装入 `C`；该扫描因此可能使用旧的/无效的 C 值，将岸上可走图块判成碰撞。用户实测确认可以下水但无法上岸。
- **参考逻辑**：旧 NPC 金银分支在 `CollisionCheckOnWater` 的城都水面查询返回非水后，明确执行 `ld a, [wTileInFrontOfPlayer]` / `ld c, a`，再进入原通行表扫描。本修复补回这一步；继续复用现有通用上岸/恢复步行状态代码，不另造 Surf 状态机。
- **范围**：只改桔梗市地图专用非水分支，保留 140 格 Gold 水面表、入水检查、砍树和跳崖、关都 Surf 与徽章逻辑不变。新增 `tools/tests/test_violet_surf_shore_248.py`，包含正向检查与移除两条指令的故障注入反例。
- **状态**：静态回归及补丁回放可通过不代表 RGBDS 已链接；项目规则禁止助手自行编译 ROM。用户需重新编译红蓝／测试版本并在桔梗市实际测试：从不同岸边上岸、继续走动、重新入水；同时复测关都与 Route32 Surf。未获用户实测前保持开发候选，不生成提交日志、不 Commit/Push。


## VIOLET-247 / PAL-5.62.247 — 桔梗市原版地形能力（开发候选）

- 仅限**桔梗市稳定 ID5**。以提供的 MUS Gold `VioletCity.blk`（20×18 Blocks）和 `johto_collision.asm` 全量解码为依据：3 个 `HOP_DOWN`（X26、28、29，Y22），140 个 `WATER` 象限，1 个 `CUT_TREE`（X36,Y19）；另有 68 个 `HEADBUTT_TREE` 象限。摇树、门房、普通障碍等不在本轮解锁范围。
- 跳崖使用既有 `JohtoPilotRoute29LedgeTiles` + 原共享动画，不改跳跃步数；Surf 采用按 Gold 16×16 坐标登记的地图专用查询，覆盖 A 键、Surfboard/道具与游泳中继续移动/上岸，其他地图默认不开放；Cut 只对桔梗市 Gold 原始唯一格启用，$63→$8D 克隆块只替换可砍格，隔壁 Headbutt 树保持。`johto.bst` 原始 141 块逐字节保留，运行时只追加第 142 块。
- 当前阶段**不改徽章系统**：Cut 仍遵从既有 Cascade Badge、Surf 仍遵从 Soul Badge 的入口门禁（原版 Gold 的 Hive/Fog Badge 剧情尚未建立）；验收时应使用符合现有条件的存档和会相应招式的宝可梦。不把受徽章门禁拒绝误判为地图不支持。
- 保留 SAV-244、Route32-245/246 的未提交累计修改、现有 ID、连接、存档格式和关都 Field Move 行为。新增 `tools/tests/test_violet_field_247.py`；严禁跳过源资产严格对照和 ASM 预检。
- 交付仍为**互斥增量/全量开发补丁**，不附提前拟提交日志，AI 不自行编译 ROM、不提交 Git。新版本的 ROM0、Bank $03、联接与红蓝 MAP、手机游泳/下水/上岸/砍树后通行/跳崖/Continue 仍须用户本机验收，静态测试不能替代。

## ROUTE32-246 / PAL-5.62.246 — 修正城都活动地图 Town Map 表并加入交付前强制核验（待用户构建）

- **真实故障证据**：用户 2026-10-29 的 `make test-red` 日志在 `engine/fly_town_map_helpers.asm:844/851` 报两次 `Assertion failed`。ROUTE32-245 将 `NUM_JOHTO_ACTIVE_MAPS` 增至9，但旧 Fly/Town Map 条目与槽位→地标索引表各停留在8；这是上一轮开发遗漏，不是 RGBDS／设备问题。
- **最小修复**：补入槽位8（Route32，稳定ID7）Town Map 条目 `(Y108,X92)`、`Route 32` 名字及 Gold 地标索引7；名称实体与 Fly Helper 放在同 Bank `$35`，不从不可直接读取的浮动 Bank 返回名字指针。保持现有 8 张槽位顺序和 Route32 地图/碰撞/Warp/音乐逻辑不变。
- **防止复发**：`tools/johto_pilot_migration_audit.py` 新增 `active_slot_town_map_tables`，随 `NUM_JOHTO_ACTIVE_MAPS` 动态对照 Fly/Town Map 记录、浏览索引、地图 profile 的地标编号与真实地标坐标／名称；对缺表、错索引、错坐标、错名称均 FAIL。新增5项反例测试，**地图增减时必须执行这项审计和 ASM 预检**。只过 ASM 符号预检、碰撞测试或补丁回放不足以宣称可构建。
- **交付/限制**：仅两份互斥开发补丁 ZIP（已打245的增量、干净 `.243` HEAD `b6102175` 的累计全量，后者含 SAV-244、245、246），不含 Git 提交日志；AI 不编译/链接 ROM、不 Commit/Push。新版红蓝、测试两色、MAP 与实机走动仍由用户本机构建／验收；没有编译证据不称已编译成功。

## ROUTE32-245 / PAL-5.62.245 — 城都南下批量资源准备与首张道路开放（开发待验）

- **准确工作区前提**：本批以新上传的 `.243` / `b610217566cedf3ed8f9138d126ab40d56ed41a6` 干净 HEAD 以及 SAV-244 开发补丁已应用状态为增量起点；`.243` 原项目全量包含 SAV-244 + 本批。用户未明确确认 SAV-244 手机实测或 Git Commit，不把它写成已验收/已提交。
- **实际开放仅 Route32**：稳定 ID `7` 新增活动槽位 `8`（9 张活动地图）。原 Gold `.blk` 与已实现的旧 NPC 金银分支 compact `.blk` 分开保存；复用经逐字节核对的 Johto blockset 与图形，不移植旧的物理地图句柄。
- **双向连接与防卡控制**：桔梗市南 ↔ Route32 北，Gold offset=0，严格只开放人物 tile `x=14/15`。Violet 原 EAST 门房屏幕预览及 Warp 不改。Route32 北边预览保留参考项目多三列可视缓冲；Route32 南、西、东边界保持关闭。两端 Header、资源和预览 Block 都在 `$43` 同一 ROM Bank，防止跨 Bank 直接复制错误。
- **音乐与地点**：Route32 使用原版 Gold `MUSIC_ROUTE_30`（GSC 模式）和项目现有 RBY 道路曲族；Gold 地标索引 7 与 Save/Continue、Town Map 复用，不额外增加游戏存档字段。新地图保持已验收的 30↔31 同曲续播规则，不改关都音乐与门房。
- **只暂存不开放**：联合洞穴 1F（ID8）、33号道路（ID9）、桧皮镇（ID10）的旧 Compact `.blk` 已作为 `maps/johto_staged/` 离线来源归档并固化 SHA-256；**没有**登记到活动槽位、Header、Warp 或地图连接。洞穴另需独立 Tileset、ROM0 可读碰撞、洞口正确落点/出口方向与返回路径；33号路后续还需 modern Tileset。绝不把资源文件存在当作可玩开放。
- **验收重点**：用户本机正式红/蓝编译和 MAP 空间检查；从桔梗市 `(Y35,X14/15)` 向南一步进入 Route32、双向正常走动；返回桔梗市后继续能动，步行和骑行方向完整；在 Route32 保存／Continue 仍能动，边界未开放区域不应误传送、残影或卡死；关都和既有门房/音乐不回归。本轮静态审计与未编译源码不能冒充 ROM/手机实测。
- **交付规则**：只交两份互斥补丁的开发合集 ZIP，不含 Git 提交日志，AI 不自行编译 ROM、Commit/Push。增量仅适用于 SAV-244 已打而未提交；全量仅适用于 `.243` HEAD `b6102175` 干净工程，两份严禁叠加。下一批先收用户运行反馈，再开放洞穴，不因为用户想加快进度而打开未核实 Warp。

## SAV-244 / PAL-5.62.244 — 旧存档读档后卡住的图块指针修复（开发待验）

- [x] 核对用户提供的第三包历史提交 `1d7c62e5`（SAV-1.2）：旧存档加载后刷新 Tileset 指针、临时使用 `$FF` 阻止 Warp 改坐标；历史记录是用户曾对一个故障旧档验收通过，并非所有地图/版本。
- [x] `LoadSAV0` 对存档 Continue 设置 `wCurMapTileset` bit7（包括新版存档），旧 `LoadMapHeader` 在此标志下直接返回，未刷新 `wTilesetBank`/图块/碰撞等指针。恢复图块集 Header 的 11 字节数据，保存/恢复 `wDestinationWarpID`，保留 Kanto/Johto 现有地图身份和 SRAM 格式。
- [x] 补充无 ROM 构建的静态契约/故障注入测试；跨版本允许原 MUS-243 音乐测试的最低版本检查。
- [ ] **待用户本地红/蓝正式编译和手机实际验收**：先备份 SAV，分别在关都、若叶镇、30/31号路、向导家与门房，以原先可能卡住的旧档 Continue→四向走动→出入门→存档→退出→再读；检查坐标、方向、Warp、碰撞、音乐/地点、关都旧档。失败不得视为修好。该修复不保证兼容所有已改变 SRAM 布局的历史版本。
- 本轮只交开发增量/从最新干净 HEAD 全量的互斥补丁合集；不由 AI 编译 ROM 或 Git Commit/Push。正式版本 `.243→.244`，TEST-231 不变。

---

## MUS-243-DOC-001 / PAL-5.62.243 — 用户实机验收后正式收口（提交准备，尚未 Git Commit）

- [x] 用户在 MUS-243 交付后确认：**已按上一轮所列项目实际测试，均未发现问题**。本轮将此作为用户实测反馈，涵盖 Route30↔Route31 双向无缝同曲续播、步行/骑行、GSC/RBY/RND 等模式、不同地点应正常换曲，以及已要求的门房和既有功能回归；这不是 AI 自行运行游戏的结果。
- [x] LOC-240 地点乱码修复已有用户实际确认：存档和 Continue 地点名称正确，门房内保存显示 Route31；门房在 Gold 原始地图资料中归属 `LANDMARK_ROUTE_31`，原版 Gold Continue 本身没有 PAL 的地点显示扩展，现行显示保留。
- [x] JSON-TRACK-002 已应用：根目录取消全局 `*.json`，仅指定生成/缓存目录忽略 JSON，源合同默认可被 Git 发现；门房合同 JSON 不覆盖、不重复创建。用户尚未确认新的 Git Commit。
- [x] MUS-241→242→243 音乐修正保留：已开放 8 张城都活动地图的 Gold 曲目、门房按来源继承、同曲缓存与无缝续播，修复 `.rbyFamily` 未定义标签并加入离线预检。**仅8个已激活槽位有运行时音乐映射，不是222个城都稳定ID全部完成。**
- [x] 本轮仅整理收口文档及按项目要求重新生成开发状态→收口状态增量、`.239` 已确认 HEAD→收口状态全量、工具反向隔离和两笔拟提交日志；**不修改已验收游戏 ASM、地图/音乐数据或版本 `PAL-5.62.243`**。
- [ ] **提交前用户侧最终确认**：如有可用的最新正式 Red/Blue MAP，可据实际产物核对 Bank 空间；当前对话没有提供 `.243` 新 MAP，不能凭旧 MAP 写“空间已审计通过”。用户自行按下述双提交顺序 Git Commit/Push 并确认新 HEAD。
- [ ] 下一批未开放地图/室内音乐仍待逐图接入及独立验收；门房全部变体、老存档与所有平台兼容不由本次反馈自动推定全覆盖。

---

## MUS-243 / PAL-5.62.243 — 30/31号道路无缝同曲播放位置保持（历史开发条目；最新验收见上方 DOC-001）

- [x] 金版原版 `home/audio.asm` 与 Route30/Route31 的同曲规则对照；确认当前仅映射 8 个已激活槽位，不是所有 Gold 地图。
- [x] 进入新 Header 前快照上一 Gold 场景 + RBY ID，同曲且当前缓存正常时跳过无缝连接的重播入口；步行/骑行开关/Surf 单独判断。
- [x] 增加 9 项不编译 ROM 的场景与故障注入检查，执行 ASM 预检及既有审计。
- [ ] 用户在本机编译正式红蓝与 MAP，验证双向无缝走路/骑行续播、不同曲正常换曲、门房、战斗、存读档和关都回归。
- [ ] 用户决定验收与 Git 提交；前轮 JSON、LOC、MUS-241/242 都未有新的已确认提交点。

## MUS-242 / PAL-5.62.242 — 修复 MUS-241 缺失的汇编局部符号并建立交付前预检（待用户构建，2026-10-29）

- **用户构建失败证据**：用户应用 MUS-241 后 `main.asm(3068) -> engine/menu/options_menu.asm(968): Unknown symbol "ResolveMusicStyle.rbyFamily"`；因此 MUS-241 不可按“成功编译”或“游戏已验收”表述。前轮 Python 60 项场景静态测试没有验证局部标签实际存在。
- **精准修复**：原 `ResolveMusicStyle` 中 `jr .rbyFamily` 引用不存在的局部标签，改为 `jp .legacyStyle`，对 RBY/RBY+C 仍走既存基础风格路径；不动 Gold 稳定 ID、门房来源、JSON 追踪、LOC-240 地点或存档布局。正式版本 `.241 -> .242`；测试版不变。
- **持续防回归**：新增 `tools/asm_symbol_preflight.py`，默认全工程检查 `jr`/`jp`/`call` 引用的局部点标签是否在同一 RGBDS 全局作用域定义；兼容无冒号局部标签、宏定义与行内宏标签。`tools/tests/test_asm_symbol_preflight_242.py` 使用真实 MUS-241 故障注入、跨作用域和宏用例校验检查器。**后续任何修改 ASM 的窗口，交付前必须运行** `python tools/asm_symbol_preflight.py` 及相关工具测试；失败不得交付。
- **强制边界**：静态 PASS 不涵盖绝对/跨文件符号、条件编译、`JR` 距离、Bank/SECTION 超额或 RGBDS 链接；本项目禁止 AI 编译 ROM，故用户本机应运行 `python tools/asm_symbol_preflight.py --build`（可用 `--rgbds-prefix` 指定工具路径），触发 Red/Blue 正式和 TEST 两色及正式 MAP 的真实构建。构建失败不能验收，成功也需实机音乐回归。只交本轮增量与从最后确认 HEAD `2b0d2607` 起的累计全量；用户 JSON/LOC/MUS-241 均已应用但未提交。AI 不 Commit/Push。

## MUS-241 / PAL-5.62.241 — 城都 8 张已激活地图的音乐场景与中立门房（开发待验，2026-10-29）

- **前置工作区**：用户确认已应用 JSON-TRACK-002、LOC-240（地点显示实机已正常），尚未 Git Commit。此次只追加 MUSIC-241 增量；不重复添加/覆盖之前 JSON、Save/Continue 名称修复。正式版本 `.240 -> .241`，`TEST-231` 不变。
- **原版核对**：MUS Gold `data/maps/maps.asm`：若叶镇 New Bark、29 号路 Route29、吉花市 Cherrygrove、30/31号路同为 Route30、向导家 Cherrygrove、桔梗市 Violet、31号路门房 Route30（但中立门房按进入来源继承，不固定开一段歌曲）。旧 `NPC-5.62.243` 的 `LookupJohtoMapGSCMusic` / `CheckJohtoMusicSceneTransition` 仅作五模式与场景缓存参考，绝不直接使用旧物理地图号。
- **新工程映射**：以 `(wCurMap=$FC, region=Johto, stable local ID)` 经 `GetJohtoActiveSlot` 查找 8 条活动槽位的 Gold 主题；状态/表 `0,1,2,3,4,125,5,6` 对应 8 槽。只有当前地图默认 BGM 才参与 Gold 场景映射，战斗、Surf、飞行、GB Player 直选曲继续走现有全局风格路径；Bike Song Off 的骑行仍使用当前地点主题。
- **门房音乐**：进入门房的已登记 Warp 在源 ID 被覆盖前，写入原来闲置的 `$D7C9` `wJohtoGateMusicSourceLocalID`。来自 Route31 ID4 时保留道路 RBY/GSC/RND 已在播曲，来自 Violet ID5 时保留城市曲；旧存档或非法来源退回 Route31 主题，不能从共享句柄 `$FC`、`wWarpedFromWhichMap` 或陈旧 `wLastMap` 猜来源。返回同侧尽量不重启，跨到另一侧选目标地点曲。门房仍**不额外显示地点牌**，地点显示独立。
- **缓存与存档**：`$D7CA` 由旧未用字节记录最近 Gold 场景，不变更后续 WRAM/SRAM 地址或存档长度；跨不同 Gold 场景（即使同 RBY ID）仅在 GSC/GSC+C/RND 且播放地图 BGM 时清除旧原曲缓存。RND **不在进门/地图载入时主动抽曲**，只在真正启动新曲时重抽；RBY/RBY+C 不被强制切换。切回关都清除场景标识并在相应模式下恢复正常选曲。
- **交付和验收边界**：本轮静态测试与补丁回放不等于 ROM 通过。AI 不编译 ROM、Commit 或 Push；等待用户本机红蓝 ROM 构建、新 MAP、五种模式、门房两侧进出、Bike Song On/Off、Surf、存读档、关都与渡轮回归。详情 `docs/JOHTO_MUSIC_SCENES_241.md`。

## P6-LOC-240｜PAL-5.62.240 — 城都存档／Continue 当前地点乱码修复（开发待本机验收）

- 本轮以用户已应用、**尚未提交**的 JSON-TRACK-002 作为增量前置；用户主 ZIP 的已提交 HEAD 仍为 `2b0d260729dbf28bc72dd9a739e646b1bfaf35e8`，不是新 Git 提交。全量补丁从原 `.239` ZIP 累计包括 JSON-TRACK-002 和 LOC-240，不能和增量叠加。
- **静态根因**：`DisplayContinueGameInfo` 与 `PrintSaveScreenText` 原本都 `callba GetMapNameForSaveScreen`。城都的 `$FC` 经 Bank `$35` 特殊入口可返回名称指针；若文本在 `$35`（桔梗市 `JohtoPilotVioletName`），随后 Bank `$1C` 的拷贝循环会从错误 ROM Bank 读取。部分旧地名位于 `$1C`，因此不是所有城市都必然乱码。
- **修复**：两个菜单统一改走浮动 ROMX 的 `GetCurrentMapNameForSaveScreen`；仅对 `(wCurMap=$FC, region=Johto)` 按稳定 ID 的活动地图 profile 求 Gold Town Map 地标，在城都浏览代码所在 Bank 直接复制名称到 `wBuffer`，将 `_` 换成空格。其余关都路线继续调用旧 `GetMapNameForSaveScreen`，保留关都菜单逻辑。GuideGent 室内归吉花市，Route31VioletGate 归 Route31；不改变场景地图切换地名牌、Fly、Warp、存档结构或音乐。
- Bank `$1C` 近满，新增代码全在浮动 ROMX；正式版本升到 `.240`，TEST 仍 `.231`；附静态回归工具，但**未在本环境编译 ROM 或手机实测**。用户需本机红蓝正式编译、核对新 MAP 并测试城都 8 个活动槽位的存档／Continue；尤其桔梗市、向导家、门房；再检查关都存档页面和 Continue、地图切换提示牌、存档后实际读档。测试通过后才可清理并准备 Git 提交。
- 音乐问题暂不合并到本轮：城都场景选曲和门房来源继承 BGM 为另一个专项，避免一个补丁同时改变显示和音频导致定位困难；已有 JSON 规则修改也不应丢失。

## P6-DOC-001｜PAL-5.62.239 — 当前 Worktree 清理与门房合同追踪（提交准备）

- **真实基线**：用户 2026-10-28 22:39 导出，`常规功能备份`，HEAD `5c41a6960556732d8364eb7ec87594e330784969`（P5 / `.233`）；当前为 `.239` Worktree，尚未获本轮 Git Commit 确认。本次只整理源文件追踪和记录，不改游戏 ASM、图块、Warp、音乐设置或版本。
- **JSON 处理**：手机本地 `tools/johto_pilot_door_contracts.json` 先前未被 Git 追踪，补丁中的新增文件与现有同名文件冲突。现用户用包含忽略项的 ZIP 提供了完整 8,702B 合同；SHA256 `714507d2a49dd299d9b0a1bdef7f8497d7a230a9f75b42e665f8f934ad4815e5`。只调整 `.gitignore` 对此精确文件例外，不修改合同内容。清理增量**不得再次添加 JSON**；正式工具提交时须由用户把现有文件纳入 Git 索引。
- **运行证据分级**：用户反馈门房左右进出已未观察到卡门或按键异常，属于用户实测反馈，但并非八条 Warp 各场景、Red/Blue 全矩阵验收；向导家曾有实机进出通过。包内正式 Red/Blue `.239` MAP 已附带，符号可见 `Map Name Sign` 和 `Menu Shortcut Helpers`，本轮不由 AI 重新链接 ROM。
- **本轮静态复核**：使用 MUS-1.0.1 + NPC-5.62.243 参考，城都专项静态审计 66/66，门房合同审计 12/12，Python 测试 59/59；这些不是手机结果。地图与工具的累计未提交差异依项目规则拆成功能与工具两笔，避免重复把同一个 JSON 当作新增补丁覆盖现有文件。
- **延期**：门房继承进入来源的 BGM、各城都场景的 GSC 选曲/缓存和 Options 音乐设置尚待专项开发；不得借本次清理把音乐错误写为验收。还有室内存读档和关都综合回归待补充。

## P6-BANK-001｜PAL-5.62.239 — P5 干净工程累计恢复与 Bank $3D 容量修复（待红蓝链接验证）

- [x] 以用户 2026-10-28 新导出的干净 P5 / HEAD `5c41a696` 为唯一源码基线，回放 GATE-005 累计功能源码（P6 室内、GATE/地图、工具和地名牌），不覆盖导出元数据与旧红蓝 MAP。
- [x] 原 P5 红蓝 MAP 均记录 Bank `$3D` 只余 `$006c`（108B）；GATE-005 地名牌增加城都名称和解析代码，`Menu Shortcut Helpers` 仍固定 `$3D`，因此出现无法放置该节的链接报错。现将两段仅经 `callba` 从 ROM0 调用的 `Menu Shortcut Helpers` 和 `Map Name Sign` 改为浮动 ROMX，保留内部名称指针在同一段，免再次挤占固定 Bank `$3D`。
- [x] 检查代码位置与调用约定，新增只读的 Bank 布局静态回归检查；不修改原关都门口、门毯及门房运行逻辑。
- [ ] **必须用户本机重新编译 Red/Blue 并提供本轮新 MAP**，确认 `$3D` 容量及新分配 Bank，无其它链接断言或溢出；ZIP 自带 MAP 为 P5 旧版，不能作为 `.239` 新链接证据。
- [ ] GATE-005 之前门房左侧 A/B 失控及名称牌问题仍按用户实机反馈再验收，不能因补丁恢复、静态检查而宣布修复成功。

## P6-GATE-005 / PAL-5.62.239 — Route31/Violet 左侧回程与地点牌候选修复（实机未验）

- [x] 用户手机反馈 `.238` 从门房往桔梗市左口出来后，会出现下方空白地点提示框、控制短暂异常，需要多次按 A/B；用户还要求门房内部**不弹出地名牌**。`GATE-004` 静态完成不代表手机验收；不得继续称之为通过。
- [x] 以用户 2026-10-28 20:28 导出的 **实际 PAL-5.62.238 Worktree ZIP** 为唯一增量基线；部分先前补丁没有应用，不能再要求叠加旧 GATE-004。
- [x] 对照旧 `NPC-5.62.243/docs/JOHTO_GATEHOUSE_READ_FIRST.md` 的中立门房规则，在 `engine/overworld/map_name_sign.asm` 使用共享地图句柄 `$FC` + 城都地区 + stable ID6 精确屏蔽过渡门房的名称牌；不会屏蔽关都门房或整个城都。
- [x] 同时修复共享 `$FC` 被当成关都真实地图号读取 MapNames 的风险：已启用城都 ID0..5 及 ID125 的地名从当前 stable ID 解析到 map-sign 自身 Bank `$3D` 的本地字符串；门房直接继承前一地点，不触发空白框；不增加已拥挤 Bank `$1C` 的文字数据。游戏自身 Town Map/Fly 名称表不变。
- [x] 新增源码静态预检与错误注入测试，拦截“漏屏蔽门房 / 错区域 / 回退关都 $FC / 使用错误文本 Bank”等回归。保留目前 `.238` 的门毯碰撞-only、无强制左右迈步及关都原始控制状态路径。
- [x] 这次上传的 ZIP 中缺少 `tools/johto_pilot_door_contracts.json`；依据此前**已向用户交付**的 GATE-004 全量补丁原样恢复，并使用 MUS 审计 12/12 通过；不复用 GATE-004 其它未应用的代码。
- [ ] **待用户编译及手机实测**：红蓝 ROM/MAP；31 路、门房、桔梗市两条 Lane 反复出入；左口第一次出去无空白框、不需 A/B 解锁；门房内部无地名牌；进入桔梗市显示正确名称、相邻预览不花屏，旧向导家及关都门房正常。
- [ ] 如果左口控制异常仍存在，需获取 `.239` 新 ROM 对应的视频或逐帧记录，继续查 `wd730/wd736`、Joypad/map script 时序；本轮**没有证据证明**空白框就是无法移动的唯一原因，不强制清除脚本标志以免破坏关都。

## P6-GATE-002 / PAL-5.62.237 — 修复本机 RGBDS 活动槽位 ASSERT（编译待重验）

- [x] 用户本机 `main_red.o` 报 `data/johto_stable_id_slots.asm:25 Assertion failed`。已定位原版 GATE-001 将 `NUM_JOHTO_ACTIVE_MAPS` 扩至 8，却遗留 `ASSERT ... == 6`；此前 59 项静态审计没有覆盖汇编中的字面断言，这是交付漏检，不能称上一版编译通过。
- [x] 同步改为 `ASSERT NUM_JOHTO_ACTIVE_MAPS == 8`，不改 stable-ID 到活动槽的路由字节、地图 Header、Warp、地图资源、游戏版本或已经能进出的旧房屋。
- [x] 迁移审计新增 `rgbds_literal_active_count_asserts`：扫描实际 ASM 的硬编码活动槽位断言，检查所有值与常量一致，要求稳定槽位表必须保有断言；加入故意恢复 `==6`、其它 ASM `==6` 和删除断言的负向测试。
- [ ] 用户重新执行 Red/Blue 正式构建并查看此错误是否消失、是否出现后续汇编/链接问题；提供真实新 MAP 后再审核 Bank 空间。未进行 AI 编译或手机验收，不写成 PASS_BUILD。

## P6-GATE-001 / PAL-5.62.237 — 桔梗市 ID5 + 31号道路门房 ID6（地图功能开发待本机验收）

- [x] **实际移植**：在已应用 P6-TOOLS-002 的 PAL-5.62.236 主项目上，依据用户 MUS-1.0.1 Gold 主参考和 NPC-5.62.243 成熟 RPP 运行素材，新增桔梗市 20×18 与东西门房 5×4；金版原始 `.gold.blk` 独立保存，运行版采用旧分支紧凑图块。逐像素复核：城市 368,640 像素、门房 20,480 像素与 MUS 底图零差异。不是整批自动导入其它地图。
- [x] **稳定编号与资源**：激活 stable ID5=VioletCity、ID6=Route31VioletGate；原 ID0–4 / ID125 不变，活动槽 6/7；独立门房 Tileset30/Bank `$47`，户外资源进入已存在 Bank `$43`，城都源资源保持 Bank `$42`；新增 Header、两张运行 `.blk`、纹理与 Blockset、地图属性和 Town Map/飞行地标查表，未改关都物理 ID、存档结构或旧五图连接。
- [x] **八条门房 Warp**：31号路 (X4,Y6/7) 左入门房右侧 (X9,Y4/5)；桔梗市 (X39,Y24/25) 右入门房左侧 (X0,Y4/5)；门房两侧在朝外 LEFT/RIGHT 撞边界时分别返回原城市和道路。目标 map 与 ordinal 全部按零基重登记，不照搬 Gold/旧 RPP 旧地图号；未开放的室外边界、桔梗市其余室内依旧封闭。
- [x] **防止卡门及错误出门**：仅已登记门口、对应方向绕过地形双砖碰撞；踏上实体门格的同一步触发 Warp。门房内门毯只按指定 LEFT/RIGHT 碰边界触发；额外检查避免站在毯上向上/向下撞墙时误传送。非门房、非城都地图继续走旧 RPP 碰撞代码，不强制自动步出门格。
- [x] **离线检查**：MUS 地图布局底图像素一致；当前静态迁移审计 59/59 通过；MUS 环境下 Python 单测与负向测试 44/44 通过；门房 ID6 已登记明示的八条入口/出口合同，取消旧工具“无门房已开放”的错误固定假设。没有 AI 编译 ROM，既有 MAP 并非 `.237` 构建产物。
- [ ] **本机必测**：Red/Blue 正式编译和最新 MAP，查 ROM0、Banks `$41/$42/$43/$47` 空间；31号路两格朝 LEFT 单次入门房、桔梗市两格朝 RIGHT 入门房，进门落点、四格方向门毯按外侧方向出门、反向立即返回、侧向撞墙不误出、读档后继续往返；原向导家自动下迈、五张户外地图连接、渡轮、Town Map/Fly、关都房屋回归。只有实机通过才能标记 P6-GATE-001 已验收/准备提交。

## P6-TOOLS-002 / PAL-5.62.236 — MUS 主参考的室内转换、Warp 到达与门房方向审计（工具-only，开发待验）

- [x] 按用户最新要求，`MUS-1.0.1.zip` 是唯一主 Gold 参考；不要求同时上传 pret。当前 PAL `.236` 工程是转换目标，NPC-5.62.243 旧 RPP 只作为实现经验来源，不混作 Gold 数据源。
- [x] 修复 `johto_indoor_collision_adapter.py`：支持明确指定 `--gold-map/--gold-tileset/--rpp-tileset`，并能从 `home.asm` 解析当前 ROM0 `JohtoHouse_Coll`，不再错误地只查 `data/collision.asm` 或默认比较旧 `gate` Tileset。
- [x] 适配 `johto_indoor_registration_generator.py` 到当前 stable-ID 架构：核对 ID125→slot5、Header 指针/Bank、资源描述符、source record、4×4 runtime/reference layout、三条 `$FB` Warp、ROM0 碰撞表断言；未知地图 fail-closed，不自动写 ASM。
- [x] 新增 `johto_pilot_door_contracts.json`、`johto_warp_arrival_audit.py` 和 `johto_gatehouse_behavior_audit.py`：对比 MUS 原始 Gold `DOOR` / `WARP_CARPET_DOWN`、Gold 一基 Warp 号、RPP 零基登记序号、进门单次 UP、室内双 DOWN 出口、户外自动 DOWN 到 `(25,10)`；统计 MUS 24 个门房地图/100 个 Warp，并要求未来门房先有明确合同。
- [x] 新增 `johto_indoor_pipeline.py`：一条命令在隔离目录产出候选 `.blk`、像素映射、碰撞复核、注册审计、到达合同、Gold 门房库存和输入 SHA-256；不会改 RPP 项目、不会编译 ROM、不会自动启用新地图。
- [x] 使用 MUS 单独执行完整管线：当前 PAL 静态审计 51/51 PASS；Gold 门/Warp 清单 PASS；房间像素候选为 `PIXEL_CANDIDATE_ONLY`；注册审计 `PRESENT_STATIC_ONLY`（14项）；到达审计 17/17；Gold 门房审计 10/10；碰撞审计 14 项需人工/运行时复核，符合 DOOR 与方向门毯不能自动等同的安全策略。
- [x] Python 单元/负向测试 32/32 通过，含错误出口坐标、错误自动迈步方向、删 Header descriptor、未注册地图、未有合同就激活门房 ID 等故障注入。
- [ ] **强制未验项**：没有编译正式 Red/Blue ROM、没有新 MAP、没有手机运行证据。当前输出必须保持 `OFFLINE_REVIEW_REQUIRED`、`runtime_verified=false`、`rom_built=false`、`phone_accepted=false`；不可把 32 项测试通过当作游戏验收。
- [ ] 运行命令：`python tools/johto_indoor_pipeline.py --project . --gold-root <MUS-1.0.1解压目录> --output <项目和MUS目录之外的全新空目录>`。Pillow 用于像素转换；若缺少则 `python -m pip install Pillow`。本轮未修改游戏 ASM、地图、ROM 版本号或测试版本号。

## P6-TOOLS-COMPAT-002 / pret 与 MUS 双参考源码二次审计（待用户应用验证）

- [x] 本轮 002 取代尚未应用/未验收的 COMPAT-001 包；以当前 PAL-5.62.236 + P6-TOOLS-001 导出工作区为增量基线，不需要先应用 COMPAT-001。
- [x] 除原地图、Warp、连接与碰撞源码语义比较之外，加入引用的 Gold `.blk` 原始字节 SHA256 和 `data/tilesets`、`gfx/tilesets` 所有资源字节 SHA256，缺失引用文件直接报错；不允许因文件同名而错误批准变化后的地图。
- [x] 完整审核两份用户参考源码：pret、MUS 均 368 张注册地图、1241 个 Warp、142 条连接，239 个 `.blk` 与 tileset 资源的实际内容一致；门/Warp 审计与当前 `.236` 试点审计两边均通过。
- [x] 另列 MUS 与 pret 7 个不同的 `maps/*.asm` 事件脚本；即使 Warp 表一致，也不声称完整脚本行为相同。两边分别通过 5 项室内/30、31 号道路离线 Smoke 测试；更新后的 Python 单测 27 个测试，26 个通过、1 个在无环境变量时跳过，另对两个真实 Gold 根单独补跑全部 Smoke。
- [ ] 仅证明离线迁移工具双参考源码兼容；未由 AI 编译 pret/MUS ROM，也未执行游戏手机测试。MUS 的地图连接宏结构不同，工具解析的是有效连接数据而不是要求源码文本一致。两份 `.rgbds-version` 分别为 1.0.0、1.0.4；用户本机如需分别构建 ROM，应使用各自规定版本。

## P6-TOOLS-COMPAT-001 / pret 与 MUS Gold 源码双项目兼容（工具开发待验）

- [x] 新增只读 `tools/johto_gold_compat.py`：自动识别 pret `pokegold-master/` 嵌套目录和 MUS 平铺目录；支持 `--gold-profile auto|pret|mus` 严格校验，遇到缺文件、多个候选根或 profile 不符时 fail-closed，不自动改源码或解压 ZIP。
- [x] 将 Gold 根目录解析接入门碰撞审计、室内候选转换、资源审计、连接基线、离线候选管线、批处理与迁移审计；默认自动识别，既有单独工具也能显式指定 profile。
- [x] 对本轮两份真实源码实测：pret 与 MUS 均为 368 张注册地图、368 份属性、417 个共享 Block 布局别名、1241 个 Warp、142 条直接连接和 28 份碰撞表；地图名、尺寸、布局引用、连接、Warp 与碰撞表的语义清单一致。门/Warp 审计两边均 PASS；向导家图形转换两边均得到 12 个已使用区块、0 个未映射区块（仍只是像素候选，不等于碰撞/ROM 验收）。
- [x] 新增 `tools/tests/test_johto_gold_compat.py`，覆盖平铺/嵌套根目录、MUS/pret profile、profile 不符、重复根目录拒绝，以及语义差异必须报警。
- [ ] **边界**：这证明当前离线迁移工具可兼容两份参考源码，不代表两个 ROM 已编译或运行。pret 声明 RGBDS 1.0.0，MUS 声明 1.0.4；本环境没有 RGBDS，按项目要求不编译/链接 ROM。用户本机应按各自 `.rgbds-version` / `INSTALL.md` 的对应工具链分别构建；如果两份文档/版本声明冲突，先核对工具版本，不自动改 `.rgbds-version`。

## P6-TOOLS-001 / PAL-5.62.236 — 迁移 NPC-5.62.243 首批离线 Python 工具（工具补丁待验）

- [x] 只迁移经过选择的工具模块，不整包复制 185 个 `.py`：Gold 源地图解析、离线候选转换/验证、Gold 142 条直接连接基线、Gold 门碰撞/ Warp 语义，以及适配当前稳定 ID / `$FC` 运行句柄 / `$FB` 登记 Warp 的 `johto_pilot_migration_audit.py`。
- [x] 将 `johto_rpp_pipeline.py` 的当前项目接入检查从旧 `data/mapHeaders` / `johto_native_maps.json` 适配到 `data/johto_pilot_map_headers.asm`、活动槽位和当前室内登记表；`--adjacent-pair` 使用独立 Gold 源拓扑校验，不把旧 RPP Header ABI 审计误用在当前工程。
- [x] 当前源码专项静态审计：52/52 项通过（包括 Gold 368 图/ Warp 来源、142 条 Gold 连接基线、Route30↔31 条带、六个活动资源槽、ID125 稀疏映射、向导家实体门、两格 DOWN 门毯、ROM0 碰撞表和自动迈步控制流）。
- [x] 工具测试 21/21 通过；含故意删除反向连接、删除 Route30 SOUTH Header 首字段、错门坐标、误把 `$12` 门毯加入 STEP_ON 表、自动步进方向反转、碰撞 `$37` 缺失、Warp 路由缺一条、ID125 错映射等负向用例。离线候选管线成功生成 Route30↔Route31 配对及 GuideGentsHouse 候选。
- [ ] **边界**：以上均为静态/离线工具验证；没有编译 ROM、没有生成当前游戏的新 MAP、没有手机验收，也没有把候选地图自动导入游戏。报告中的 `runtime_approved/build_performed/phone_accepted` 必须保持 false。
- [ ] 本机可运行：`python tools/johto_pilot_migration_audit.py --project . --gold-root <pokegold-master路径> --reference-root <NPC-5.62.243源码路径>`；离线候选转换和房间像素比较依赖 Pillow（缺失时执行 `python -m pip install Pillow`）；候选输出必须放在项目和 Gold 源码目录之外，例如 `python tools/johto_rpp_pipeline.py --gold-root <Gold路径> --project . --output /tmp/johto-route30-31 --adjacent-pair Route30 Route31`。
- [ ] 第二批室内转换、到达落点/自动迈步合同及门房方向审计已在 P6-TOOLS-002 实现；不要直接启用旧版 `johto_map_release_audit.py` 或 `johto_rpp_connection_guard.py` 的旧运行时 ABI 模式。当前审计已覆盖向导家和现有 30↔31；后续新房屋需增加明确合同与负向测试。

## P6-INDOOR-006 / PAL-5.62.236 — 对齐用户提供的已实测 RPP 金银旧分支门禁（卡门复修，待手机验收）

- [x] **用户反馈**：应用上轮 P6-005 后，吉花市向导家门口依然像障碍物，按上无法踏入；故 P6-005 没有获得运行验收。此前“将 `$37` 加入白名单、移动表到 ROM0 就能进入”的判断不能冒称已证实。
- [x] **以旧 RPP 分支而非 Gold 图块为执行基准**：对照用户附带 `参考源码/NPC-5.62.243_金银分支` 的 `home/overworld.asm::CollisionCheckOnLand`、`CheckWarpsNoCollisionLoop` 和 `engine/overworld/johto_route33_collision.asm::JohtoCherrygroveHouseDoorStepAllowed`。旧分支在精灵阻挡检查后、通用 tile-pair/passability 前按吉花市地点/方向/玩家坐标放行，然后在实际登记的门格踏格时优先直达 `WarpFound1`。此前新工程漏了两层受限入口逻辑。
- [x] **第一层：单门精确放行**：`home/overworld.asm` 的 `CollisionCheckOnLand` 新增条件 `wCurMap=$FC / wCurRegion=Johto / wCurLocalMapID=2 / UP / (Y10,X25)`，从现有 sprite/edge 检查后直达 `.noCollision`；其它位置仍执行原 tile-pair 和 `CheckTilePassable`。不为所有 `$37` 增加特殊通行权限，也不修改跳崖。
- [x] **第二层：门格直接 Warp**：`CheckWarpsNoCollisionLoop` 已核对 `wWarpEntries` 的位置 `(Y9,X25)` 后，且相同地区/地图/方向满足时，恢复栈中的 HL/BC 并跳 `WarpFound1`，复制旧分支做法但只作用于唯一开放的向导家；其它地图和触发类别继续原通用门砖/毯处理。
- [x] **保留 P6-005 双向修复**：仍从室外门 `(9,25)` 入室、室内落 `(7,2)` 无自动步进；两个 `(7,2/3)` 的方向门毯朝下碰边缘出屋，返回室外 `(9,25)` 再 `PlayerStepOutFromDoor` 自动 DOWN 到 `(10,25)`。房间图块、Header、固定 ID125、Warp 表、ROM0 碰撞数据、已验五张户外图/关都图均不改。
- [ ] **未验收**：本环境不执行 ROM 编译/链接和手机实测；请本机重新编译正式红蓝、检查 ROM0/Bank 空间，并使用新启动 ROM 测真正的单次 UP 进门、入室第一按 DOWN、双出口、返回自动迈步和立即反向再入；不得使用旧即时存档假装加载新代码。

## P6-INDOOR-005 / PAL-5.62.235 — 吉花市实体门 / 室内方向门毯往返联合修复（开发待验）

- [x] 参考 Gold 的 `GuideGentsHouse (2/3,7)` 两格 `WARP_CARPET_DOWN` 与吉花市 `(25,9)` `DOOR` 及旧分支 `JOHTO_GOLD_DOOR_GATE_POLICY.md`；原房间运行块还原的底图与 Gold 像素一致，不修改 `.blk`、尺寸或固定 ID125。
- [x] 根因 1：`JOHTO_PILOT / JOHTO_HOUSE` 碰撞白名单原在 ROMX `$43/$46`，多个调用者按 `wTilesetCollisionPtr` 直接读未切 Bank 地址；不依赖“刚好当前 Bank 正确”，将两份总计 12B 的列表迁到 ROM0，保持 GFX/Block 和旧关都资料不变。
- [x] 根因 2：将 `$12` 当作普通 STEP_ON Warp 会在走上 (7,2)/(7,3) 时立即传送。改为可站立，普通走到出口时不传送；只有从 y7 朝 DOWN 撞边界才通过现有 `CheckWarpsCollision` 触发，向上离开/左右换 Lane 不触发。不改变已验收的户外实体 DOOR 踏格机制。
- [x] 保留入口 `(9,25)` 到室内 `(7,2)`、室内两条出口到户外 `(9,25)` 的登记式 Warp，确认目的地 tileset 变化会在 `LoadTilesetHeader` 重定位；入屋/室内读档后由 `IsPlayerStandingOnWarp` 重新设置目标门毯站立标志，不依赖室外遗留状态；落回户外的 `$39` 被 `IsPlayerStandingOnDoorTile` 识别，`wd736 bit0 -> PlayerStepOutFromDoor` 自动 DOWN 到 `(10,25)`；室内毯不在 DoorTileIDPointers 内，因此入室不自动迈步。
- [ ] 按原项目规则，AI 不编译链接 ROM。本机正式红/蓝编译/MAP 查 ROM0 与 Bank43/46 空间；手机逐条验收单格 STEP_ON 入室、双 Lane 踏毯不传送、从毯再 DOWN 传送、返回自动 DOWN 一格、立即反向再进、左右擦边、存读档/旧五图/渡轮/关都房屋。未提供用户实测前不得标记为 PHONE PASS。
- [ ] 当前室内仅启用两条 DOWN 毯；将来扩展 JOHTO_HOUSE 其它类型 Warp 时不得直接沿用本轮“整 tileset 跳过无碰撞触发”分支，需先拆分同图的 DOOR/STAIR/方向门毯检测并回归测试。

## P6-INDOOR-003 / PAL-5.62.234 — 向导家实体门卡住修复（开发待验）

- [ ] 参考源码前置核验：P4 含 Gold/旧分支交接 ZIP 存在且完整；须沿实际 Gold `DOOR` / `WARP_CARPET` 行为核对，不照搬旧 mapconst。
- [x] 根因定位：吉花市 Gold block `$14` 的入口 `(Y9,X25)`，朝上移动时碰撞测试检测 8×8 图块 `$37`，现有 `JOHTO_PILOT` 允许列表无 `$37`，故玩家无法踩上已登记的 Warp。门下半图块 `$39` 原本已在 Warp 检测表，但只有 `$39` 不足以触发。
- [x] 在独立城都户外碰撞白名单加入 `$37`，保留其它图块；在已存在的原生门框表登记 `JOHTO_PILOT / $39`，让进入/返回复用原 `PlayerStepOutFromDoor`，从 Gold DOOR 落点向下自动离门。室内 Gold 门毯在该旧版曾被错误列为 `$12` 踏格触发；现已被上方 P6-005 的 DOWN 碰撞触发方案取代，不得恢复。未增加 ROM0 功能入口，最终空间需新 MAP 确认。
- [ ] 用户本机编译正式红蓝、提供新 MAP（确认 ROM0 和 Bank），在 `(10,25)` 朝上走入 `GuideGentsHouse`；内部 `(7,2)/(7,3)` 走出、出门自动向下走、立刻反向重进；两格分别往返、室内存读档和原 P5 户外/渡轮/关都房屋回归。
- [ ] 首批新城都室内底层仅在上述场景用户实机确认后可进入正式清理。其它城都房门无登记 Warp，仍不能进入；$37 同形普通门砖现在可走上，后续接入其它房屋时应评估其闭门表现。

## 城都 P6-001 第一张室内（PAL-5.62.234，开发待验）

- [ ] 用户本机编译正式红蓝 ROM 并提供最新 MAP：核对 ROM0 未增长、新增 Bank `$46`、旧存档区地址不变。
- [ ] 吉花市 `(9,25)` 向导家进门、房内 `(7,2)/(7,3)` 双出口返回；核对房屋图形/碰撞/音乐/地名。
- [ ] 在室内存档、读档，再出门；Town Map 高 ID125、渡轮、旧户外地图/关都室内回归。
- [ ] 若测试失败先局部修复，不把 P6-001 和下一张房屋一起提交；用户要求验收清理时按项目规范交三件套。
- [ ] 后续门房、洞穴、水域、多 Tileset、跨区域与通用边界逐类真实场景验证。长期技术记录见 `docs/JOHTO_MIGRATION.md`。

## P5-DOC-008 / PAL-5.62.233 — 五张城都户外地图累计验收及提交收口（2026-10-28）

- [x] **底层通用化**：四方向使用地区/稳定 ID 路由；地图属性驱动室外、Town Map 地标和音乐，地名牌完整 ID 比较；登记式 Warp 为 fail-closed 空路由，渡轮保留旧行为。
- [x] **Route30 / ID3**：Gold 原始10×27，运行版11处跳崖碰撞兼容，吉花市↔30号道路双向连接。
- [x] **Route31 / ID4**：Gold 原始20×9，运行版8处兼容，30↔31有边界的10列×3行连接条带；未开放门房与洞穴入口保持关闭。
- [x] **Header 编译断言修复**：Route30 NORTH+SOUTH 曾少写 SOUTH 首字段，造成33B!=34B；最终补回 `$FC`，保留34B断言，并逐字段静态核对五张地图 Header。
- [x] **用户实测**：用户报告五张地图均跑过，30↔31树林显示、双向行走和跳崖未发现问题。此前 `.231` 的基础场景回归也已报告正常；不扩大为未测路径全通过。
- [x] **红蓝 MAP**：最新 `all_maps.zip` 正式红蓝 MAP 有五张城都 Header、资源及八条有向连接符号；ROM0 各余594B，Bank `$1C` 红版0B、蓝版39B，`$3D` 各余108B；后续优先 ROMX。
- [ ] **待后续实际触发验证**：真正城都室内/门房/洞穴 Warp、不同 Tileset、较大/非连续 ID 显示、详细存读档与关都全量回归、未开放217张地图。
- **本批正式提交**：按最新版模式 B 单提交，累计 P4 已确认 HEAD `6e65ad26…` 的 `.230` 到 `.233`；此前 `.231/.232/.233` 都没有单独提交记录，故不能只写两条道路。清理增量与 HEAD 全量二选一。下一批实测通过就及时收口，不再长时间叠功能。提交及 Push 由用户执行。

# P4-DOC-007 / PAL-5.62.230 — 城都阶段2收口（已获用户主路径验收）

- [x] **新编号保持不变**：若叶镇 0、29号道路 1、吉花市 2；阶段2新增吉花市与29号道路西口东西往返，北侧30号道路仍安全封闭；不启用旧城都地图编号。用户确认可步行进出吉花市，未报告明显异常。
- [x] 城都骑车：在当前3张活动城都室外地图骑车/跨图；与旧式 RBY/GSC/Random 的自行车音乐选择分开处理，不改变游戏角色骑行状态。
- [x] 城都飞行：预登记11个城都飞行地标，落点依赖已激活地图/有效Header及到访标记；当前只有若叶镇、吉花市可解锁并实际飞入。P4-002 因 Fly 地标局部标签作用域而链接失败、P4-003 修标签；P4-002 登记挂错 Kanto 地图加载入口、P4-004 改到 Johto 加载入口。用户确认修复后飞行正常、普通地图位置正常。
- [x] Bike Song Options 第3页：On 沿用原骑行音乐，Off 上车/下车跳过重播音乐的入口，当前播放 BGM 不重置；原音乐模式、地图切换音乐路径保留。用户实测 P4-006 表示正常。
- [x] 整理城都8份旧分阶段文档至长期 `docs/JOHTO_MIGRATION.md`，不为各开发版重复新建说明文档。
- [ ] **正式提交前**：用户以清理版源码编译正式 Red/Blue、核对新 MAP（含 Bank 空间）；此前项目包内旧 MAP 不是 P4-006 的新链接结果。未在本环境编译/链接或进行所有存读档/关都回归。
- [ ] 后续：30号道路/31号道路/桔梗市分小批新增；正式 NPC、剧情、宝可梦、草地遇敌、昼夜、未激活 Fly 目的地暂缓。
- **交付**：P4-001～P4-006 全部属 HEAD `8c1789757f529de6eeb43de17b9b2d3e3eb8646a` 之后未提交开发。模式B：本版已应用 P4-006→清理版增量、已确认 HEAD→清理版累计全量、`commit-message.txt`，择一使用补丁。版本 `PAL-5.62.224 → PAL-5.62.230`；未改变任何测试功能或测试版本号。

---

# P4-001 / PAL-5.62.225 — 吉花市地图第一轮（开发待验）

- [x] 从最新已提交 HEAD `8c178975` 实际源码开始，按总计划只接吉花市 ID2 与29号道路西口；原 Gold `.blk` 保留，运行图北口对未开放 ID3 设阻挡；地图名字、音乐及标牌登记。未修改 TEST-231。
- [ ] 用户本机红蓝编译、检查 Bank / MAP；验证29号道路↔吉花市、北口不可越界、Town Map 当前地点、原轮船／跳崖／人物无回归。
- [ ] 下轮独立讨论城都骑行、参考分支通用 Fly 到访解锁；吉花市室内、原版 NPC、事件、野怪、昼夜、宝可梦暂不做。

---

# P3-DOC-006 / PAL-5.62.224 / TEST-231 — 若叶镇＋29号道路第一批地图验收收口（2026-10-27）

- [x] **本轮基线**：用户最新确认的正式 Git 提交是 `PAL-5.62.219 / TEST-226`、HEAD `495b7dc86ff6cbed5ed80483d1e8488dcb0e70bf`，其干净源码来自本轮项目 ZIP；P3-001～005（TEST-227～231）是累计未提交开发补丁。本轮仅清理文档，不改变 ASM、资源、图像、游戏内版本或工具脚本。
- [x] **地图可进入**：启用仅两个新的城都稳定 local ID（若叶镇 0，29号道路 1），其余 220 个稳定 ID 暂不可达；关都旧编号及地图规则保留，不使用 `$E7/$F4` 等旧城都地图编号别名。若叶镇↔29号道路双向连接、渡轮进出、跳崖、人物跨图显示由用户逐轮反馈正常；本次未重新在手机复测全部路径。
- [x] **参考分支表现**：渡轮菜单文字恢复 `New Bark`（不是超框的 `New Bark Pass`）；恢复岸边水手和原参考分支船进出场景及相关对白，若叶镇三个贴图测试 NPC 已删除；29号道路现有四名角色是旧参考分支的占位人物/普通文本，非真正 Gold 捕捉教学或剧情移植。
- [x] **Town Map / Fly**：浏览旧分支 45 个城都地标；只有实际已激活的若叶镇是当前合法的城都飞行落点。用户在 TEST-230 报告飞行可用，TEST-231 提供了 Route29 普通地图配色画面并确认没有问题。TEST-231 从旧分支恢复 Johto Town Map RGB 调色板与 64 项图块调色板分配，并迁移加载代码到扩容 ROMX，关都原调色板表保留。**Fly 地图专门的最终版配色、关都飞行回归、旧/新存档及多 ROM 版本不是本次独立重测结论。**
- [ ] **有意推迟**：城都自行车白名单／骑车跨图、其他 220 张地图与全目的地到访解锁 Fly、真实 Gold 人物和捕捉教学、宝可梦／野生遇敌／昼夜／剧情。未激活城镇不能仅因存在地标便允许飞入；未来一次性复用参考分支的通用解锁逻辑，并以实际活动 ID / Header / 安全落点作门禁。
- [ ] **工程验证边界**：不由 AI 编译/链接 ROM；随源码保留的 `patches/rppred.map`、`patches/rppblue.map` 来自旧 TEST-226 导出，**不可**当成 TEST-231 新链接 MAP。请用户在本机使用本清理后的源码重建正式 Red、Blue（以及需要时的测试 ROM），检查新 MAP ROM0、Bank $03/$05/$1C/$35/$38/$41/$42/$43/$45、符号和长度；有条件再确认关都地图、Fly 与存读档。项目原有脚本/工具没有针对本阶段地图连接的独立强制审计入口；本次使用只读结构核验与补丁正反应用验证，不能声称全量地图运行审计通过。
- **清理交付**：模式 B，单笔拟提交；清理增量以已应用 TEST-231（P3-005）为前置，累计全量从 HEAD `495b7dc8` 干净项目 → 本次收口状态。两份补丁互斥，ZIP 内另附一份 `commit-message.txt`。由用户完成 Git Commit／Push，本环境不自行执行。
- **Version**：`PAL-5.62.219 / TEST-226` → `PAL-5.62.224 / TEST-231`（收口无额外升版）。

---

## P3-005 / PAL-5.62.224 / TEST-231 — 城都 Town Map 原分支配色修复（待验）

- [x] 从用户提供的 `NPC-5.62.243_金银分支` 原样恢复 `JohtoTownMapPals` 与 `JohtoTownMapPalAssignments`；此前地图使用关都调色板，故 Johto 图片绿／橙／蓝不协调。现在普通地图与 Fly 共用地区选择器，加载匹配的 RGB 颜色和 64 项 tile palette ID。
- [x] 原 `SetPal_TownMap` 银行 `$1C` 的表调用接口不变，但把完整调色板加载程序及两地区颜色数据迁到扩容 `ROMX`，不继续挤占 `$1C`。关都颜色字节未修改。地图 PNG、45 地标、飞行手段、地面物理地图新编号、轮船、跳崖、NPC 都不变。
- [ ] 用户实测 TEST-230 飞行若叶镇成功；此版仅修配色，红蓝实际 ROM/MAP 和手机截图仍需验收。优先测城都普通地图／Fly 色彩，再测关都地图显示、Fly 和一次轮船。AI 不编译 ROM。
- [ ] 暂不新增其它 Fly 目标：未激活的城镇不可安全飞入。未来应一次性迁移参考分支 11 个目的地的登记与到访解锁机制，同时新增目标必须检查已激活的 stable ID / Header / Warp，不能每张地图靠临时列表开放，更不能解锁未移植地图。此事项不作为首批 2 地图提交的前置条件。
- [ ] 城都自行车白名单尚未开放，本轮不扩围。暂不涉及野生遭遇、宝可梦、昼夜或剧情。
- 本轮开发补丁增量 TEST-230→231、全量 Git 导出 HEAD `495b7dc86ff6cbed5ed80483d1e8488dcb0e70bf`→231 互斥使用。若用户验收色彩 OK，应开始首批地图正式清理三件套，不再加新功能。

## P3-004 / PAL-5.62.223 / TEST-230 — 城都地图浏览与若叶镇飞行（开发待验）

- [x] 读取旧 NPC-5.62.243 的 Gold 45 个城都地标表与名称，放入扩容 ROMX；普通城都 Town Map 可遍历全部地标，无需将其错误映射成活动地图 ID。
- [x] 保留若叶镇=稳定 local ID 0、29 号道路=稳定 local ID 1 的玩家位置；只给已开放的若叶镇开放 Fly 目标，Fly 选择与物理地图身份分离，使用 Fly-only `$FD`，不采用旧城都地图编号。
- [x] 复用现有 Johto 地图图形、Kanto Fly 用户图标及 Fly 动画交接；关都 Fly 选择逻辑不变。金版其它地点可看地图，但未开放 Fly／Warp。
- [x] 不修改 NPC/剧情、野生遇敌、宝可梦、昼夜及骑行规则；29 号道路的替代 NPC 保持原样，留待后续正式 NPC 批次。
- [ ] 用户须编译正式红蓝和对应 MAP；验证城都地图 45 个地点上下翻页、若叶镇/29 号道路玩家标记、Kanto 地图未改、持有飞行宝可梦且有徽章时从29号道路飞回若叶镇，并确认存读档/渡轮不回归。AI 未编译、未在手机实测。
- [ ] 本版仅开发补丁（增量 TEST-229→230；全量 Git HEAD `495b7dc8`→230），不生成正式清理三件套、不 Commit/Push。

## P3-003 / PAL-5.62.222 / TEST-229 — outdoor NPC sprite reload, first pair (awaiting user Red/Blue build and phone check)

- [x] Adapt reference `FLY-5.62.144` shared Johto outdoor sprite set to *tileset* `JOHTO_PILOT` 28 (current new local map IDs 0 / 1 only); add 11-slot set $0b, no old map ID aliases.
- [x] Remove 3 New Bark diagnostic sprite stand-ins; preserve ferry sailor, its dialog, and all P3-002 warp/ledge/navigation behaviour.
- [ ] Gold New Bark teacher/fisher/rival artwork and events, plus Route 29 real Gold sprites, remain unported; Route 29 characters are RPP stand-ins from reference branch, not Gold original art.
- [ ] User must rebuild official Red/Blue and inspect MAP (Bank $05, ROM0). Test New Bark / Route 29 repeated transitions, NPC animation and ferry, save/Continue, Kanto outside; cycling follow-up requires separate Johto bike whitelist activation (not enabled here). No AI compilation or Git commit.

# PAL-5.62.220 / TEST-227 — P3-001 若叶镇＋29 号道路首批运行候选（待编译／手机验收）

- [x] 本轮从用户新上传的 P2 干净提交 HEAD `495b7dc86ff6cbed5ed80483d1e8488dcb0e70bf` 出发；只开放稳定 local ID 0/1，原 222 个城都编号不变，关都地图常量不改。
- [x] 增加首两图 Header/双向连接、渡轮菜单与显式地区 Warp、野怪安全门禁、音乐/Town Map/Name Sign；解决 Johto Tile 28 的 Warp 索引遗漏，并将拥挤 Bank `$03` 的相关处理一同迁移至 `$41`。
- [ ] **未在本环境链接 ROM 或手机实测**。本轮 MAP 与 ROM0/Bank 空间需用户重新构建确认；P2-005D 历史花屏必须以首次若叶镇实机画面确认。
- [ ] 用户最小测试：红蓝分别从枯叶轮船到若叶镇、若叶镇西↔29 号道路东、回船返回关都、旧档/新档存读、Town Map、边缘树林与碰撞。Wild/NPC/其他路口暂未移植。
- 见 `docs/JOHTO_MIGRATION.md`；开发阶段只交付两种互斥补丁，不生成正式提交日志，不自行 Commit/Push。

---

# PAL-5.62.219 / TEST-226 — 城都 P2-001～P2-006 基础底座清理（待用户构建复核，2026-10-27）

- [x] 已提交基线按导出记录为 `ROM-5.62.211 / TEST-218`、HEAD `7c3040b601a221419a50c9bcf572ab2446b6385c`；当前 Worktree 已累计 P2-001～P2-006，尚无新的 Git 提交证据。
- [x] 保留 222 个固定城都 ID、地区/活动槽位安全解析、地区存档兼容、若叶镇与 29 号道路 Gold 源资源及运行资源、Tileset 加载迁移、候选 Header 与 P2-006 调色板两表补齐/长度断言。
- [x] 最新导出附带 `patches/rppred.map`、`patches/rppblue.map`（TEST-226），均可定位城都候选 Header；两图仍未激活，`NUM_JOHTO_ACTIVE_MAPS == 0`。当前 MAP 的 ROM0 余量均为 753B，Bank $43 余量均为 11690B。此处只表示导出中附带的链接产物，不等于本轮重新编译或实机运行。
- [x] 历史用户实测：P2-003 旧/新档保存重读、P2-005B 关都普通房屋/PC/山洞进出与存读档，按当时反馈记录；P2-005D 临时强行激活+B+SELECT 入口造成花屏，已撤销，没有进入本次正式源码。
- [ ] **尚未验收**：P2-006 对花屏的修复效果、首次真实进入城都、四目标独立 ROM/MAP（导出仅有正式红/蓝 MAP）、ROM 文件容量/头字段及 Link/极端跨图边界。不把“MAP 存在”写成这些场景通过。
- [ ] **用户最小验收**：用清理补丁得到当前 226 状态后，在设备上编译正式 Red/Blue 并检查对应新 MAP 的 ROM0 空间、Bank $41/$42/$43、调色板表/候选 Header；有条件再构建 test-red/test-blue。P2-006 的画面行为在将来安全开放若叶镇后验证，此时不要求测试不可进入的城都地图。
- [ ] **下一阶段**：完成统一地图运行链、若叶镇↔29 号道路双向连接/碰撞/边界/事件及真实 Warp，再登记活动槽位；补齐音乐、Town Map、Wild、NPC 与存档跨地区恢复。底座清理可单独准备一次 Git 提交，但**不是宣称地图移植完成**。
- **本次清理**：模式 B，一笔拟提交；清理只改项目文档，ASM/资源/ROM 内版本保持 `PAL-5.62.219 / TEST-226`，不自行编译、Commit 或 Push。旧版本条目保留作为过程历史，其待验记录以本节最新边界为准。

---

# REG-5.62.215 / TEST-222 — P2-004 Gold 若叶镇／29 号道路源资源预接入（开发待验）

- [x] `all_maps(5).zip` 正式红蓝 MAP：ROM0 `$0338` (824B)；Bank `$41` 地区保存、旧档验证与 Header 解析代码已链接；WRAM 基址没有变动。
- [x] 用户已测试旧档、新档保存后重读均正常；P2-003 的此部分验收通过。四目标 MAP 尚未齐备。
- [x] 从用户 Gold 源码中逐字节导入 New Bark 10×9、Route 29 30×9 原始 .blk 和 Johto 2048B metatiles；在 Bank `$42` 定义仅供后续移植的源记录/东西连接稳定 ID (0/1)。
- [x] 参考分支的 .blk 与 Gold 不完全一致，差异位置见 `docs/JOHTO_MIGRATION.md`；后续逐项合并，不直接照抄旧编号 Header/Warp。
- [ ] 用户编译并提供 P2-004 MAP，检查 Bank `$42` 资源、Bank `$41` 活动数 0、ROM0 824B。此轮无可进入的城都地图，暂不要求在游戏里测试城都场景。
- [ ] P2-005：实现真正的地区地图入口、头/块集/碰撞与连接分派，按安全门禁同时激活若叶镇和 29 号道路，再做用户实机验收。
- **版本**：正式 `REG-5.62.215`、测试 `TEST-222`；本轮仅开发补丁，不提交 Git。

---

# REG-5.62.213 / TEST-220 — P2-002 Header/Bank 安全解析（开发待验）

- [x] `all_maps(2).zip` 正式红蓝 MAP：ROM0 824B；Bank `$41` 登记 256B 稳定 ID 表和 P2-001 安全槽位函数，链接通过。
- [x] Bank `$41` 新增城都地区+稳定 ID → 活动槽位 → Header 指针/Bank 解析接口；统一 3B 描述符和表长断言，未知/未激活目标返回 `$FF`、零指针与零 bank。
- [x] **存档冲突已确认**：参考分支的 `$D7A4–$D7AB` 地区身份占位与主项目的地区图鉴状态冲突；本轮禁止复用这些字节，无 WRAM/SRAM 改动，不挂接旧 Kanto 的 Header/Warp/存读档流程。
- [ ] 用户重新编译正式/测试红蓝构建，并发最新 MAP；本轮还未引入任何活动城都地图，无需做城都行走/存档运行测试。
- [ ] P2-003：安全地区身份存档设计和运行时状态载体（不得与图鉴冲突）；P3 起逐图启用新编号地图。
- **版本**：正式 `REG-5.62.213`，测试 `TEST-220`；仅开发补丁，不准备提交日志或清理三件套。

---

# REG-5.62.212 / TEST-219 — P2-001 城都稳定编号（开发待验）

- [x] 从 P1 清理后源码出发，移植并锁定城都 0–221 共 222 个稳定 local ID；保留关都旧 `mapconst` 不变。
- [x] Bank `$41` 增加 256B 稳定 ID→活动槽位表及安全查表入口；活动地图为 **0**，所有 ID fail closed，不创建旧城都 mapconst/别名，不开放新 Warp。
- [x] 无新 WRAM／存档分配，不修改原有关都运行链；源码新增独立文档 `docs/JOHTO_MIGRATION.md`。
- [ ] 四目标 ROM/MAP 和实际运行回归需用户在本地验证；静态检查不能替代链接或游戏内验收。
- [ ] P2-002：地区运行身份及安全 Header/Bank 查表，确认 RAM 生命周期和存档策略；P3 才逐段接地图运行链。
- **当前版本**：正式 `REG-5.62.212`，测试 `TEST-219`；未完成验收前不准备 Git 提交日志。

---

# ROM-5.62.211 / TEST-218 — 城都移植 P1：2MB 与 ROM0 迁表（核心验收收口）

- [x] **ROM 容量**：`main.asm` 增加 Bank `$7F:$7FFF` 锚点，保留原 MBC3、SRAM、Makefile 与地图/战斗运行机制；扩展 Bank `$40` 起预留给后续地区移植。
- [x] **ROM0 地图表搬迁**：将 248 项关都 Header 指针表迁入 Bank `$40`，通过 `E=wCurMap` 跨 Bank 查表、返回 `HL`；不改原地图编号、Header 内容、Warp 或存档结构。
- [x] **正式红蓝 MAP**：`patches/rppred.map`、`patches/rppblue.map` 均显示 ROM0 空闲 `$0338`（824B），相比原 319B 净增 505B；Bank `$40` 表 `$4000–$41EF`，查表例程 `$41F0–$41FB`，Bank `$7F` 容量锚点存在。ROM0 ≥800B 的首阶段目标达成。
- [x] **运行回归已报告范围**：宝可梦中心、山洞、普通房屋进出及存读档未发现问题；这些结果不等于 Fly、地图连接或所有游戏场景已验收。
- [x] **静态回归**：地图表 248 项原数据逐字节不变，调用约定和唯一 INCLUDE 已复核；增量、全量补丁做正反向及文件权限校验。
- [ ] **未覆盖的验收**：Fly、跨地图边界、道馆/港口、独立测试 Red/Blue MAP，四 ROM 的真实文件长度与头部容量码尚无完整核对材料；后续按需补测。`buildRB/pokered.map` 与 `buildRB/pokeblue.map` 不作为 P1 合并后的 MAP 验收依据。
- [ ] **P2 约束**：当前正式红蓝 MAP 显示 WRAM0 剩余 0B、WRAMX #1 剩余 1B；城都新编号/活动槽位需要 RAM 生命周期与空间方案，不能直接追加常驻变量。
- **补丁边界**：清理增量以已应用 `P1-001` 的文件状态为前置；累计全量以 `TEST-217.zip` 干净导出 HEAD `486c89c4a032473306267e95d5865149fc0b12a6` 为起点；两份互斥，只用其一。
- **游戏版本**：正式 `ROM-5.62.211`，测试 `TEST-218`。本次清理不改变 ASM、地图数据或 ROM 内的版本文本，不由 AI 执行 ROM 编译或 Git Commit/Push。

---

# TRF-5.62.210 / TEST-217 — DOC-218 验收清理记录（2026-10-25）

- [x] **正式功能**：成功 Transform 清除**施术者自己的** `wPlayerDisabledMove`／`wPlayerDisabledMoveNumber` 或对应敌方两字段；失败不清。清理是成功瞬间一次性发生，后来真正的 Disable 可重新施加；无需修改原有 Disable、Struggle 或 AI 算法。自动 Imposter 通过相同复制内核，正常换入路径通常已先清除旧状态。
- [x] **TEST-216 录像主路径**：用户 `TEST-216.mp4` 中 16 玩家成功清除旧 Disable 且后续新状态生效，17 敌方成功后续 Tackle，18 同种变身失败仍保留旧禁用。结果按画面可见内容标记为主路径符合，不宣称内部所有临时字段均逐帧观测。
- [x] **TEST-217 夹具**：16/17 的新判定要求 `w*DisabledMove` 与 `w*DisabledMoveNumber` **同时为零**，否则不把旧状态残留当作通过；旧 18 对照仍保留。视频未针对新注入反例做额外运行，不将静态防假阳性检查冒充实机故障注入验证。
- [x] **TEST-217 录像**：用户 `TEST217.mp4` 已观察 19 玩家唯一第一槽招式被禁用后原生使用 Struggle，20 敌方同类情况原生 Struggle，均未卡死；21 敌方 Mew 先 Transform 续用 Tackle，随后玩家**真正使用 Disable**，显示 `Enemy Mew's Disable was disabled!`。该项证实可重新施加 Disable，但**禁用的是 Disable，不是 Tackle**，不能写成 Tackle 被禁用回归已过。
- [x] **验收去重**：此前 TEST-215 的 B 键操作已用户验过，TEST-214 的 01/02/06/10 主路径已有对应录屏；本轮不重复要求 01–18 全量复测，不将 05/09 不成立的前置条件写成通过。
- [ ] **保留而不臆测已过**：正式与测试 Red/Blue 本地编译和 MAP/Bank、联机双端同步、动画开关及极端异常退出；TEST-214 的 05/09 野生敌方 PP=0 非空槽选招不稳定，07/14 同类潜在风险，仍未修。
- [ ] **非正常排列边界**：敌方第一槽为空、唯一非空后槽又被禁用时旧 AI 随机重选可能循环；19/20 测的是正常第一槽单招，不能替代异常排列验证。无自然可达证据，本轮不改引擎。
- **真实提交基线**：用户上传干净 `TEST-215.zip` 的 HEAD `92ac347531c3fe2f72597a60d91d24b7dd2e9aa2`（分支 `常规功能备份`）。已提交的 TRF-209/TEST-215 不再写入这次拟提交日志。正式版本 `TRF-5.62.210`，测试版本 `TEST-217`，DOC-218 仅记录清理、不升 ROM 标签。
- **交付与提交**：本次为清理三件套；将新正式功能和独立测试夹具分为两笔拟提交日志。用户自行在本地验证、Commit/Push；助手没有编译 ROM 或执行提交。

---

# TEST-217 — Disable 双字段检查 + 单招 Struggle 兜底 + 真实 Disable（开发候选）

- [x] 从 `TEST-215.zip` / HEAD `92ac347531c3fe2f72597a60d91d24b7dd2e9aa2` 和用户提供 TEST-216 增量补丁重建基线。
- [x] 16/17 改为 **`w*DisabledMove` 和 `w*DisabledMoveNumber` 都为 0** 才判成功并注入新的槽 1 禁用；部分清除时测试专用分支制造可观察的槽 2 失败，不污染正式 ROM。
- [x] 新增 19 玩家仅一招被禁用 → 原生 Struggle；20 敌方仅一招被禁用 → 原生 Struggle；21 敌方先变身续招，玩家之后真实使用 Disable。
- [ ] 由用户编译检查测试/正式 Red、Blue ROM 和 MAP；仅补测 19–21，不重复录制已验收的 16–18。
- [ ] 原生 Disable 命中率／槽位随机不固定；21 未命中时重试，不把一次未命中判成 BUG。
- [ ] **风险备忘：** 敌方“第一槽为空而其他唯一槽被禁用”的畸形数据可能触发旧 `SelectEnemyMove` 不停随机，属于非正常压紧招式列表的旧引擎边界；本轮不改正式引擎，若未来可达需单独定点审查。
- [ ] TEST-214 的 05/09 敌方 0 PP 招式仍可能被使用，07/14 同类问题仍在，本轮不混入新功能修复。
- **版本：** 正式 `TRF-5.62.210`（指令不变）；测试 `TEST-217`。本轮仅开发补丁，未 Commit/Push。

---

# TRF-5.62.210 / TEST-216 — 成功 Transform 清理旧 Disable（开发候选，待用户验收）

- [x] 成功 Transform 后清除施术者自己的 `w*DisabledMove` 与 `w*DisabledMoveNumber`；目标侧状态不变。失败路径不触碰 Disable；新 Disable 仍按原规则生效。
- [x] 新增双向测试场景 16 `P-DIS-CLEAR`、17 `E-DIS-CLEAR`，以及失败保留对照 18 `P-DIS-FAIL`。夹具直接注入槽位状态，避开 Disable 招式的随机选槽和命中率；仅在 `BATTLE_TEST_BUILD`。
- [ ] 用户运行 TEST-216 的 16、17、18；重点确认玩家复制招式菜单槽位和敌方下一回合实际选招与文档预期一致。
- [ ] 正式/测试 Red/Blue 构建、MAP/Bank、Link 双端仍未由本环境验证；AI 不编译／链接 ROM，不执行 Git Commit/Push。
- **基线：** 用户本轮上传的 `TEST-215.zip` 导出 HEAD `92ac347531c3fe2f72597a60d91d24b7dd2e9aa2`；目标正式版本 `TRF-5.62.210`，测试版本 `TEST-216`。开发阶段只交付增量与 HEAD 全量补丁，两者二选一。

## TRF-5.62.209 / TEST-215 — 手动 Transform 续招验收收口（2026-10-25）

- [x] 调用现有四招战斗选招菜单的专用 type 3，保留上下移动、A 确认、PP/Disable 过滤，只有本菜单的 B 无效；不改变 Mimic、普通战斗菜单及自动 Imposter。
- [x] 更新测试版 `TEST-215` 与专项说明；正式可见版本更新为 `TRF-5.62.209`。
- [x] 用户 TEST-215 定点反馈：成功手动 Transform 后第二次菜单按 B 无效，普通选招菜单 B 仍正常响应。
- [ ] 正式/测试 Red/Blue 构建与新 Bank/MAP、Link 双端、Disable 槽位延续极端路径仍缺专项证据。
- [ ] 独立问题：TEST-214 的 05/09 以及 07/14 零 PP 野生敌方随机选择问题本轮**未修**，不可视为已验收。

## TEST-212 — Transform 双向场景重排（本轮重建候选，待用户验收）

- [x] **按新交接规格重建源码候选**：从用户提供的 TEST-211 实际工作区重新配置十五项：先/后手玩家与敌方、双方失败、Fly/Dig、双向蓄力/KO/EXT、PP/RESTORE、同回合双向换入；测试版标识 `TEST-212`，正式 `TRF-5.62.208` 不变。旧未交付的九文件草稿并非本轮源码来源。
- [x] **测试代码条件隔离**：测试固定敌方续招槽只在 `BATTLE_TEST_BUILD`，第 15 项敌方换人仅在 TrainerAI 行动槽执行并返回 Carry；第 13 项在回合边界准备玩家侧 EXT 身份。未修改 `engine/battle/core.asm` 与正式 Imposter 入口。
- [ ] **本地用户构建/验收**：`red`/`blue`/`test-red`/`test-blue` 四目标、MAP/Bank，十五项场景（尤其后手、半无敌、蓄力、EXT、双换人），异常战斗退出及 Link 两端同步均待验证；不得把静态审查当作通过。
- [ ] **正式收口**：只有用户明确确认功能和测试 ROM 后才准备提交／清理资料；保留准确 `eae3e430690fcc798083887b09d44e891717cead` HEAD 基线。

## TEST-211 — 复用历史测试场景，专项验证手动 Transform（待用户验收）

- [x] **已改测试夹具、未动正式战斗**：把原 IMP 场景 $40..$4E 改成 10 项手动 Transform + 5 项自动变身回归，`IMPOSTER TEST` 改名 `TRANSFORM TEST`，测试版升 `TEST-211`，正式仍 `TRF-5.62.208`。Substitute 3 项、两级菜单／PAGE 默认光标／B 逐级返回与 BG 恢复不变。
- [x] **自动准备动作**：玩家使用非 Ditto 梦幻手动 Transform，敌方可固定只使用 Transform/Fly/Dig；另有四招、Power Whip 身份位、充能招式、1HP KO、原 PP/离场恢复，以及双方同种失败。15、13 等老夹具位置已按本轮目的替换或合并，旧场景不视为永久冻结。
- [ ] **待用户最小验收**：优先 01 玩家同回合、02 敌方同回合、03 半无敌失败、06 EXT、07 两回合招式、08 KO、11 自动 Imposter 不追加攻击；若异常再测相邻边界。Red/Blue 链接/MAP 与联机仍待本地专项验证；AI 不编译 ROM/Commit/Push。
- **精确基线**：已提交 `TEST-209` / HEAD `eae3e430690fcc798083887b09d44e891717cead`，当前上轮功能补丁 `TRF-5.62.208 / TEST-210` 尚未由用户报告 Git 提交。本轮增量以 **已应用 208/210 的源码状态** 为前置，全量从本次用户提供的 **TEST-209 HEAD** 累计 208 功能及 211 场景调整；两份二选一。

## TEST-209 / T15 — 变身者测试 UI 状态恢复（待设备验收）

- [x] **T14 审查 FINDING-01 的源码修复**：`TestSuite_ChooseGroup` 保存原 `H_AUTOBGTRANSFERENABLED`，在统一的“取消/确定叶子场景”退出路径恢复地图、等待一帧完成 BG 传输，再恢复原值；原有 `wd730`、`hFlags_0xFFF6` 和选/取消 Carry 语义继续成对维护。
- [x] **风险调查，无证据不修改核心**：普通 `MoveAnimation` 结束时自行清除 `wMoveAnimScriptLoaded`；每次玩家真实登场都会先清除 `wImposterEntryFlags`，双倒对方就位后才消费挂起标记。没有把静态潜在风险写成实机故障，联机与异常退出仍待专项验证。
- [x] **菜单和场景范围**：TEST `TEST-208 -> TEST-209`；正式仍为 `IMP-5.62.207`。旧 3 + 15 个场景、两类菜单、PAGE 和返回路径全部保留，不修改战斗算法/Party/SRAM/WRAM 布局。细节见 `docs/IMPOSTER_TEST_REVIEW_T15.md`。
- [ ] **最小用户验收**：确认 Pokey 直接进入两分类、子菜单与顶层 B 逐级退出、PAGE 翻页与取消时地图显示正常、确定场景照常开始；若有调试器，再测 BG 原值 0/1 恢复。需要本地 ROM 构建与 MAP 验证，AI 没有执行编译/实机测试/Commit/Push。

## IMP-5.62.206 — 百变怪「变身者」自动入场（功能候选，待手机实测）

- [ ] **首发双向**：野生／训练师百变怪和玩家首发百变怪在双方有效目标上场后自动尝试 Transform；成功后首回合可正常选复制招式，不消耗 Transform PP。
- [ ] **双方换人／昏厥补位**：玩家主动换入仍消耗换人行动，变身本身不增加行动；敌方 AI／训练师换入也触发；双方同时昏厥时玩家百变怪等待新对手登场再尝试一次，普通对手单独换人不让己方百变怪重新变身。
- [ ] **失败与恢复**：沿用手动 Transform 的己方已变身、同物种同形态、目标 Fly/Dig 等检查；失败静默且原 Transform 可继续手动选择；退场重进重新触发。不会为自动版引入后世代 Substitute/Illusion 的额外判定。
- [ ] **实现边界**：`TransformEffect_` 复制内核移动到浮动 ROMX，两个低频战斗例程移出饱和的 Bank `$0F`，同一份复制逻辑保留地区形态／EXT 身份。仅使用原 WRAMX 预留临时字节；不修改 Party/SRAM 或新增整套特性系统。
- [ ] **工程验收**：此阶段只完成静态代码和补丁检查；由用户编译链接 Red/Blue、测试版（如需）、查看新 MAP 并做最小运行验证。联机双机同步／敌我替身特殊效果须单独专项检查。基线为干净 HEAD `54b4eb5f00d83eca8ea518b8d8b2ea93320fbc7b` / `TEXT-5.62.205`；未执行 Git Commit/Push。

## BATTLE-5.62.204 — 可选独立测试 ROM 收口（拟提交）

- [x] **正式／测试构建隔离**：默认 `make red/blue` 不编入测试 Hook/NPC/WRAM 测试别名，`make test-red/test-blue` 使用独立对象和输出；正式战斗算法未新增规则，参考 `docs/BATTLE_TEST_BUILD.md`。
- [x] **地图功能不覆盖**：玉虹大厦原老太太、三位导师保持正式对话，Pokey 仅出现在测试 ROM；其 **`($00,$0A)`** 为用户自行调整的最终位置，不能恢复旧候选坐标。Route 7 和正常存档布局未改。
- [x] **版本与文档**：正式 `BATTLE-5.62.204`、测试 `B-5.62.204-T09`，移除已经失效的逐窗口旧菜单操作说明，保留长期防回归约束。
- [x] **用户旧版反馈**：T07 的原生三选一 A/B 与文本退出已被用户确认正常；此后独立 NPC 与 Pokey 位置由用户在测试工作区运行和调整，不把它写成 204 两种 ROM 已全面验收。
- [ ] **本地最小验收**：由用户在清理源码上完成 Red/Blue 正式构建及至少需要的测试构建，检查链接/MAP；正式版无 Pokey、老太太正常，测试版 Pokey 位置正确、A/B 可退出/启动，测试 ROM 使用独立 SAV。此前已验证的三组战斗不再重跑。
- **Git 基线**：已确认提交 `BATTLE-5.62.203` / `71d78a1a4a80949e4ec903212991a4726ed24f9c`；目标正式版 `BATTLE-5.62.204`，用户自行提交。

## BATTLE-5.62.203 — 已提交的历史战斗修复与验收范围

- [x] **正式源码**：玩家／敌方混乱自伤改为自身真实 HP 扣血，40 威力自身攻防不变；两侧进入 `.realHP` 前重建 `HL=wDamage+1`，避免旧版零伤害/异常秒杀。
- [x] **跳踢反伤**：Jump Kick 与 Hi Jump Kick 落空沿浮动 ROMX Helper 走行动者本人 HP，不再误扣目标替身；恢复远调用后的伤害指针。
- [x] **多段替身文字**：共享 `AttackSubstitute` 只在实际末击或即将破裂时显示承伤；破裂先承伤后提示；玩家与敌方的 Spike Cannon 第二击破裂镜像、Double Kick/Twineedle 双向效果组合已有本轮录像。
- [x] **证据整理**：早期录像交接记录中的两侧有/无替身混乱自伤及先/后手濒死、Tackle 破替身、首击破裂；本轮视频中双向跳踢与多段攻击实际三击。`211T.mp4` 曾出现 15 击，为测试夹具跨 Bank 返回错误，后续录像已观察到 3 击；正式版删除整个夹具。详细受测条件、可达执行路径、限制与静态复核见 `docs/BATTLE_203_FINAL_REVIEW.md`。
- [x] **测试源码清理**：恢复玉虹大厦 NPC/导师/告示牌、Route 7 Normal/Hard 原始野生表、`InitWildBattle` 地区形态清理调用；删除全部夹具 Hook、脚本、临时 WRAM 别名和测试文档；保留正式伤害及多段文字功能，版本号最终为 `BATTLE-5.62.203`。
- [ ] **提交前仅剩工程验证**：用户在清理后的最终源码上编译/链接 Normal 与 Hard、查看新 MAP，简短确认普通 NPC/7 号道路流程恢复。不要重测已有充分证据的对战。没有本轮 AI 编译 ROM 或 Git Commit/Push。
- [ ] **非阻塞、未穷举**：自然混乱解除/有后备换人、全部随机击次与极端高伤边界等未逐项录像，不写成全面通过，也不为此追加本轮测试。
- **准确基线**：已提交 `BATTLE-5.62.202` / HEAD `3595661a0c6857a583e74738293156f12cfac25f` → 已提交 `BATTLE-5.62.203`（其后导出记录 HEAD `71d78a1a…`）；当时中间开发候选不是新的 Git 提交。

## BATTLE-5.62.202 — Dynamic 下限、混乱自伤、伤害除数与 Counter 幽灵免疫（正式清理，待用户提交）

- [x] **Spark 最低能力边界**：烧伤状态下的 Dynamic 分类重算同样遵守能力值最低为 1；用户确认已成功降攻 6 次，最后显示不能再降低，Spark 仍显示 Physical。
- [x] **混乱自伤**：统一使用自方 Attack 对自方 Defense、40 威力、无属性、不能会心；不再依赖当前选择的招式分类。用户视频中 Spark 与 Tackle 两种选择各扣 16 HP。
- [x] **极低防御／特殊除数保护**：公共伤害计算在能力缩放（以及 Explosion 防御折半）后将除数下限保护为 1，避免缩放成 0 时除零卡死。205T 测试反馈物理与特殊两个入口均未见死机。
- [x] **Counter 对幽灵免疫**：Counter 命中幽灵目标时走项目的属性无效提示，不造成 HP 伤害。TEST 04 视频中 Snorlax 使用 Counter 后显示 `It doesn't affect Gastly!`，Gastly HP 保持 999/999。
- [x] **本轮定性回归**：TEST 03 固定伤害与 Counter、TEST 05 Mirror Move 派生 Counter 未报告新异常；不要求重新测试替身、多段、换人、真实未命中，也不要求精确核算敌方 HP。
- [x] **正式测试设施清理**：恢复玉虹大厦 1F 原 NPC 对话／三位招式导师，恢复 Route 7 原始 Normal／Hard 野生遭遇表；移除五个测试入口、测试短标签、Route 7 临时敌人配置、`InitWildBattle` 临时远调用及 WRAM 测试别名，并删除临时测试指南。保留正式战斗功能。
- [ ] **仍由项目所有者完成**：本环境不编译／链接 ROM，不生成新的 MAP，不执行 Git Commit／Push。需在清理后的正式源码本地构建 Normal／Hard 并查看新 MAP；本轮视频已确认 TEST 04 运行表现。
- **拟提交跨度**：已提交 `BATTLE-5.62.201` / HEAD `eba1a803a7791a74bd2706982345d2894e3f93e2` → 正式 `BATTLE-5.62.202`。清理后游戏版本字符串为 `BATTLE-5.62.202`；本环境未执行 Git Commit／Push。

## BATTLE-5.62.201 — 能力等级与 Counter 提示（历史版本记录）

- [x] **能力等级与数值分开限制**：能力阶段在 -6～+6 内正常增减；数值即使已达到 999／1，也不阻止合法的阶段变化；重算后能力值限于 1～999。影响普通技能和 Dynamic 公共战斗属性。
- [x] **Counter 失败文字**：没有有效物理本体受击时显示 `But it failed!`；通过资格检查却未命中时仍显示 `Attack missed!`。保留 -5 优先级、命中／闪避和最后一笔真实 HP 伤害×2 的原规则。
- [x] **用户本轮三项回归**：01 入场防御预置 +6／999，敌人瞪眼降一级、我方变硬成功恢复一级，玩家反馈符合预期；02 对特殊 Ember 使用 Counter 显示正确失败文字；03 Attack=Special=200 时 Spark 判物理且敌方 Counter 成功。01 没有在画面单独显示数值 999，限幅结论依赖源码静态检查。
- [x] **201T 临时设施清除**：恢复玉虹大厦告示牌、Route 7 原野怪、`InitWildBattle` 测试远调用、临时 WRAM 别名和测试文本，删除 201T 专用说明。测试前的 SAV 必须另行恢复，源代码清理不会还原存档。
- [ ] **未额外验证**：Normal／Hard 新 ROM 编译与链接、新 MAP、极端能力值精确数值及更多派生／对战边界。未发现需为本次收口增加常规场景的证据；仅在遇到具体异常时另开测试。
- **拟提交跨度**：用户最新确认已提交 `BATTLE-5.62.200`，导出 HEAD `8030b0f2f162eeb9c2a39e8ca5e7205eacaf8ff9` → 清理后的 `BATTLE-5.62.201`。本环境不编译 ROM、不执行 Commit／Push。

## BATTLE-5.62.200 — Dynamic／Counter／状态重算正式清理（准备用户 Git 提交）

- [x] **规则冻结**：Spark 在 MoveDex 固定 `DYNAMIC`；当前阶段能力修正后 **Attack >= Special 归 Physical（相等也物理）**，Attack < Special 归 Special；烧伤不影响判类，实际物理伤害仍受烧伤。Fight 只预览，出招时重新判定。其他固定类别招式不变。
- [x] **公共 Counter 修复保留**：当前回合双方真实本体 HP 受击记录；只认对方有基础威力、实际 Physical 的直接伤害，反击最近一笔实际扣血×2。多段按最后一次真实命中而非总和；仍有命中／闪避判定；不显示假会心。
- [x] **公共状态修复保留**：攻击／速度确实重算时才对应重新施加烧伤／麻痹折半；非相关能力变化不重复惩罚。
- [x] **临时场景源码剥离**：撤销玉虹大厦、7 号道路、200T 战斗 hook、临时 WRAM 别名和测试信息，保留 `BATTLE-5.62.200` 游戏版本及真正的战斗修复。
- [x] **用户受测范围**：01～08、10～17 主路径的玩家反馈总体符合预期；06／14 原先秒杀及 07～09 FIGHT 死机在修订版反馈中不再报告。多段 Counter 精确 HP 值未得到数值证据；相等归物理的 200T-004 TEST 09 未收到独立重测确认。
- [ ] **第二轮专项**：平局实际执行与 Counter；999 极值；多段 HP 精测；替身／换人／跨回合；敌方对称；Counter 真实未命中；派生招式与扩展身份；烧伤多槽菜单；Normal／Hard ROM 链接和 MAP。详见 `docs/BATTLE_200_FINAL_RULES_AND_ROUND2.md`。第二轮尚未开始，不把测试计划写成已修复。
- [ ] **需要用户先决定的体验规则**：不满足 Counter 条件时是否改为 `But it failed!`、固定伤害是否可反击；200 保留当前行为。
- **提交基线**：用户导出干净 `MOVE-5.62.199` 已提交 HEAD `66c9b058aa4558ec9d0712cd7349ee877f8996f0` → 此次正式清理后的 200；助手未编译 ROM、未 Commit／Push。提交日志跨度为 **199 → 200**。

## MOVE-5.62.199 — Dynamic 类别与 Spark（准备正式提交）

- [x] Spark 固定元数据为 Dynamic；MoveDex 使用原有字模／黑底的四图块标签；选招菜单预测显示完整 Physical 或 Special。
- [x] 用户反馈：199C 标签样式满意，第二槽 Spark 可以选中，未再观察到上下切换花屏；攻击高于 Special 时显示物理，攻击阶段降到低于 Special 后显示特殊。
- [x] 每次实际执行 Spark 时重新比较当前阶段修正后的 Attack／Special；攻击大于或等于 Special 选物理，仅低于 Special 选特殊（平局物理规则于 200T-004 修正）。烧伤不影响分类；烧伤重算攻击按 999 封顶。
- [x] 保留 Spark 65 威力／100 命中／20 PP、麻痹追加效果和原动画；没有加入 Counter 专属缓存、ROM0 桥接、WRAM 状态或 T1/T2 测试数据。
- [ ] 未单独实测：选择后到执行前能力变化、双方特殊边界、烧伤 999 极端值、派生出招／会心及双 ROM 新 MAP；Counter 与 Dynamic 的配合单列以后版本。
- **提交基线**：已提交 198（用户确认）；本环境可重建正式 198 源码，但没有提交后的新 HEAD；本次拟提交范围为 198 → 199，不等于已执行 Git Commit。

## ANIM-5.62.198 — Power Gem 八石头动画（正式验收收口）

- [x] 采用 PC 的八颗岩石出生、上升、悬停与依次斜飞时序；图形全部复用本项目 Rock Throw／Earth Power 16×16 石头，不导入 PC 宝石图。
- [x] 己方使用保持连续向右上飞行（每帧 X+8／Y-4）；敌方使用恢复较高的石头升起位置（X'=180-X／Y'=Y-40），随后连续向左下发射。
- [x] 用户提供 198A／198B／198C 录像并确认 198C 视觉效果满意，可正式定稿；验收范围是录像中的双方向演出，不代表逐像素复刻 PC。
- [ ] Red/Hard 两种 ROM 独立链接、新 MAP、密集 OAM 同扫描线和复杂派生／后续动画状态恢复仍未逐项验证。
- **基线**：分支 `常规功能备份`，干净 197 HEAD `b795cba9fb756fb6449244201a8718192074453f`；正式收口为 198，不代表 AI 已执行 Git Commit／Push。

## ANIM-5.62.197 — EXT02 嬉闹双独立追加效果（正式收口）

- [x] 成功命中后分别以 26/256（约 10.16%）判定目标攻击下降 1 级与混乱，两者互不排斥，可同次触发。使用现有能力／混乱系统，限定活动 EXT02。
- [x] 保留 196 慢速动画及原命中反馈，不使普通 Karate Chop 或其他使用攻击下降效果的招式获得额外混乱。
- [x] 用户实机确认两种追加效果均能单独触发，也能同时触发；自然概率较低，未做正式统计。
- [ ] 双 ROM 独立链接／新 MAP、替身破裂、免疫、能力下限／已混乱、Mirror Move 等边界未逐项专项验证。
- **拟提交基线**：先提交正式 196，再单独提交 197；旧 195 HEAD 为核实来源，不能预设 196 已产生 Git SHA。

## ANIM-5.62.196 — EXT02 嬉闹慢速动画（正式收口）

- [x] 嬉闹主体沿用 Gunk Shot 的 3/4 逻辑帧推进：73 逻辑帧映射至 98 VBlank，粒子轨迹插值，音效仅按逻辑事件播放一次；开场突进与返回不变。
- [x] 保留 194C 星星、爱心、HIT、OAM 次序、横震和 195 原音效，不恢复 194D 额外命中反馈；不修改 Gunk Shot。
- [x] 用户提供 195A／196A 双方向录像用于对照，196A 的慢速动画已进入后续 196B 实机测试；无新的异常反馈。
- [ ] Red/Hard 独立链接、新 MAP、极端 OAM/同扫描线与复杂派生使用仍未逐项核实。
- **拟提交基线**：已导出干净 HEAD `550e6cd5`（195）；196 与后续双追加效果分开提交，AI 未执行 Git 操作。

## ANIM-5.62.195 — EXT02 嬉闹复用 Polished Crystal 对应音效（正式收口）

- [x] **原音效资料复用**：`crysaudio/sfx.asm` 已有 `Sfx_ThrowBall`、`Sfx_BoneClub`、`Sfx_Doubleslap`，此次只新增 `constants/music_constants.asm` 可播放 GSSFX 编号和 `crysaudio/rbsfx.asm` 指针，不重复制作音轨。两表条目必须保持相同顺序。
- [x] **仅作用于嬉闹 EXT02**：共享快速突进的开场音由 Menu 换为 Throw Ball 时检查活动扩展身份；其他使用 Quick Attack 突进的招式保持原音。嬉闹两轮连击在相对帧 `0/9/18/24` 与 `30/39/48/54` 使用 Bone Club、Double Slap、Sludge Bomb、Karate Chop。194 的星星、爱心、HIT、OAM、横震、伤害、PP 以及学招机制不变。
- [x] **用户录屏范围**：已提供《195A嬉闹.mp4》与《PC版嬉闹.mp4》并进行了视频／音轨对照，说明 195A 在受测游戏中能正常播放对应流程；用户此轮要求单独收口。**不宣称** PC 原版立体声声像及逐声道混音已经等价，也不宣称全平台、Red/Hard 双 ROM 或更多派生路径完成专项验收。
- [x] **最终定稿**：开发版本 `ANIM-5.62.195A` 去掉字母，正式版本为 `ANIM-5.62.195`。本次收口只整理版本文本、文档与源码注释，不改变已经录像确认能执行的 195A 音效调用指令。没有新增／遗留临时授招或测试入口。
- [ ] **记录但不阻断本轮**：PC `anim_sound`／`PlayStereoSFX` 含声像控制，而此处仍为 Red++ `PlaySound`；录像中的双声道一致不能单独判定全局引擎没有立体声。开场听感略快不等于 60 帧主连击事件表需要修改；如以后专项调音，另起版本。链接器对新增 9 字节音效指针的实际 Bank 布局与新 MAP 尚未由本环境独立核验。
- **正式 Git 基线**：最新 RPP 导出记录为分支 `常规功能备份`、干净 HEAD `73aad942ddf339a9b7739edd2c15b4bb8110fd13`（`ANIM-5.62.194`）。本轮三件套为 194→195 的拟提交内容；不代表已经 Git Commit 或 Push。

## ANIM-5.62.194 — EXT02 嬉闹专属战斗动画（正式收口）

- [x] **EXT 身份专用动画**：EXT02 Play Rough 根据当次活动扩展序号走 `PlayRoughExtAnim`；普通同低字节 Karate Chop 保持原动画。复用现有 Quick Attack 突进／返回、FrameBlock/OAM、跨 Bank 入口及 Cross Chop 横震机制，不改招式威力、PP 或永久四槽。
- [x] **画面组成**：沿用 Polished Crystal 的星星、爱心、HIT 图块及两轮连击事件表，星星／爱心连续飞散、HIT 按 6 帧生命周期出现；194C 以新生粒子 → HIT → 旧粒子的顺序显示，保留已验收的动画时序与图形。
- [x] **本轮游戏反馈**：用户提供 194、194A、194B、194C 对照录像，并表示 194C 效果已经足够接近参考版本，不要求逐帧一致；撤销 194D 命中后横震更改，以 194C 作为最终版本。受测画面未发现需继续调整的明显问题；不扩大为所有硬件、全部画面限制与所有派生路径均通过。
- [x] **正式测试来源清理**：移除 `data/evos_moves.asm` 小拉达 6 级 EXT02 和 7 级 Pound 两条临时学招；正式版仍不配置普通物种的 EXT 升级来源。保留 194C 的现有动画文件、入口、素材与版本文本；不纳入 194D 的命中反馈修改。
- [ ] **以后按需回归**：双 ROM 独立链接与新 MAP、极端 OAM 同扫描线拥挤、复杂派生嵌套等没有因为本次视觉验收被全面验证；不作为此动画收口阻断项。
- **当前提交基线**：RPP 导出 `常规功能备份` HEAD `103679501f794b420b7b3ad3ccd3ed355ef230db`（`MOVE-5.62.193`），收口目标 `ANIM-5.62.194`；导出资料不含 `.git`，不得误认为已执行手机侧提交或远端推送。

## MOVE-5.62.193 — 普通物种 EXT 等级学习／回忆来源（已提交基线）

- [x] **正式接口**：`data/evos_moves.asm` 原普通物种表内可写 `level_ext_move 等级,EXT_MOVE_*`，宏登记独立 `(species,level,ordinal)`，不改 packed 普通表读取格式；升级走 `TryLearnPartyLevelMove`，回忆师按完整身份加入／过滤 EXT 候选。保留四槽、32 行回忆预算与 Party/PC/SRAM 布局。正式版仍未给任何物种分配 EXT 升级招式。
- [x] **编译报错收口**：用户首轮编译遇到 `Section already defined`；后续修复将多次展开宏和源码读取例程统一为 `SECTION FRAGMENT "Extended Level-Up Lookup", ROMX`，并调整两处潜在跨距跳转。用户其后已在游戏内使用该功能；没有收集独立 Red/Hard 双模式完整链接日志和新 MAP。
- [x] **用户游戏内反馈（最小验收完成）**：EXT01 升级学会、遗忘、回忆、战斗释放均正常；同批测试的普通 Pound 和其他原技能也能学习、正常使用。未反馈异常。对“同低字节”仅认定这批实际学招和释放场景，不扩大解释为所有混排、满槽替换／取消或来源均已测试。
- [x] **测试配置撤销**：用户明确说明已撤销 193T，当前只保留正式功能；源码重建的收口目标未包含小拉达 6 级 EXT01、7 级 Pound 和 `193T` 版本文字。测试存档是否恢复、测试补丁撤销后正式 ROM 是否重新构建未作独立确认。
- [ ] **以后按需做，不阻断提交**：实际给普通物种安排 EXT 学习等级；其他高等级初始招式、地区形态专属等级表、培育屋／敌方来源；满槽取消和全部四槽排列；Red／Hard 独立构建、MAP 链接空间以及更多物种组合。别把功能接口完成误写成所有来源正式投放。
- **提交记录更新**：后续 RPP 项目 ZIP 已记录 `MOVE-5.62.193` 提交 HEAD `103679501f794b420b7b3ad3ccd3ed355ef230db`（分支 `常规功能备份`）；该导出不包含 `.git`，不能据此声称远端已 Push。

## MOVE-5.62.192 — 训练师 AI 扩展候选基础正确性（本轮收口；用户自行提交）

- [x] 正式保留候选四槽 EXT 标记识别，以及 `Moves`／`ExtendedMoves` 六字节数据读取；按真实候选槽评估威力、属性和效果，普通招式专属偏好不误套到 EXT。
- [x] 修复两项静态确认的基础错误：`IsEnemyAIExtendedCandidate` 恢复输入 A 中的招式编号、使用 Carry 传回身份结果；`AIMoveChoiceModification3` 中性倍率判断采用十进制 `10`（`$0a`），不再误写 `$10`。`wTypeEffectiveness`／`wd11e` 只是同址别名，不当作第三个 Bug。
- [x] Hard 模式用户测试：8 号道路 Markus 第一只 EXT02／普通 Karate Chop 对照已测；第二只是三合一磁怪（Magneton），多次选用草系 EXT01 Power Whip，少量回合出现换人；用户后续反馈整体未见明显异常。仅认定**基础读取和受测战斗路径可用**，不宣称 AI 所有评分或策略完全正确。
- [x] **192T 已在本轮拟提交源码状态清理**：移除 `TrainerNativeExtendedMoveSources` 的两条 Markus 测试来源，撤销 Route 8 的临时复战脚本。野生／训练师两张正式扩展来源表均仅有 `$ff`；不将测试档、临时学习来源带入正式版本。使用清理增量后请单独恢复测试前 SAV，并重新生成不含 192T 的 Hard ROM。
- [ ] **专项 AI 后续开发（不在 192 修）**：换人决策、道具使用、预测实际伤害、状态／回复／强化技能的更合理评分、战术和随机选择策略；当前 Hard 训练师偶发换人属于此类，不直接作为 192 缺陷。
- [ ] **尚未逐项实测的基础边界（记录，不作为本轮阻断）**：全部四槽排列、普通招式评分清单、中性／单属性／双属性／克制／抵抗／免疫全组合、状态效果和 AI 修正器 3（Hard 默认不走）、无测试来源时普通训练师行为、红蓝／Hard 各 ROM 链接及新 MAP。用户反馈与静态审查不能替代全部运行覆盖。
- [ ] **扩展招式后续事项**：正式敌方原生 EXT 来源尚未配表；EXT03～40 是容量占位；新增特殊／变化类时要审查物理／特殊／变化分类；模仿／鹦鹉学舌／挥指嵌套与保存、联机、培育屋等生命周期未全测；三重攻击约 20% 异常状态为独立既有 TODO。Lv.1 精神波仅是当前无实际一级遭遇的理论边界，不提升到近期优先级。
- **提交边界**：最近导出已提交基线 `8f9265ccba58f3e307a1246363ab1cf1ee88f6e9`（191）；本轮为 191→192 的拟提交收口，**本环境未执行 Git Commit／Push，也未编译／链接 ROM**。只维护 `docs/MOVE_EXPANSION.md` 和本 TODO 的长期记录，不新增独立计划文档。

# MOVE-5.62.191 — 扩展招式身份撞号的隐藏战斗规则（已提交 HEAD 8f9265cc，以下为历史验收记录）

- [x] **F02 会心身份**：正式代码在 `CriticalHitTest_` 的普通高会心／必会心列表前检查 `wExtendedActiveMoveOrdinal`。EXT02 Play Rough 不再因为低字节 `$02` 而继承 Karate Chop 的高会心；**正式版仍按常规随机会心概率**判定，并非永不暴击。普通 Karate Chop 的高会心规则保留。
- [x] **F05 半无敌相互作用**：`GetSemiInvulnerableMoveInteraction` 在普通招式列表前排除活动 EXT；EXT16 不再继承普通 Gust 的 Fly 特殊命中／倍伤规则。普通 Gust 规则保持原样。
- [x] **191T 四场专项反馈**：用户明确反馈小拉达 EXT02（无强制会心）、喵喵普通 Karate Chop（测试中必定会心）、波波 EXT16（目标在 Fly 空中时不能命中）、六尾普通 Gust（同状态仍能命中）**四项全部通过**。这些确定性会心结果来自独立 191T 临时阈值设置；**不等于正式概率的统计实测**，也不构成普通 Gust 2 倍伤害的数值核验。
- [x] **测试补丁撤销**：用户明确报告已撤销 191T。本次用于生成正式补丁的 191 工作副本与 190 基线相比，没有 7 号道路测试野生分配、敌方来源表测试项或强制会心代码差异。用户本地 SAV 恢复／不带 191T 的新 ROM 构建未收到单独证明，保留为运行前自行确认事项。
- [ ] **未逐项覆盖**：正式随机会心概率统计、Gust 对 Fly 的伤害数值倍率、Dig 对照、玩家侧对等组合、Mimic／Mirror Move／Metronome 多层派生、Red/Hard 双构建／链接与 MAP 空间确认。用户本次反馈不延伸覆盖这些边界。
- **提交状态更新**：后续用户项目导出已记录 191 为 HEAD `8f9265ccba58f3e307a1246363ab1cf1ee88f6e9`。本段其余内容均为 191 当时验收范围的历史记录。
- **后续（192）**：扩展 AI 候选读表和基础评分修复已在上方 192 收口条目更新；主文档为 `docs/MOVE_EXPANSION.md`。

## MOVE-5.62.190 — 追加异常状态跨 Bank 传参修复（专项录像通过；用户已确认 Git 提交）

- [x] **正式修复**：`RollStatusSideEffect` 在 `callab` 前执行 `ld e,a` 保存效果编号，`RollStatusSideEffectFar` 入口执行 `ld a,e` 恢复；保留 Carry、E 的归一化结果与既有概率算法。不改招式表、EXT 身份、189 来源表、Party/PC/SRAM、旧调试入口和游戏版本之外的数据。
- [x] **190T 三拳专项验收**：用户上传《190三拳.mp4》，在独立强制追加效果测试条件下，普通 Fire Punch 产生 BRN（约 9 秒）、Ice Punch 产生 FRZ（约 19 秒）、ThunderPunch 产生 PAR（约 30 秒），三项受测表现均正确。此测试只证明效果类别，不证明正式概率的统计分布、所有免疫／替身等边界。
- [x] **临时补丁清理**：用户明确反馈已反向撤销 190T；其后上传的项目 ZIP 未发现 190T 工作区差异，只有 190 正式代码／版本／待验文档四处未提交修改。测试前 SAV 是否恢复、正式无 190T ROM 是否重新构建，尚未收到独立确认。
- [ ] **未验收范围**：全部追加效果、玩家与敌方所有组合、正式随机概率统计、替身／免疫边界，以及 Red／Hard 双模式的分别构建与链接，均不因三拳录像而算通过。191 EXT02 会心低字节撞号、EXT16/Fly、训练师 AI 错表等继续独立处理；Lv.1 Psywave 仅作当前游戏不可达条件下的理论边界记录。
- **Git 状态更新**：历史 ZIP 导出 HEAD 为 `60e8832b8b08283bf135518ef79af7f847098f30`（189 已提交），当时 190 仍在 Worktree；**用户后来明确告知 190 已本地 Git 提交**，但尚无新的提交 SHA／Push 记录可核实，不以旧导出 HEAD 冒充最新 HEAD。

## MOVE-5.62.189 — 敌方 EXT 身份／MoveDex 正式验收（已本地 Git 提交）

- [x] **188 MoveDex 敌方 Seen 身份保护**：根据当前 `wExtendedActiveMoveOrdinal` 区分 EXT01～40 与普通同低字节招式，不错误点亮普通招式 Seen；不在既有 254 位 MoveDex 内登记 EXT 身份。用户《188T-004 Dex.mp4》验证：敌方 EXT07 后普通 Fire Punch 为 `NOT SEEN`，敌方普通 Fire Punch 后为 `SEEN`，两种招式均实际执行。只针对录像中的两组对照验收。
- [x] **189 野生／训练家原生技能来源**：在 `LoadEnemyMonData` 技能生成后，按野生物种＋形态或训练家类别＋编号＋零起始队伍位置匹配完整四槽记录；同时写入敌方技能字节与高四位 EXT 标记，并从第二表修正被标记槽位的 PP。普通同号槽保留普通身份；未列来源保持原招，Transform／链接旧路径不变。189F-003 已保护 PP 远调用中被覆盖的 BC。
- [x] **189T 受测主路径**：用户《189测试.mp4》展示野生小拉达原生使用 EXT07、训练家 Markus 的首发原生使用 EXT07；用户随后反馈训练家 EXT07 的动画与实际伤害正常。录像另见训练家普通 Fire Punch 使目标出现 PAR，这与独立审查确定的共用异常状态跨 Bank 传参缺陷 F01 一致，**不是本版已修复项目**，不得将普通 Fire Punch 异常状态当作通过。
- [x] **正式测试代码清理**：撤销 7 号道路全小拉达野生表、Rattata／Super Nerd 强制技能分配、8 号道路 Markus 复战脚本与额外 INCLUDE；正式两张来源表仅保留 `$ff` 结束符，**框架完成不等于已安排正式敌方 EXT 学招来源**。当前清理补丁不包含 189D 诊断和独立火焰拳传参修复；游戏版本保留 `MOVE-5.62.189`。测试 SAV 如已改变，需由用户恢复备份。
- [ ] **下一轮独立修复**：F01 火焰拳／冰冻拳／雷电拳等共用追加异常状态 `RollStatusSideEffect` 跨 Bank 传参；F02 EXT02／Karate Chop 高会心低字节碰撞；F03 敌方 AI 读取 EXT 槽位时仍用普通 `Moves` 表；F05 EXT16／Gust 对 Fly 的特殊交互碰撞。F04 Lv.1 Psywave 随机死循环属于基础招式独立问题。上述静态缺陷已记入审查，不随 188～189 验收偷渡修改。
- [ ] **仍未专项验收**：正式来源内容设计、完整的换人再次装载、不同 ROM 模式及新 MAP、完整保存／捕获后 Party/PC 身份、Daycare、联机与 AI EXT 评分、嵌套派生／其余 EXT 数据效果。静态补丁校验不是 ROM 编译或全链路验收。
- **Git 状态补记（2026-10-18）**：用户最新项目导出显示 189 已本地提交，HEAD `9cfd1f689ef9c886d2d65f3be46986e70551d3a5`，工作区干净，尚未 Push；上一提交 HEAD 为 `ea163ba9a4ec8b96d20e761c833aef3f5c9e6713`。本条只更新提交状态，不改变 188～189 的验收范围。

## MOVE-5.62.187 — 185～187 双向派生／复制招式完整身份（已在 HEAD ea163ba9 提交；历史记录）

- [x] **185 Mimic**：玩家与敌方从目标真实四槽复制技能低字节与 EXT 身份，只更改使用者的临时战斗槽／身份位；用户《185MIMIC.mp4》确认双方 Mimic 复制 EXT07 后实际使用。《交换Mimic.mp4》追加确认 Mimic 后以 SELECT 调换普通 Fire Punch 与 EXT07，仍能正确出招，战后原 Party 技能恢复；仅限录像覆盖的顺序。
- [x] **186 Mirror Move**：双方根招记录单字节技能及临时 EXT 身份，复制上次根招时按照记录加载子招；用户《186Mirror.mp4》与《MIMIC1.mp4》分别确认玩家、敌方复制并实际执行 EXT07。旧 186T 花屏来自测试脚本在固定地图块中插入独立 SECTION；测试修复后地图恢复正常，正式代码无测试脚本。
- [x] **187 Metronome**：双方从普通 1～250 中除去 Metronome/Struggle 的 248 个身份与 EXT01～40 的 40 个身份中抽取完整身份；普通／扩展数据与名称按对应表加载，临时 ordinal 不回写技能槽。用户《187摇手指.mp4》确认固定 EXT07 的 187T 条件下，玩家和敌方挥指均实际执行并造成伤害。此录像**不**验证正式版真实随机概率或其余 39 项效果。
- [x] **提交边界**：本次上传 `MOVE-5.62.187.patch` 从用户原始 ZIP 的实际 `184G3` 源码可完整回放，10 个工作区差异文件与已交付正式 187 一致；不含 185T／186T／187T 的 NPC、地图、野生百变怪、测试帮助例程。正式清理只更新项目文档与本组新代码段的最终 187 注释，不更改 ASM 指令、游戏版本或 Party/PC/SRAM 布局。用户自行 Git Commit/Push。
- [ ] **仍未覆盖**：Mimic/Mirror Move/Metronome 多层间接调用与递归、Mirror Move 对方换人旧记忆、同低字节普通／EXT 所有排列、正式挥指随机分布、所有 EXT 效果、PP/MoveDex 极端路径、保存重开／联机 PRNG、红蓝独立链接与新 MAP。下一轮另开版本逐项处理，不为收口改已实测主路径。

## MOVE-5.62.184G3 — 变身状态 SELECT 换位保护（待用户本地提交）

- 正式保留 113 的最小 `Transformed` 判断：`SwapMovesInMenu` 发现已变身即清空待交换标记并返回技能菜单。未变身仍使用既有 SELECT 流程；未加入 112 的物种、四招、PP、身份位多重比较。
- 用户《184G变身.mp4》实测未变身时技能可交换；变身后按 SELECT 不再交换，可正常选招。菜单会短暂闪烁、光标回第一格：当前确有此表现，但未证明是原版行为；不作为本轮阻断问题。
- 清理正式源码中的 111/184GT 测试 NPC、独立助手与 Route 7 临时百变怪。测试源码撤销和测试存档恢复必须分别完成。原先技能变为横杠的异常存档不能通过 ROM 补丁恢复。
- 当前仅能据受测录像认定 SELECT 保护主路径有效；184G3 **清理后 ROM** 尚未在红、蓝逐版独立编译与实机复测，未覆盖所有强制行动、失败变身、联机/PC/SRAM 边界。

## MOVE-5.62.184 — Transform 双向完整身份复制（受测主路径通过）

- 变身成功复制目标四个技能字节后，同步复制被复制方的四槽扩展身份 mask；玩家低四位、敌方高四位，只更新变身者半字节，不更改目标或永久 Party 数据、原 PP=5 规则与失败条件。
- 用户《184变身.mp4》展示敌方百变怪变身后正确使用 EXT 07，玩家可达鸭反向变身后菜单出现跃起＋三格 EXT 07 且实际用出 EXT 07；录像展示战斗后原队伍技能仍在。此证据仅支持录像覆盖的双向主路径，非全部变身边界。
- SELECT 禁换位单独收口在 184G3；184T/109 与 184GT/111 的临时测试来源不得进入正式提交。
- Mimic 敌方完整复制、Mirror Move 与 Metronome 身份传播、其余强制行动、红蓝逐版构建和保存边界仍需独立工作。

## MOVE-5.62.183 — 敌我扩展招伤害分类公共基础（用户报告编译通过）

- `PhysicalSpecialSplit` 经公共 banked 分类器检查当前行动方、技能字节和有效 ordinal，按完整扩展身份读取 40 项分类表；普通招与 `$ff` 路径保留，非当前招查询不直接借用 sidecar。
- 为保持 183 以前的原型行为，当前 40 项仍为物理占位；后续新增特殊/变化招必须同步维护分类表及战斗数据表，不能直接按重用低字节推断分类。
- 用户报告 183 功能补丁可以正常应用和编译。**没有独立的红蓝 ROM 分别构建凭证**，也没有对全部伤害公式、Counter/Sucker Punch 和未来特殊/变化扩展招做动态专项验收。
- 不变更 Party/PC/SRAM；不把双向 Transform、敌方技能正式获取和其他派生招式错误记为 183 已完成。

## MOVE-5.62.182B — 公共执行层 + 098 槽位修正（已完成定向动态测试，其他路径待验）

- 已实现 182A：`wExtendedBattleMoveFlags` 低 4 位为玩家、 高 4 位为敌方，提供双方 4-bit mask 读写；换人、玩家变身、战斗中学习更新玩家半字节；新敌方上场清高半字节。不新增 WRAM／SRAM。
- 已实现 182B：按当前行动方、真实槽位、技能低字节与侧边身份位重新解析 `wExtendedActiveMoveOrdinal`，再覆盖对应扩展技能的六字节记录及名称；普通派生子招重载清除残留 ordinal。
- 098 修正两个已证实的调用问题：战斗菜单预览临时使用光标槽；不听指挥随机出招临时使用实际随机槽加载数据，恢复原正式选招／PP 索引。
- 用户《182BT测试补丁.mp4》在 100 临时补丁下，对普通火焰拳／扩展 07 同低字节的两种排列各测两次：强制换招正确；菜单名称未见串槽；视频有一例原选槽 PP 15→14。仅此范围动态通过。
- 181 Mimic 玩家侧可复制普通火焰拳、正确替换模仿本槽、保留其他扩展身份；**敌方 Mimic、双方完整 Transform、Mirror Move 扩展身份传播尚未实现**，不宣称双向完成。
- 100 临时授招及强制不服从测试脚本**不得进入正式 Commit**；测试源码恢复和测试存档恢复是两回事。
- 尚未完成红／蓝独立编译、链接与新 MAP 证明；未覆盖正常服从机制完整流程、更多 PP 边界、所有强制／持续出招、敌方扩展来源与伤害物理／特殊分类。F-03 仍是启用敌方扩展招前的阻断项，放在后续独立版本处理。

# MOVE-5.62.180 正式收口：玩家变身后的战斗扩展身份同步（受测核心场景通过）

- [x] **保留代码**：玩家 Transform 成功复制敌方普通技能字节后，清零 `wExtendedBattleMoveFlags` 和 `wExtendedActiveMoveOrdinal`；不修改 `wExtendedPartyMoveFlags`、原 Party 技能或保存布局。变身期间当前成员发生学招时，`SetPartyExtendedMoveSlot` 不把 Party 标志重新灌入临时战斗四槽；失败路径不执行新增清零。
- [x] **视频可确认**：用户《180变身.mp4》（28 秒）显示喷火龙原持普通 Transform＋扩展 07，成功变身为野生猴怪后，技能菜单显示 Mega Punch／Cross Chop／Storm Throw／Feint Attack 四个普通技能，并实际使用复制后的 Mega Punch，未出现扩展 07 的错误显示。用户反馈本轮已测试，并确认已撤销 180T 临时授招补丁。
- [x] **测试与提交隔离**：用户确认 079（上一版残留 179T 清理）已经合入上一个 Git 提交；本次 180 单独提交不得再次带入 079，也不得包含 082/180T 地图授招脚本或测试存档内容。现有用户 179 ZIP 仍是 079 合入前的旧导出，尚未收到含 079 的实际新 HEAD 哈希；不虚构 Git 基线。
- [ ] **未由视频覆盖**：战斗结束／换人后的原 Party 扩展身份恢复、变身失败路径、变身中战斗经验升级学招、敌方变身复制玩家扩展招、红蓝双版链接与新 MAP。已有代码按这些生命周期设计，但不能写成游戏内 PASS。模仿、挥指、PC、SRAM 仍分开做。
- [ ] **Git 状态**：本项已准备 180 独立收口材料；用户本地完成 Commit／Push 后再凭真实导出记录更新 HEAD，不将临时测试或准备补丁视为提交。

# MOVE-5.62.179 正式收口：TM/HM／教学师按完整身份判重（准备单独提交）

- [x] **179 代码定稿**：`engine/items/tmhm.asm` 的共用 `CheckIfMoveIsKnown` 按 Party 四槽 sidecar 逐位判定；低字节相同但扩展位为 1 时继续向后搜索，仅普通身份真正匹配才提示已学。TM/HM 和教学师复用这一入口。保留 178 共享升级学招、177 地区回忆判重，以及既有存档、兼容性与计费流程。
- [x] **用户核心实测**：`179教学.mp4` 中，扩展 ordinal 14 不阻止 TM03 普通剑舞，成功学习后再次使用 TM03 被正确拦截；扩展 ordinal 7 不阻止火焰拳教学师。用户随后提供小拳石技能详情截图，确认同一只宝可梦可同时持有扩展 ordinal 7 与普通火焰拳，并反馈复测正常。以上是受测场景通过，不等于完整技能排列或所有教学条件通过。
- [x] **临时测试入口已撤销（用户反馈）**：179T 仅作测试工具，正式提交不得包含 `scripts/CeladonMansion1.asm` 的临时老太太／告示牌授招脚本，不保留额外 TM03、改招或测试地图修改。截图中测试存档经验值的人工改动不属于此次源码问题。
- [ ] **仍待单独验证，不阻断本次限定收口**：HM 实机对照、红／蓝分别构建与新 MAP、四槽全部顺序／取消边界、教学师完整扣费和可学性，以及 PC 全 12 盒、Transform／Mimic／Metronome 等外围身份传播。Bank `$0B` 的旧 178 MAP 记为 0 slack，但存在可移动 ROMX SECTION，不能用此单值推断 179 链接成败。
- [ ] **Git 状态**：已知干净 178 HEAD 为 `f54c194013b1ebb3ed73c3951bb656171f22b5b1`。本次仅准备 178→179 独立提交材料，不将生成补丁视为真实 Git Commit／Push。变身、模仿、挥指及其他后续内容按单独版本／单独提交处理。

# MOVE-5.62.178 正式收口：普通／地区形态共享升级授招（拟提交）

- [x] **共享升级学习入口**：普通压缩学习表和地区形态学习表保留各自解析逻辑，均通过 `TryLearnPartyLevelMove` 完成完整技能身份判重、名称准备及 `LearnMove`；扩展招式名称复制前重置来源指针，跨 Bank 保留有效寄存器状态。177 地区回忆判重与 176 已验收修复保留；未修改四槽、存档／PC 格式与 40 招容量。
- [x] **双形态对照与回忆试验（清理前用户实测）**：普通小拉达／阿罗拉小拉达在 178T2 获得相同的临时 6 级 Power Whip、7 级普通 Pound 来源，用户反馈升级、遗忘正常；178T3 回忆视频触发名称乱码，随后 073 保护回忆师临时远调用的 BC，用户确认 178T3F 的回忆、详情、战斗及 Party↔PC 存取读回正常。用户还已反馈战斗升级、学招完整名称正常。以上不等于所有物种／全部盒子或红蓝逐版验收。
- [x] **正式测试来源全部撤销**：移除 1 号道路的临时全小拉达遭遇、6／7 级普通和地区测试分配、回忆师临时候选及 073 对其添加的 BC 包装；仅保留经过测试的正式共享授招和 177 地区回忆身份判重。`MOVE-5.62.178` 游戏版本号不带 T，Power Whip／Play Rough 静态原型保留，正式学习来源仍未分配。
- [ ] **最终清理后最小回归（用户本地 ROM）**：正常普通宝可梦神奇糖果／战斗升级学原技能、地区形态升级及回忆旧技能、已学普通招过滤、普通+扩展混合技能可正确读取并进出 PC；1 号道路不再全是小拉达，6／7 级不再自动发放测试招。当前暂未拿到清理后的红／蓝 ROM 链接结果和新版 MAP。
- [ ] **后续独立专项**：特殊／变化扩展招式的物理／特殊分类、Day Care、Link、Transform／Mimic／Metronome、MoveDex、新旧 `$FF` 档迁移、全 12 盒和回忆师满 32 条上限。非本轮阻断项，不为清理修改这些代码。
- [ ] **提交状态**：基线是用户导出的已提交 `MOVE-5.62.176` HEAD `23858fc8b513d2d0800c193b6e58249bf5f9c45a`。178 正式补丁及日志供用户自行 Git Commit/Push；提交前不得宣称已经出现 178 HEAD。

# 当前扩容专项（MOVE-5.62.176；旧功能回归通过受测场景，准备正式提交）

- [x] **176 SELECT 换位 P0 的针对性复测通过（清理前测试 ROM）**：用户《176测试.mp4》展示小磁怪 31/32、可达鸭 21/22、口呆花 Power Whip/Play Rough、玛瑙水母 39/40 与普通招混合换位，战斗返回 Party 详情显示的名称、技能顺序、PP 未见 175 的 Play Rough→Karate Chop 错位。保留 175 的菜单 1-based 索引修复及 176 的 `D=0` WRAM 地址修复。不据此声称全部四槽组合、40 招、盒子和保存边界均覆盖。
- [x] **174 普通升级学习的用户回归证据**：用户确认糖果升级、技能槽已满替换新普通技能正常；《176测试.mp4》另可见部分普通招学习／替换／拒绝场景。战斗经验升级与所有等级表未逐项单独验证。历史 171 曾误删普通 `GetMoveName → LearnMove` 代码；174 已恢复，后续必须以旧功能回归为阻断项，不再允许因清测试数据而误删。
- [x] **175 Struggle 与 TM、存档/PC 的受测主路径**：用户《175挣扎1.mp4》看到 Struggle 和反伤；用户报告 TM 学习、队伍／PC 存取、保存重启的受测技能身份正常。175 战斗中强制挣扎时清理扩展 ordinal、当前技能字节不匹配时恢复普通读表的修复保留；尚无完整所有盒子及特殊派生技验证。
- [x] **176 清理后最小回归（用户反馈）**：用户已在撤销临时获取入口后的 176 游戏中复测，反馈普通技能升级学习正常，战斗中技能交换也抽查未见异常。此反馈与先前《176测试.mp4》混合身份换位、用户糖果升级／满槽替换、Struggle 及 TM／PC 部分场景的结果合并记录，但不声称红蓝分别完成构建、战斗经验升级、全部 19／20 级物种或四槽六对位置均逐项验收。源码已移除 053 的 20 家族学习和回忆测试分配，保留 40 项数据／身份与 174～176 三轮正式修复。
- [x] **176 正式清理与交接准备**：用户上传 `MOVE-5.62.176.patch`，标记 RPP-BASE `60b3970b`；与上一轮 058 的七文件最终代码和文档差异逐项吻合。最终清理仅同步验收文字、统一本轮修改代码段的 176 注释，不改变 ROM 指令、40 招表、学习表或存档。正式增量 059 针对已应用 057／058 或用户上传的 176 工作区，全量 060 针对 173 干净 HEAD；两者不叠加。准备由用户自行 Git Commit，尚无新的 176 HEAD；交接文件放仓库外。
- [ ] **后续仍需按需补验**：战斗经验升级、红蓝双版链接与新 MAP、19／20 级所有旧测试家族无额外发放、全部六种技能换位与保存重启组合、PC 12 盒及 Transform／Mimic／Metronome 等特殊技能行为，均不能由本次抽查直接推定通过。

## 173 已提交功能基线（保留）

- [x] **40 个独立扩展技能身份已接入**：`$0100～$0127`，保持原 `$01～$FE` 254 招及四个一字节技能槽不变；Power Whip、Play Rough 保留原型，03～40 仍是可供未来替换的数据／名称／PP 占位，不是已完成的真实新招式设计。
- [x] **173 用户主路径验收（清理前测试 ROM）**：视频《173扩充到40技能.mp4》可见喇叭芽、可达鸭、小磁怪、玛瑙水母的扩展升级学习、技能显示、遗忘及回忆过程，包含末项 `Ext Move 40`；用户另行报告普通与扩展技能对战成功、已持有的扩展技能在回忆列表中被过滤。仅记录已测试场景，不推导 40 招全部逐项或保存／PC 全盒通过。
- [x] **正式清理取消所有 01～40 临时升级发放**：删除 173 的 20 个家族 × 19／20 级测试分配表及对应学习、回忆候选代码；不恢复 172 的口呆花集中测试。40 项身份、名称／战斗数据、四槽 sidecar、战斗／菜单通用读取继续保留。清理后的正式 ROM **不会**再由升级／回忆师自动发放任何尚未分配正式学习来源的扩展招式；旧测试档中已持有者仍可能存在，建议留备份。
- [x] **编译期容量保护已做负向测试**：208 份普通、42 份地区学习表的 RGBDS `ASSERT` 保护仍在；九尾与洗翠风速狗临时加至第 33 条时用户编译得到预期三处断言错误。19 条负向测试临时记录不属于最终源码，普通／地区每表继续保守预留至多 2 条未来扩展候选，总预算 32。
- [~] **清理后尚需最小回归**：红／蓝两版由用户编译／链接、确认新游戏 19／20 级无测试招、普通升级／回忆正常；旧测试档已持有扩展招的详情与战斗行为可选验证。原 173 录像不等于清理后的 ROM 已运行验收；AI 未编译／链接，最新空间布局和 MAP 仍须用户侧确认。
- [ ] **下一阶段独立设计真实学习分配**：按目标物种与等级增加真实招式来源，并让普通＋地区／扩展候选按物种进行编译期合计检查；若单只超过两条扩展候选，应先修订保留预算。培育屋、联机、变身／派生招式、MoveDex、旧存档迁移仍另案，不在本次收口内。

---

## ANIM-5.62.146 — Volt Tackle 双向横震定版（用户确认满意；提交收口）

- [x] **Fly 游戏侧 PASS／模拟器专项另查**：同一 143 ROM 在 My OldBoy 与另一款 GB/GBA 模拟器未听到起飞、落地尾部 click，GBPocket 的现场与录屏均有 click。已撤销 144/145 两次游戏音频试验的运行时代码；Game Fly 恢复 143 实现。模拟器根因尚未锁定，保留研究于 `docs/FLY_CLICK_PLATFORM_DIAGNOSIS.md`，不将有限平台测试外推为所有硬件均正常。
- [x] **Volt Tackle 敌方命中横震定版**：146 在 `engine/battle/volt_tackle_animation.asm` 去掉两处 `H_WHOSETURN` 限制，敌我双方共用命中阶段前 18 帧 WX=5/9（±2px）高频横震，后 6 帧回到 WX=7 并关闭 latch。用户提供《145伏特攻击.mp4》和《146伏特攻击高频短横震.mp4》比较敌方施放效果，明确表示“这版满意了”，决定保留 146；玩家侧原动画及普通受击反馈未修改。见 `docs/VOLT_TACKLE_146_ACCEPTANCE.md`。
- [ ] **尚未逐项覆盖的边界**：敌方连续施放两次、全部对战显示模式／ROM 变体、异常中断时的画面复位，以及更多技能的敌我视角反馈审计。本轮用户已批准当前观感，不把这些补充回归写成必须完成才能定版的阻断项。未由 AI 编译 ROM，无 MAP 链接空间结果。
- [-] **后续可选优化留到新版本**：146 的 WX 影响整幅战斗画面（含 HUD），不等同于《绿宝石》针对 `ANIM_TARGET` 宝可梦的局部晃动。若将来尝试目标局部横震，必须在 146 已验收基础上开新编号，提供独立可撤销补丁；不倒改此版。

## SFX-5.62.143 — 训练师战斗倒下声衔接（用户提供录像，基础场景验收收口）

- [x] **清理 FAINT_FALL → FAINT_THUD 之间的旧声道等待**：`engine/battle/core.asm` 不再读取旧 `wChannelSoundIDs + Ch4` 标志；浮动 ROMX `WaitForTrainerFaintFallSFX` 仅在 Crysaudio CH5 实际播放 `SFX_FAINT_FALL` 时逐帧等待，最长 180 帧。原 `PlaySoundWaitForCurrent`、`SFX_FAINT_THUD` 和后续 `WaitForSoundToFinish` 不变；不改玩家倒下叫声、胜负／换人流程及全局音频引擎。这属于兼容等待清理，不宣称已复现并修好某个可辨认的旧版听觉缺陷。
- [x] **有限范围视频验收**：用户上传《143音效.mp4》，表示已尽量覆盖建议场景，但下降声／落地声差异不易听辨。录像可观察敌方连续击倒、己方被击倒、红血状态击倒敌方、训练师战胜后续，以及伏特攻击导致双方同时倒下；未发现显著的倒下流程异常或音效提前抢断，不能仅凭此证明 142→143 在听感上有明显改善。
- [x] **双方同时倒下现有行为维持原样**：反伤导致先处理敌方倒下时，己方可能直接退场并跳过己方叫声和倒下文字；该旧分支不属于本次音效等待清理。用户明确仅询问原因，**不要求修复**，不要纳入下一轮修改。
- [ ] **未逐项验证边界**：Link Battle、Music Off／BGM Volume 0、特殊连续倒下组合、180 帧上限及不同 ROM／模拟器；当前项目没有 MAP，本环境不编译 ROM。清理后版本仍为 `SFX-5.62.143`，后续新功能须另起版本。

## 后续音频待办（143 提交准备后，下一轮另立新版本）

- [ ] **先复现再修改**：宝可梦中心治疗完成提示音、地图 SFX 切战斗 BGM、飞行／传送音效过渡。部分跨 BGM 音效属于原设计，禁止因为猜测而全局静音。
- [ ] **独立功能需求**：低 HP Danger 警报三响后渐弱到一半音量（原 TODO 仍保留）。它与 141 命中声衔接、142／143 旧等待清理分开评估。
- 本阶段交接与验收边界见 `docs/AUDIO_HANDOFF_143.md`。正式提交须覆盖已记录的 141 HEAD `7a89953c` → 143（包括 142 的工作区改动），不能只提交清理文档。

## SFX-5.62.142 — 电梯旧音效等待清理（用户测试：原无明确异常）

- [x] **维护性清理，而非已复现缺陷修复**：保留 `engine/overworld/elevator.asm` 的旧 `wChannelSoundIDs + Ch4` 等待替换，使用浮动 ROMX 轮询 `SFX_SAFARI_ZONE_PA` 所对应的 CH5 活动位、最多 180 帧。原有 40 次震动、结束提示音和 `PlayDefaultMusic` 不改；后者自己的等待不在 180 帧上限之内。
- [x] **用户的有限范围对照反馈**：用户上传 141／142 的电梯录像并表示已测试，认为新版影响不大、旧版本本身没有可辨认的问题；因此 142 只归类为残留代码清理，不宣称修好了实际报告的听觉缺陷。彩虹百货／火箭队基地／希尔夫三处逐项回归、游轮／渡船、Music Off、BGM Volume 0 尚无分别确认。

## SFX-5.62.140 — 开场按 A／START 跳过残留音效（用户反馈通过）

- [x] **流星与对战跳过音效收尾**：对照用户的原版／RPP 开场录屏与源码，发现 RPP `PlayMusic` 只切换 BGM，不像原版 `PlaySound` 在启动下段音乐前清理 CH5～CH8。因此仅在 GAME FREAK 流星与耿鬼／尼多力诺动画提前被打断时调用浮动 ROMX 的 `StopInterruptedIntroSFX`，停止仍活动的效果通道并立即关闭对应 APU DAC，避免尾音进入下一段；正常演出完成不额外截断音效。
- [x] **不改变已提交 139**：Mateo 每次显示、完整标题宝可梦叫声、标题轮播、菜单白屏优化及 Continue B 返回无闪均保持。未改 Crysaudio 全局 `PlayMusic`／`PlaySFX`、BGM 音量或存档格式。中断检查保留正常 carry 分支与原 40 帧等待。
- [x] **140 核心验收反馈**：用户在比较原版与 RPP 后确认流星按 A 提前跳过的残留音效问题已解决，并在进入下一轮时明确反馈 140“没问题”。未分别提供 A／START、两段自然播放、静音与 BGM 音量 0 等完整测试结果，不扩大验收范围；AI 未编译 ROM，未确认链接空间。

# Todo List

This file is the working roadmap for the current RPP branch.
Implementation details, ABI/bank constraints, test history, and handoff notes belong in the current handoff document; this file tracks what is finished, what is next, and what remains from the original upstream wishlist.
Reusable development failures and prevention rules are kept in `RPP_DEVELOPMENT_PITFALLS.md`; read it before changing related engine paths.
补丁交付长期规则见根目录 `PROJECT_DELIVERY_RULES.md`：**开发待验时先交补丁三件套、不擅自提前写日志；用户要求验收清理三件套时必须附可复制的 Git 提交日志（合集 ZIP 内也应带日志）**；未经用户确认 Git 提交，不更新已提交基线。

Status legend:

- `[x]` implemented / already present; **runtime test is confirmed only when the entry explicitly says so**
- `[~]` imported but still awaiting runtime validation, or partially present / pending audit
- `[ ]` not imported / not implemented / planned
- `[?]` undecided, or the task needs a more precise definition
- `[-]` intentionally deferred / not planned after an explicit user decision

## TEXT-5.62.165 — PP 战斗回合、连续道具升级界面及结果文字速度正式验收（163～165 累计提交）

- [x] **163：战斗 PP 恢复一次成功使用即结束道具动作**：`ItemUsePPRestore .done` 已扣除一件并写入 `wActionResultOrTookBattleTurn = 1` 后，先看 `wIsInBattle`；战斗中走既有完成出口，不再在库存有余量时重入队伍／技能列表，避免后续取消把已成功使用的回合标志清零。场外库存充足时仍允许连续使用。用户在 164 回归反馈中确认先前要求的相关战斗 PP 场景没有问题；并非所有道具／物种边界均逐项有独立测试报告。
- [x] **164：升级后能力值窗口边框不再残留**：在 `ItemUseMedicine .returnToParty` 通过既有 `GoBackToPartyMenuClean` 重新绘制被升级能力值窗口覆盖的队伍背景，保留场外连续使用。用户确认修复有效，并测试了返回、取消及后续道具使用场景，反馈无异常。底部 `Use item on which Pokémon?` 是正常提示，不能误删。
- [x] **165：结果文字按所选速度逐字显示**：`RedrawPartyMenu_` 只对 `$F0`～`$F8` 道具结果消息清除 `wd730` bit6 的无延迟标志，并在 `PrintText` 前启用 `H_AUTOBGTRANSFERENABLED`；普通菜单固定提示仍即时绘制，公共退出恢复原 `wd730` 值。用户明确在 Fast／Normal／Slow 三档测试成功，结果先逐字出现，然后正常弹出升级能力值面板，观感正常。
- [~] **验收边界／静态检查**：尚未收到所有回复 HP／解除异常道具在三档速度下、所有满 PP／连续取消边界逐项测试的报告。无 MAP，本环境禁止编译／链接 ROM；静态源码与补丁回放不能证明所有运行路径。163～165 清理仅改注释与项目文档，执行指令维持用户已测状态。完整结论在 `docs/ITEM_MENU_TEXT_165_ACCEPTANCE.md`。
- [ ] **后续独立事项**：MoveDex 映射 Rock Polish 对 AGILITY Seen／Use 的过滤（用户已决定方案 B）、旧 `$F0` 是否回收、重复名称格式化的去重优化等均继续另案；不要在本次已验收的菜单功能上为优化冒险重构。

## MOVE-5.62.162 — 岩石打磨 PP 道具名称显示（用户已测正常；战斗 PP 道具回合问题另案）

- [x] **162 名称显示实测反馈**：PP Up、Ether、Max Ether、Leppa Berry 共用的单招选择列表按当前队伍物种把 AGILITY `$61` 显示为 `Rock Polish`；普通 Agility 保持原名。Elixir／Max Elixir 继续走原全招式恢复入口。用户反馈 162 已测试，目前没有观察到异常；这并不等于每种道具与全部边界都分别实测。
- [x] **提示文字的实际覆盖范围**：`text.asm` 的 `_PPIncreasedText` 与 `_PPMaxedOutText` 读取 `wcf4b`，会显示具体招式名，162 已在 PP Up 结果文字装载前进行物种名称映射。`_PPRestoredText` 仅提示 “PP was restored.”，`_PPNoEffectText` 也不含技能名；Ether／Elixir 的成功／无效提示无需改名。这一差异已从源码核对，不应误记为“全部 PP 道具提示都包含招式名称”。
- [x] **162 当时记录的战斗 PP 回合问题已于 163 单独修复**：原先成功使用后仍可按库存进入下一轮选择，取消又可能清零已成功使用的回合标志；最终在 163 的成功出口加入战斗状态判断，用户随后确认相关回归未见问题。162 本身没有实施这一修复，历史版本边界保持不变。
- [x] **162 当时记录的升级能力值框残留已于 164 单独修复**，之后 165 让道具结果文字依设置逐字显示；本段保留为 162 的历史问题来源，不再把它们标成当前未解决的 TODO。

## MOVE-5.62.161 — 岩石打磨战斗外名称显示（用户实测验收；准备 Git 提交）

- [x] **本专项已通过的显示入口**：`159` 修复 Party 详情、Bill's PC 存入与取出详情的 `Rock Polish` 名称；`160` 覆盖战斗／经验道具升级的直接学习、已有四招时的替换列表及相关学习文本；`161` 覆盖遗忘师、回忆师的候选列表和流程文字。用户在 `161` 明确复测回忆／遗忘流程及列表，并复测两种升级来源、直接习得与四招替换，均反馈正常。此前失败的 `157` 实验与 `158` 详情页分流均不是当前最终实现。
- [x] **161 验收清理审查**：逐点复核 `wLoadedMonSpecies`（详情）、`wPartySpecies` + `wWhichPokemon`（学习）、NPC 列表临时借用且恢复的 `wMoveMenuType`、列表的 `wListPointer` 作用域、`CopyString` 的 `DE` 来源／`HL` 目标、绘制前 `HL` 保存，以及 `wMovesString` 缓冲长度。当前受测路径未发现必须立即修复的确定性逻辑错误；不存在可安全断言为死代码的 157/158 实验分支。清理时只将两处 ASM 文件中三行 159/160 版本注释归一为最终 161，不改任何指令。`FormatRockPolishStatusMovesString` 和 `FormatRockPolishLearningMovesString` 存在重复格式化循环，因用户要求暂停功能变更，本次不冒险合并或改动 ASM。详见 `docs/ROCK_POLISH_161_ACCEPTANCE.md`。
- [~] **仍需区分的回归边界**：不同物种的普通 `Agility` 与特殊复制／变身、特殊取消／滚动组合、大岩蛇→大钢蛇等未获得与上述场景同级别的逐项实测；静态条件设计不等于全部场景用户已验证。`161` 的游戏源码状态已实测，不等于 Git Commit/Push 已确认。
- [ ] **161 时的后续规划（按最新 162 状态更新）**：PP 回复／PP Up 的名称已在 162 独立实现并获用户总体测试反馈，项目无独立 PP Max 道具 ID；战斗 PP 恢复类道具的回合问题另列上方 TODO。升级／道具连续使用后的对话框残留仍需独立复现；MoveDex 对映射后 Rock Polish 不记录 AGILITY Seen/Use（已选方案 B），必须再另立版本。原 `$F0` `ROCK_POLISH` 与地区形态表不回收、不修改。

## MOVE-5.62.156 — 岩石打磨复用高速移动 ID（战斗核心收口；显示另案）

- [x] **精简映射**：普通升级表仅调整小拳石、隆隆石、隆隆岩、大岩蛇的 4 条 `ROCK_POLISH` 为 `AGILITY`；大钢蛇按物种规则继承岩石打磨的战斗表现。指定家族战斗时显示 `Rock Polish`、播放原 `RockPolishExtAnim`、实际属性为 ROCK；底层 ID 仍为 `AGILITY` `$61`，速度 +2、30 PP。敌我双方当前招式与敌方 AI 候选属性使用相同的岩石属性覆盖。普通高速移动的名称、动画及超能力属性不变。
- [x] **已知实测范围**：用户验证 156 小拳石进化后仍显示 Rock Polish；157 试验中确认战斗名称、岩石属性、独立动画、速度 +2、30 PP 正确。本次以干净 156 重新组装上述已验证的战斗实现，**干净 156 的 ROCK 属性及战斗核心随后获得用户明确实测通过**；大岩蛇／大钢蛇和敌方专项未获用户逐项确认。助手不编译 ROM，ZIP 未附 MAP。
- [-] **156 当时战斗外名称尚未实现（历史记录）**：157 曾尝试统一详情、升级学习、遗忘／回忆和 PP 道具名称，用户反馈升级学习名称错误、回忆／遗忘空白、PP 提升剂显示不正确；这些试验代码**没有进入本次干净 156**。156 当时的战斗外菜单仍显示原 Agility；之后 159～161 仅在已列明的入口增加映射，MoveDex Seen/Use 未修改。
- [ ] **当时规划（已由上方 161 进度更新）**：战斗外名称的部分入口已完成；仍须单独调查连续使用／学习流程中的对话框残留；MoveDex 对映射后的 Rock Polish 不登记 AGILITY 的 Seen/Use 为后续独立专项，本版仍维持现有记录；地区形态学习表及旧 `ROCK_POLISH` `$F0` 仍保留，暂不宣布编号已回收。

## MOVE-5.62.155 — 虫咬家族战斗映射（收口准备；运行待验）

- [x] **家族映射已接入源码**：绿毛虫／铁甲蛹／巴大蝶、独角虫／铁壳蛹／大针蜂、派拉斯／派拉斯特共八只，战斗中按实际 `BITE` ID 和当前使用者物种解释为 `Bug Bite`；不追踪学习来源。真实伤害为虫属性、物理、威力 60、命中 100%、25 PP，移除畏缩；普通物种的 Bite 仍是恶属性并保留原效果。未新增招式 ID 或修改存档、升级学习表（包括九级／十七级安排）。
- [x] **显示与受击反馈按简化方案实现**：只映射战斗 Fight 菜单和实际出招名称；升级学习／回忆／Party／PC 等战斗外入口继续显示 Bite。MoveDex 的 Bite 条目增加特殊说明而不新增图鉴编号。复用 `DamageFeedbackOverrides` 中的 `BITE, 5, 2`，预期玩家横向轻震、敌方横向重震，且不恢复畏缩；复制招式按当前使用者重新解释。
- [~] **Bank 与静态检查**：152 曾报 `Fly Icon Runtime Helpers` 无法放入 `$3D`，后续将 `Primary-Type Move Overrides` 改为浮动 ROMX；155 的补丁已做正反回放与符号／调用路径静态检查。**尚未收到 153～155 链接成功、MAP 或 155 ROM 游戏实测反馈**；本轮清理不表示链接与运行已通过。用户要求准备提交日志，不等于 Git Commit／Push 已完成。
- [ ] **最小运行回归**：八只映射宝可梦中至少分别覆盖派拉斯与派拉斯特、一个旧家族及敌我双方；检查战斗选招／出招文本、虫属性克制与 STAB、无畏缩、横向轻／重震；用普通 Bite 确认恶属性和畏缩不变；核对 MoveDex、战斗外 Bite 显示，以及模仿／挥指等派生招式。通信战、变身及特殊反馈边界未有单独实测记录。

## MENU-5.62.139 — 启动 Mateo 首页与主菜单优化（用户确认已提交）

- [x] **Mateo Presents 每次启动显示**：按用户最新决定，无论是否存在 Continue 存档，都显示 Mateo 首页约 180 帧；之后沿用 GAME FREAK 流星、耿鬼／尼多力诺开场、标题动画与主菜单流程。不再在开场读取 SRAM 来决定跳过 Mateo，移除无用 `IntroHasContinueSave`、ROMX 包含段；不修改存档格式。
- [x] **138 的主菜单加载优化保留**：不缩短／删除标题按 A 的完整宝可梦叫声，只压缩其后白屏；用户提供 138 视频并表示加载体验明显变轻。前次同口径视频估算：137 约 1.25 秒、138 约 0.83 秒（仅白屏，非按键到完成的全程；录屏近似值）。
- [~] **Continue 存档信息页按 B 防闪烁处理保留**：仍采用主菜单 TileMap 缓存恢复，主菜单退回标题仍走原 `DisplayTitleScreen`。本次未更改该代码，未收到该路径在 139 的单独实测反馈。
- [ ] **139 的最小回归**：有／无 Continue 启动均能看到 Mateo，后续流星／对战／标题和完整叫声正常；有存档标题→主菜单仍快，Continue 信息页按 B 返回无闪，读档和 Options 正常。其余 ROM 模式、损坏存档／软复位仍待专项检查。本环境不编译／链接 ROM。
- [x] **开场按 A 跳过时音效残留**：139 阶段留给后续音频专项，已在 `SFX-5.62.140` 用局部声道清理修复；用户确认 140 的异常已消失。此记录只说明 139 不修改该问题，不是 139 自身已包含修复。

## 标题叫声结束后的白屏时间（`MENU-5.62.138`，待实测）

- [~] **只减少正常存档载入的重复图形传输**：`LoadSAV` 成功路径不再预先清屏、重复传送字体及文本框图块；损坏存档路径保留原有清屏、字体和错误提示，主菜单继续负责最终图形装载。无需改存档校验、SRAM、音频或 TITLE 轮播代码。
- [~] **优化计时口径**：从标题完整 `PlayCry` 结束到主菜单真正出现；宝可梦叫声不计入加载等待。本次静态分析预计有效存档路径省去一次 3 帧清屏、约 17 帧字体上传和约 5 帧文本框上传；实际秒数以用户视频／ROM 测试为准。
- [ ] **待实测**：有 Continue 的标题→主菜单白屏、无 Continue 的 New Game 主菜单、Continue 信息页 B 无闪、损坏存档提示、Options B 返回和主菜单 B 返回标题。未编译 ROM，也未作链接空间验证。

## 主菜单白屏等待与 Continue 信息页退出（`MENU-5.62.137`，待实测）

- [~] **标题轮播完全保留 133**：不改 `engine/titlescreen.asm`；宝可梦叫声、LOGO、首只宝可梦轮播、调色板、标题音乐与主菜单按 B 回到标题的原路径均保持此前已验收 `INT-5.62.133` 的实现。
- [~] **仅优化菜单层**：主菜单初始化先稳定白色遮罩、关闭自动 BG 传输，完成菜单绘制后一次显示，去掉主菜单入口固定 20 帧等待；进入 Continue 信息页前缓存 TileMap，按 B 恢复缓存并等待 A/B 松键，避免重绘时闪烁。
- [ ] **待游戏实测**：有存档、无存档时按 A 后叫声及进入菜单正常；Continue 信息页按 B 无闪、按 A 读档；主菜单按 B 返回标题轮播外观、节奏和音乐保持原样；Options 返回稳定。源码和补丁已静态核对，不代表 ROM 已编译或测试。

## 钓鱼与赠竿教学（`FIS-5.62.90`）

- [x] **背包连续投竿**：水域未咬钩时显示“Use the rod again?”，Yes 可以连续投竿，No 结束本次投竿；上钩进入战斗、无鱼地点直接退出。通过 `wRepeatFishingRod` bit7 防止重试时重绘地图导致文字窗口闪烁；用户在 `FUI-5.62.82` 连续测试约 20～30 次未见原有闪帧。
- [x] **岸边 SELECT 快捷钓鱼**：面向可钓水域时使用最近一次从 BAG 主动使用且仍持有的钓竿；使用两个存档预留字节记录钓竿和有效标记，兼容旧存档。无记录或未持有时显示 A/B 确认提示；非水面 SELECT 仍为自行车。BAG 和 SELECT 的未咬钩 Yes/No 询问共用非递归循环；用户反馈四组岸边回归测试正常。
- [x] **冲浪钓鱼及换竿**：冲浪时可从 BAG 使用三种钓竿或按 SELECT 使用最近一次选择的钓竿；BAG 用竿允许 `wPseudoItemID=0`，SELECT／重复投竿要求 ID 对应。冲浪投竿不使用陆地甩竿图像，保持 94 帧结果等待；用户反馈冲浪换竿、SELECT、连续询问、战斗返回及陆地回归测试正常。
- [x] **赠竿者重复教学**：三位 Fishing Guru 仅在送竿后重复交谈时教授岸边 SELECT、BAG 用竿和换竿；狩猎地带秘密小屋 HM03 赠送者仅在已获 HM03 后增加冲浪用竿提示。首次领取及拒绝分支不变；三位送竿 NPC 的领取、拒绝和重复对话已按用户反馈测试，满背包分支未单独测试。
- [x] **冲浪上钩反馈**：上钩时以 10 次、每次 3 帧的屏幕 Y 坐标切换表现轻微上下抖动，再显示感叹号；用户反馈观感符合预期。尚无皮卡丘／拉普拉斯／普通坐骑逐个专项及极端 OAM 场景的完整结果。
- [x] **连续钓鱼窗口复用**：已减少连续 Yes 的窗口关闭／重复初始化，并删除首轮多余的 `DisplayTextIDInit` 调用。该源码更改不代表下面的 A/B 衔接停顿已解决。
- [ ] **未咬钩提示确认后的停顿**：“Not even a nibble!” 按 A/B 到“Use the rod again?”之间仍有可感知的延迟；用户比较版本后保留 `FIS-5.62.90`，未确认此问题已修复。
- [ ] **成功钓到鱼后的自动续钓**：目前上钩后进入战斗并结束本次投竿；战斗返回后不会自动询问是否继续，需要重新从 BAG 或 SELECT 投竿。
- [ ] **赠竿者满背包测试**：尚未单独确认背包满时不能领取、腾出空间后可以正常领取以及随后的重复教学。
- [ ] **野外战斗转场偶发异常单帧**：普通野外／钓鱼入战的报告需与既有调色板闪屏区分；当前未对战斗转场源码进行修复。
- [?] **开局提前取得首根钓竿**：尚未决定事件位置、领取方式及与原三位赠竿者的关系；当前未改动游戏逻辑。
- [ ] **按累计钓鱼次数判断赠竿资格**：尚未决定统计口径和各 NPC 门槛；需要避免尚未获得第一根竿时无法累计的情况，当前未实现。

## Party 小图标新增类别：静态核查完成，待实测

- [~] **`ICO-5.62.81` — PureRGB `HUMANOID_INSECT` 双帧图标定向移植**：在此前已验收的38类／208只分类方案上，独立新增第39类图标，仅将飞天螳螂 Scyther、凯罗斯 Pinsir、镰刀盔 Kabutops 的 Party 小图标映射至该类，其余205只保持既有映射。使用 pureRGB OG+ 的两帧原图（重排为本项目 16×32 双帧布局，转换为既有四色灰阶），保留现有逐队员 VRAM 加载、HP 速度分档、SELECT 换位无白闪和命名／交换界面流程。**源码与静态检查完成，仍待用户实机确认**：当前 39 类／208只映射，新增的 3 只改用新类、其他 205 只不变；新 PNG 为 16×32、4 色且两帧不同，按现有流程生成每类 8 Tile／$80 字节素材，指针表为 39×3 字节。清理未发现临时调试代码或需要撤销的测试资源；没有改动旧有图标动态加载与换位引擎，也不在未收到实测反馈时冒称验收通过。仍需验证三只的两帧外观、混合队伍、正常／SELECT 换位、不同 HP 档和菜单／命名返回；通信交换若未测试须单独保留未验证边界。素材来源：Vortyne/pureRGB，`gfx/icons/menusprites2.png` 中 `HUMANOID_INSECT`。

## 地图快捷定位：已验收

- [x] **飞行地图 START／SELECT 快捷定位（FLY-5.62.79）**：SELECT 定位真新镇，START 按 Teleport／黑屏返回共用的 `wLastBlackoutMap` 定位最近登记的恢复地点；只切换地图选中项，不立即传送。用户已在普通城市及特殊地点的宝可梦中心恢复后验证 START 定位正常；按一下或持续按住 START／SELECT 均只响应一次；在当前位置或其他目的地按 A 可正常飞行，按 B 可正常返回，未观察到花屏；通关后的恢复点处理也已测试。恢复地点必须通过宝可梦中心恢复等现有事件更新，不以最近路过的城镇为准。未解锁和异常存档标记不计入本次实测通过范围。
- [x] **普通 Town Map START／SELECT 快捷定位（MAP-5.62.80，已实测）**：与飞行地图统一按键语义：SELECT 定位真新镇，START 按 Teleport／黑屏返回共用的 `wLastBlackoutMap` 定位最近登记的恢复地点，只移动浏览光标，不执行传送。普通城市按对应城市定位；4 号道路宝可梦中心映射月见山、10 号道路宝可梦中心映射岩山隧道在普通地图中的位置；未知恢复地图保持当前选中项。用户已按飞行地图同类场景实测，普通城市与特殊恢复地点定位正常；按下或长按 START／SELECT 均仅触发一次，方向切换及 A/B 退出正常，未观察到花屏或其他异常。最后恢复地点只有经宝可梦中心恢复等原有事件才更新，不记录单纯路过的城镇；未知／异常恢复记录的保护分支未单独列入本次实测范围。飞行地图（FLY-5.62.79）保持原有已验收实现。

## 游戏功能状态与后续计划

> 本节集中记录当前分支各项游戏功能的现状和后续处理方式。`[x]` 包括已实现及采用当前简化方案的项目；未特别注明的条目不代表所有场景均已实机验证。与下方历史看板、Legacy Wishlist 重合的事项，以这里写明的具体目标和剩余工作为准，避免重复开发。

### 已实现／暂时验收（20）

- [x] **切换地点／读取存档后左上角提示当前位置**：地点名称会短暂出现并自动消失；已具备相应显示流程。
- [x] **飞行地图按邻近地点切换**：方向切换以当前选中位置为起点，跳到对应方向的邻近可选地点，而非每次从列表开头查找；普通 Town Map 的额外交互不包含在此项。
- [x] **饮料机快速购买和连续购买**：缩短购买演出，购买后留在商品选择窗口，可继续购买；数量和等待限制另列待办。
- [x] **野外宝可梦之笛唤醒队伍**：在野外使用时可唤醒队伍中所有睡眠的宝可梦。
- [x] **电梯运行等待及光标记忆**：统一使用固定 40 次循环的简化方案，不按楼层差动态计时；楼层菜单保留光标位置。
- [x] **毒粉／催眠粉／麻痹粉不同 PAL**：代码分别按毒／草／电属性选择颜色，麻痹粉有明确的黄色配色覆盖；粒子实际显示颜色尚需在游戏中单独验证。
- [x] **玩家房间电脑使用宝可梦盒子**：取得宝可梦图鉴后，房间电脑提供与普通 PC 一致的存取盒子入口。
- [x] **连续撞墙音效限频**：抑制音效尚在播放时的重复触发，避免短时间内频繁响起。
- [x] **Town Map 的 Start 单次触发**：长按 Start 只响应一次，不会连续触发切换。
- [x] **商店购买后记忆菜单光标**：购买完成后恢复先前的商品选择位置，不重置到首项。
- [x] **宝可梦删除／存取后的列表光标处理**：主要列表上移和光标位置修正已完成，暂未发现可复现的剩余异常；如后续出现具体场景，再单独修复。
- [x] **战斗中从宝可梦选择菜单退回时不闪烁**：下方对话框返回流程的闪烁问题已修复，按完成记录。
- [x] **骨头类招式命中飞行属性目标**：Bone Club、Bonemerang 保留针对飞行属性的特殊命中／属性处理。
- [x] **掉血动画速度按伤害比例分档**：根据单次伤害占最大 HP 的比例调整 HP 减少速度，不再全程采用统一速度。
- [x] **MoveDex 连续切换时光标延迟显示**：切换描述时避免第一下闪现光标，减少未使用招式与已使用招式间切换的视觉差异。
- [x] **首次与后续通关的结尾流程区分**：首次通关播放完整人员名单；再次通关缩短名单环节，直接进入结尾。
- [x] **四天王结束后的队伍恢复**：进入名人堂登记前恢复队伍 HP 等状态，避免保留最后一战的残余血量。
- [x] **红／蓝版本开场宝可梦及叫声区分**：红版显示尼多力诺、蓝版显示尼多利娜，并播放对应叫声。
- [x] **开场性别选择与名字返回逻辑**：先选性别再选名字；名字列表直接取消可返回性别选择，具体名字确认时选“否”仍停留在名字流程。
- [x] **交换宝可梦的服从规则**：按训练家 ID、徽章和等级规则判定，不为新游戏交换的宝可梦设置无条件听话豁免；触发不服从判定不代表必定不行动。

### 部分实现（2）

- [~] **户外连续钓鱼**：BAG／岸边 SELECT／冲浪 SELECT 未咬钩后均可连续选择 Yes，选 No 后重新投竿仍正常询问；上钩入战和无鱼地点不继续询问。战斗结束后不会自动续钓，需要再次从 BAG 或 SELECT 投竿。
- [~] **TM/HM 口袋 Start 快速定位秘传机**：按 Start 可跳到已持有的 HM01；没有 HM01 时不跳转，也不会自动定位其他 HM。待明确是否按当前光标继续循环切换已持有的 HM，以及缺少 HM01 时的回退规则。

### 尚未实现（8）

- [ ] **食梦大叔赠送道具增加展示条件**：赠送前需确认玩家携带／展示指定宝可梦；待确定目标物种及触发检查的交互方式。
- [ ] **饮料机限购与等待机制**：在快速购买、连续留在菜单的现有基础上，新增购买数量上限和等待／重置条件；待确定限额与计时参数。
- [ ] **捕获后提示切换存储箱**：在需要换箱时给出明确提示，可考虑当前盒子已满的情况；待确定触发条件及是否允许在提示时直接选择新箱子。
- [ ] **定点宝可梦捕获后降为指定低等级**：野外定点对战（包括梦幻等）保持各自既定战斗等级；捕获成功后，无论进入队伍还是转存 PC，按该物种的指定低等级保存，不强制全部为 5 级。另有“捕获后统一降至 30 级”的备选旧想法，目前决定暂缓，不据此覆盖按物种设置等级的既有方向。待确定适用物种及目标等级；实现时须同步处理经验值、HP、能力值与直接存箱路径。
- [ ] **Teleport 和 Disable 效果优化**：Disable 改为只能禁用目标上一回合实际使用的招式，不再从其他招式中随机选择；Teleport 的具体优化行为尚待定稿。不要把旧的 Mimic／Disable 通用问题审查误当作此项已完成。
- [ ] **特殊招式的行动顺序判定**：使用特殊招式时，施放方以 Speed 与 Special 中较高值参与同优先级下的行动先后判定；若施放方处于麻痹状态，则只以 Speed 判定。实现前需检查优先度、双方速度比较和其他速度相关交互。
- [ ] **类似火红／叶绿的重复对战器（VS Seeker）**：增加可触发训练家复战的完整道具、使用条件和复战流程；可与现有训练家复战长期规划合并维护，避免重复创建功能。
- [ ] **火焰踢（Blaze Kick）动画素材**：准备火焰踢专用技能动画素材；当前尚无完整的 Blaze Kick 技能实现。待确定视觉参考与本次是否包含招式本体移植；此项不是火焰徽章图案。

### 规则与分布待定（2）

- [?] **丰富摇树遭遇宝可梦种类**：当前树木遭遇表有较多重复物种；需重新设计各区域可遇到的物种、等级和概率。重复表项可能代表权重，调整时必须保留清楚的概率分配，不可直接删重。
- [?] **Snowy 状态下的特殊宝可梦遭遇**：需明确特殊宝可梦种类、可遭遇地点、Snowy 生效条件、出现概率以及版本差异，确定后再实现。

### 暂时搁置／保留原行为（3）

- [-] **摇树动画**：已有尝试，现阶段不继续增加树木摇晃动画；保留现有摇树遭遇功能。
- [-] **杰尼龟叫声尾声爆破音**：原版也有尾声爆音，暂未找到可靠且必要的修复方案，不作为当前待修复缺陷。
- [-] **希尔夫公司顶层楼梯／电梯出口卡位**：维持原版的出口落点行为，不修改。

## 已验收功能与专项后续事项

> 本节用于维护当前游戏功能的验收结论和明确剩余工作。以实际体验反馈决定是否继续开发；源码静态检查只能辅助定位。与下方旧版看板或遗留愿望清单出现不一致时，以本节的具体行为和最新验收结果为准；本节不改变任何游戏实现。

### 当前可接受的功能行为

**战斗规则与 PC**

- [x] 大闹一番等连续攻击在无效／失败时解除锁定。
- [x] 烧伤每回合按当前接受的 1/16、中毒按 1/8 扣血；不再按旧方案统一改为 1/8。
- [x] 训练师战禁用背包道具；战斗方式固定 SET。
- [x] 睡眠首回合必定睡眠；冻结目前按约 20% 自然解冻且不设置回合上限，保留现有可接受方案。
- [x] PC 存取列表的窗口与光标位置保持；满队可进入取出列表，实际取出时才检查。
- [x] 已去除徽章能力加成。

**菜单、文字与操作**

- [x] 使用道具后返回菜单的白屏优化，按当前体验验收。
- [x] Fast 模式瞬时打印、学习装置经验提示仅出现一次、存档显示地图名称。
- [x] 宝可梦中心简化对话、升级学习技能名称显示位置、PC 宝可梦列表翻页。
- [x] 快速保存按现有实际使用方式验收；野外砍树／冲浪／撞树／怪力对话加速。

**画面、音效与地图**

- [x] 电梯固定 40 次等待；撞树闪烁修复与短暂白框修复。
- [x] 精神强念类动画顶部覆盖；指定技能音效已验收。
- [x] 皮卡丘野外冲浪动画、扩展飞行目的地与鬼斯家族 Party 图标。

**技能、道具与其他**

- [x] 龙星群独立动画；分类背包与道具列表翻页。
- [x] 御三家终极招式教学按当前项目实际方案验收，不按旧参数再改。
- [x] TM 背包显示技能名称；START 菜单打开速度优化。
- [x] 设置中可切换金银风格音乐；HP 掉血速度分档。
- [x] 进化石等级不足提示按现有更优方案验收。
- [x] 多段攻击最后一击提示克制关系；Continue 页显示版本号。

### 仍需处理／核查的专项

- [?] **训练师 AI 对非伤害状态招式的识别**：检查早期 AI 的招式效果分类／未知效果处理，确认是否误将催眠、麻痹等变化招式按攻击招式评分；与总体 AI 优化分开核对，不再按 MoveDex 的未知字段处理。
- [ ] **烧伤专属状态动画**：目前与其他异常共享骷髅头表现；调整为可区分的烧伤专属动画／图案，具体视觉方案另定。
- [ ] **训练师 AI 后续强化**：现有评分框架继续保留；换人、道具与招式行动排序及更智能决策等问题，在游戏基本成型后统一处理。候选方向包括某些训练师宝可梦以限定概率在速度较低时抢先行动，以及审查 AI 是否提前读取玩家本回合的换人选择；目前均不实施，未来先明确公平性、优先度和概率。
- [ ] **TM 使用时的冗余文本**：精简使用 TM 时过长的确认与提示流程；不重新改造已经验收的技能名显示。
- [ ] **丢弃道具数量的左右 ±10**：商店和 PC 数量选择已共用快速增减逻辑；普通背包丢弃使用非标价菜单，`DisplayChooseQuantityMenu_` 仅对 `PRICEDITEMLISTMENU` 允许 Left/Right，需为丢弃场景补齐 ±10 并保留 1～最大值夹取。
- [ ] **闪光宝可梦入场采用金银风格闪烁**：现有闪光入场特效不等于已达到目标；按用户实际视觉反馈，仍需专门修改并验收。
- [ ] **圣安奴号增加恢复宝可梦的护士**：在合适船舱新增护士 NPC、对话和恢复队伍的脚本；目前未加入。
- [?] **进化后立即学习指定招式的机制**：参考 Evolution Moves 的专用学习规则；当前未发现 `EVOLUTION_MOVE`／`LearnEvolutionMoves` 实现。需要先决定是否移植、哪些宝可梦使用，不把普通等级学招式表当作已完成。
- [ ] **非战斗场景更换招式顺序**：战斗技能菜单已有 SELECT 交换位置与 PP；用户想增加类似金银版的非战斗招式排序交互，尚未完成。
- [ ] **游戏大厅／对战设施的挥指大赛**：以后新增独立活动、参与入口与专用规则；目前没有相应赛事流程。
- [~] **Transform 手动招式同回合使用复制招式（TRF-5.62.209，按已测范围收口）**：当前具备玩家选复制招式／敌方续执行主路径，TEST-214 视频记录了部分复杂镜像与画面缓存修复；TEST-215 用户确认 B 在第二菜单无效、普通菜单 B 正常。未完成全量 Red/Blue/MAP、Link 双端、精确 PP／全部异常边界，不把有限实测写成全面通过。
- [ ] **TM 学习列表增加 Learned 标签**：在 Able／Not able 之外，对已经学过目标招式的宝可梦显示 Learned；当前只有已学判断，未见这一标签的完整显示分支。
- [ ] **吼叫／瞬间移动／吹飞的对战效果与 -6 优先度**：保留已有多档优先度框架，补齐三招的 -6 行动顺序、训练师战效果及相关失败／换人边界。
- [x] **怪力推动岩石的局部视觉反馈（源码实现 REF-369L）**：城都用原版 Gold 两帧烟尘素材及非阻塞精灵叠加，推动石头本体不再切换全局调色板；关东保留原有位移动画但关闭全局 `rOBP1` 闪烁。REF-369N 已修正为 Gold 原版四个象限的 16×16 局部烟尘 OAM（此前单 OAM 项是实现错误），不改变其他石头的图形状态。**[ ] 待验收**：REF-369R 源码增加独立的第二烟尘槽与落洞隐藏后约 60 显示帧保留；原版精确时序／多次连续推动、关东各地图、ROM／MAP 与手机对比，尚不能标记整个视觉效果已最终验收。
- [?] **持续束缚攻击后续回合的克制音效**：核实火焰旋涡等每次后续伤害是否保留“效果拔群／不太有效”对应音效；用户不确定以前是否修过，应先复现再决定是否修改。
- [?] **部分宝可梦在特殊半屏画面下被裁切**：用户描述部分宝可梦（如小火龙）移动到屏幕一侧后出现图像缺失；原记录提到孵蛋，但现象来源可能是其他半屏战斗演出。先确认触发动作与复现方法，再定位 OAM／背景裁切。
- [ ] **战斗中宝可梦被击倒后的状态查看**：强制换人界面目前只能选择下一只上场，无法查看候选宝可梦状态；需要新增状态入口，并确保返回后仍处于强制换人流程。

### 暂缓／候选方向

- [-] **愤怒 Rage 招式重设计**：现有机制较弱；未来可能替换整个招式并移除复杂的增攻特殊效果，当前不动。
- [-] **三重攻击效果整理**：不再以“解冻目标”为目标；正确意图是约 20% 概率在烧伤／冻结／麻痹中触发一种状态，当前暂不改。
- [-] **START 一键整理背包**：分类背包已完成；以后可考虑增加专门整理快捷键，现在不做。
- [-] **文字自动滚动**：已有若干个别窗口修正；以后发现具体遗漏场景时再单独修改，不进行一次性全量改造。
- [-] **玩家宝可梦 DV 提升至最大值的剧情机制**：不要求所有宝可梦出生时就是最大 DV；可能通过 NPC 或剧情给予提升到最大值的机会，是否增加待定。
- [-] **特殊训练师专属道具攻击加成**：将来再研究电珠／金珠／骨棒与指定训练师皮卡丘／喵喵／嘎啦嘎啦攻击加成，现阶段不改。
- [-] **候选新招式：重磅冲撞与剧毒种子**：两招目前没有加入，暂不排期。
- [-] **候选新招式：钛晶技能、硬撑、钢拳双击**：尚未决定是否加入；如决定加入，需另定效果、动画及学习范围。
- [-] **训练师 DV 与按等级分配努力值**：原有训练师 DV 框架存在；按等级分档 Stat Exp 等强化规划统一纳入训练师增强专项，规则未定。
- [-] **ROM 扩展与金银地区地图**：扩展到 2MB 并加入额外地图属于长期可行性方案，不纳入近期开发。
- [ ] **宝可梦图鉴／信息页的正背面切换（旧暂缓已由新要求取代）**：2026-10-13 用户改为要求图鉴详情内 START 向后切换已发现地区形态、SELECT 显示当前宝可梦背面；具体设计与验收见下方地区形态图鉴专项 TODO。不是已实现功能。
- [-] **不明确的上下翻页旧构想**：目前没有可验收的独立定义，不实施。
- [-] **学习装置获得难度**：暂时沿用现行获得条件；未来确定更高门槛后再安排。
- [-] **新游戏优先打开 Options**：用户明确暂不修改。

## 补充功能验收与后续专项

> 本节仅记录新增的游戏功能结论、现有专项的新边界及仍需完成的具体工作。已有功能按实际验收为准；未实现与暂缓事项不混用。与前面已有专项重复的要求，优先在原专项中补充，不重复排期。未注明实机覆盖范围的 `[x]` 只表示该功能按当前反馈接受。

### 已完成／当前方案已接受

- [x] **训练师派出宝可梦提示自动继续**：`Send out` 等提示后自动滚动至对方宝可梦名称，不再要求额外按键继续；按现有体验验收。
- [x] **打雷／地震对飞空、挖洞状态的特殊判定**：打雷可命中飞空目标；地震可命中挖洞目标并按现有加伤规则处理，保留目前类似金银世代的实际行为。
- [x] **临时调用的招式仅记录为见过**：Mimic、Mirror Move、Metronome 临时调用的招式按当前 MoveDex 的 Seen／Use 规则验收，不把临时使用等同于永久学会；本项已确认符合预期，不因旧静态核查中的实现路径差异重复开启待办。
- [x] **阻止已经变身的宝可梦再次成功变身**：Transform 检查已有变身标志并转入失败路径；与“变身同回合使用复制招式”属于不同事项。
- [x] **支持删除 HM 招式**：现有遗忘招式流程允许移除 HM，不再额外禁止；保留原有删除交互。
- [x] **战斗外招式用途的描述**：MoveDex 已覆盖居合斩、飞行、冲浪、怪力等野外用途说明，无须另起一套重复页面。
- [x] **背包道具与技能的简短说明**：道具及对应 TM/HM 均已有描述显示，按现状验收；学习技能界面的详情快捷入口另列。
- [x] **真新镇向南通行的既有路线**：初始地区能够向南进入 21 号水路并通往红莲方向，按用户当前体验验收；与“另增居合斩解锁的草地”不是同一要求。
- [x] **START 菜单保留上次光标位置**：关闭／重新打开菜单时恢复之前的选择位置，不与商店购买光标记忆混为一项。
- [x] **高音招式表现沿用已定版方案**：现有独立动画和音效方案已取代旧“三声”构想，不再按旧方案修改。
- [x] **Normal Patch 发布方案已处理**：按现有发布流程的用户验收结论保留，不再单独安排移除工作；不将其误写成删去全部 Normal 游戏构建。
- [x] **MoveDex 字母／数字字模已推送 GitHub**：字模同步由项目维护者明确确认完成；无需再列为待上传项目。

### 待完成／待确定的游戏功能

**战斗与招式**

- [ ] **被击倒后显示正在等待的对方宝可梦**：强制换人时除了允许查看己方候选宝可梦状态，还希望提示当前对手的宝可梦名称／等待对象；尚未确定文字位置、出现顺序与取消返回方式。与“被击倒后查看状态”是两项独立交互。
- [?] **战斗选招与学习招式时显示更多信息**：MoveDex 已能查看招式数据，但希望在战斗和学习招式时直接查看威力、命中率、属性、效果等；入口与布局尚未定案。目前未实现该目标交互。
- [?] **强力 TM 的最低学习等级**：现有学习资格主要由兼容表决定；是否增加强力 TM 的等级门槛尚未决定，需先定义 TM 名单、等级要求及失败提示，再进入开发。
- [ ] **宝可梦／招式的金银风格搜索**：为图鉴或 MoveDex 设计搜索或筛选入口，支持找到指定物种／招式；输入方式、未发现时反馈以及排序需要设计，目前尚未加入。
- [ ] **技能学习界面直接查看当前招式的 MoveBox 详情**：学习招式过程中按 START 打开当前招式详情或 MoveBox，返回时保持原来的学习选择与光标；这是同一个交互需求，不拆成两个重复待办。

**菜单与操作**

- [x] **冲浪状态下按 SELECT 钓鱼**：使用最近一次从 BAG 主动选择且仍持有的钓竿，支持在冲浪状态从 BAG 直接换竿；沿用原文字、音效与遭遇表，省略陆地甩竿图像。用户反馈 BAG、SELECT、连续询问、入战返回及陆地回归测试正常。
- [-] **历史方案 `INT-5.62.133` — 有 Continue 时自动跳过 Mateo**：曾按旧要求实现并测试，现被 `MENU-5.62.139` 的“每次启动均显示 Mateo”正式取代；启动 SRAM 只读判断已移除。历史审查见 `docs/INTRO_MATEO_CONTINUE.md`，以本文件顶部最新定稿记录为准。
- [ ] **开场多个画面按 START 直接进入 Continue**：在允许的开场／标题阶段按一次 START 可直接进入已有存档的 Continue 页面；需明确可跳过的画面、无存档时的回退规则及输入防重复处理。

**图像与音效**

- [x] **`ANIM-5.62.113` — 恢复旧版已验证的宝可梦普通／异色 PAL（用户已确认视觉效果）**：按旧版 `704ddd0`、`071a26d` 的配套 PNG／PAL 关系，恢复仙子伊布、多边兽Ⅱ、波克基古、自爆磁怪四种普通物种，以及洗翠卡蒂狗／风速狗／霹雳电球／顽皮雷弹、伽勒尔蛇纹熊／直冲熊／双弹瓦斯、帕底亚肯泰罗火炽种八种地区形态，共 **12 种、21 组普通／异色 PAL**；只有与旧版不同的颜色被替换。普通蛇纹熊／直冲熊保留既有棕色系；PC18 追加的 18 种形态及伽勒尔呆呆王未改。用户已检查并认可本轮配色结果，**不等于本轮已独立完成 ROM 编译、战斗全部场景或存读档测试**。此次收口不再修改图片或 PAL 数值。

- [~] **`ANIM-5.62.110` — 从 RPP EXPN 1.0 恢复所选宝可梦正背战斗图**：按用户导出的 57 种选择清单，只对选择“替换普通图”的 45 种按正／背独立选择恢复旧项目素材；逐像素相同的面不重复覆盖。磁怪和狃拉旧正面由 6×6 改为 7×7，物种头通过 `pic/bmon/*.pic` 首字节获取图像尺寸，保留原获取方式，不写死当前尺寸。其余技能／属性／进化／遭遇及已有阿罗拉形态不动。**状态**：已执行静态图片规格和文件映射检查；尚未编译 ROM，也未在合并后实机验收战斗图位置与配色。
- [~] **`ANIM-5.62.110` — 独立保存 9 种地区形态正背素材（未接入游戏）**：洗翠卡蒂狗／风速狗／霹雳电球／顽皮雷弹、伽勒尔蛇纹熊／直冲熊／双弹瓦斯／呆呆王、帕底亚肯泰罗火炽种候选，共九组独立 PNG，均不覆盖普通图、不修改既有地区形态引擎或 ROM 引用。旧项目的地鼠、三地鼠和隆隆岩已经与当前阿罗拉正背图逐像素一致，故不复制。**下一项独立工作**：确认新增形态的名称／属性／进化／技能／调色板和获取方式后，再单独接入表驱动地区形态数据与战斗／图鉴图像，并实机验收；本版本只是图片素材预置，不能作为新地区形态已经可在游戏里使用的证据。

- [ ] **部分宝可梦背面图的垂直位置校正**：使全身可见、特别是初级形态的背图在战斗背景中更协调；优先查看超音蝠等案例。需逐物种决定偏移，不直接批量移动，参考截图尚未提供。
- [ ] **低 HP Danger 警报三声后渐弱**：希望低血量警报鸣响三声后，声音逐渐降至原音量的一半；警报节奏、渐弱时长及与 BGM／命中音效的共存应统一验收。它不同于现有的低血量最后命中音效异常问题。
- [ ] **Sucker Punch 施放者前倾与归位**：现有出招动画已经完成，尚未加入施放方宝可梦在攻击前前移、命中结束后回到原位的本体姿态反馈；应先明确双方图像的位移方向和失败时是否播放。

**地区形态专项（`ANIM-5.62.111`）**

**地区形态图鉴专项（当前 `DEX-5.62.121`，按新存档推进可见解锁）**

- [~] **第一阶段 S1：形态位表与读写底座已接入，用户已做初步测试**：当前 `DEX-5.62.114` 固定 80 个独立形态身份（38 个涉及地区形态的物种的普通形态 + 42 条地区形态），Seen／Owned 各占 10 字节；新游戏清零，在现有保存区复用 20 字节；208 个物种图鉴计数维持原状。当前尚未把遇敌、捕获、赠送、进化或交换事件接入新状态，也未改变图鉴形态切换和精灵球显示，所以用户测试时观察到与旧版几乎一致是符合本阶段范围的。用户仅反馈已测试、外观未见明显差别；不据此宣称所有内部读写、存档边界已经逐项实测。**当时的 S1 验收清理仅补维护文档，不改功能 ASM／游戏版本。**
- [x] **S1.5 地区形态存储容量扩展（`DEX-5.62.115`，用户完成基础回归）**：Seen／Owned 保存容量由 80 个身份扩为 128 个，0–79 编号不变，实际登记仍为 38 普通 + 42 地区；复用主存档空闲的 12 字节，没有已用字段移位，不考虑旧存档迁移。用户用新游戏测试了常规战斗、野外遇敌、打开 PC、地区形态小拉达存入 PC、重启读档取出保持形态及彩色显示，均未发现异常。**这只证明这些游戏路径没有观察到问题，不代表尚未调用的 80–127 位读写、地区 Seen／Owned 登记经过实机验收。**
- [~] **S2-A 实际战斗的地区形态 Seen 登记（`DEX-5.62.116`，用户已做基础测试）**：在 LoadEnemyMonData 已完成敌方原始形态解析并设置物种 Seen 后，为实际野外或训练家战斗的 Species + Form 设置独立 Seen 位；不在预览、非战斗赠送建档等路径置位；链接对战沿用原有跳过入口。保持原 208 物种计数及所有形态 Owned 不变，不修改图鉴 UI。重复载入同一敌方形态可重复置位但不会重复计数。用户已经测试该版，未报告可见问题；后续 DEX-5.62.117 的小拉达图鉴实测已覆盖形态 Seen 在界面中的解锁行为，其他物种／获得入口不能据此视为全量验收。
- [x] **S2-B + S3 首个可见闭环（`DEX-5.62.117`，本阶段主要场景已实测验收）**：成功捕获野生宝可梦时为实际形态记录 Owned（并设置 Seen），代码路径覆盖入队与满队直接入箱；后者在 117 当时尚未专项实测，119 阶段用户已补测成功。图鉴首次选择已见形态，START／SELECT 跳过未见形态，身高、体重、描述和基础能力按当前形态 Owned 解锁。用户已实测：只捕获阿罗拉小拉达仅解锁阿罗拉形态；随后遇见普通小拉达先显示已见，捕获后再解锁普通形态；普通形态已见时默认优先显示普通形态，用户认为稍显奇怪但**没有要求修改**。用户又实测波波 ↔ 阿罗拉小拉达、阿罗拉小拉达 ↔ 伽勒尔蛇纹熊两组详情上下切换，未见形态／资料残留；对未见普通形态按 START 不能预览。代码复核的三个疑点（原有 ret 控制流、跨物种 wPokedexViewForm 清零、形态遍历的 D 寄存器）均未发现确定错误；这不等于所有隐藏路径均已实测。保留 208 物种计数和原图鉴精灵球图标；不迁移旧存档。
- [~] **S4 列表形态收集精灵球（`DEX-5.62.119`，用户已完成核心实测，部分边界待验）**：图鉴列表按当前物种全部已登记固定形态身份检查 Owned；没有形态捕获不画球，只捕获部分显示独立的中性灰球，全部捕获使用现有彩球；没有地区形态的物种保持物种 Owned 判定。逐行重绘只设置球所在 BG 属性格（Red++／Blue++ 都复用现有 `$72` 球图块，Blue++ 其他 UI 仍保持原有蓝色主题）。`DEX-5.62.118/S4-001` 曾由用户编译到链接阶段，因新增全局标签改变 `.missing` 作用域而报 Unknown symbol；`DEX-5.62.119/S4-002` 改为作用域内的 `.slot`，同时修复无地区形态物种的跨 Bank 位表指针传参。**119 用户已能进入游戏并实测主要行为**：普通波波捕获后彩球、阿罗拉小拉达单独捕获后灰球、普通和伽勒尔蛇纹熊都捕获后彩球；队伍满 6 只后的成功捕获直接入 PC，图鉴能够更新；图鉴上下切换未发现异常。119 当时第二种蛇纹熊捕获后没有再次自动弹出图鉴页；此问题已在 121 修复，新增形态首次捕获弹出已获用户核心实测确认。**尚未专项验收**：多于两形态的喵喵／肯泰罗、图鉴多个刷新入口、另一游戏版本／非 CGB、在 119 环境保存读档；野外 HUD 的逐形态已捕获标记已在 120 由用户验证，不再列作 S4 未测。不推定用户已提供完整 ROM 构建日志。
- [ ] **后续完善／未覆盖验收**：赠送、进化、交换的独立 Seen／Owned 登记；地区形态研究统计。新形态名单与玩法资料均未定稿。满队**直接捕获入箱**已由用户在 `DEX-5.62.119` 新档实测能够更新图鉴，非当前报告范围的其他获得入口、更多地区形态组合仍未覆盖；下阶段按涉及路径做针对性测试，不重复要求无关 PC／彩色回归。
- [x] **S5 野外敌方 HUD 逐形态小灰球（`DEX-5.62.120`，用户已验证普通／地区形态球状态）**：`color/draw_hud_pokeball_gfx.asm` / `EnemyHUDHAX` 改为向浮动 ROMX 的 `RegionalDexWildHUDOwnedTest` 询问**本次野外敌方真实 Species + Form** 的 Owned；已 Owned 仍显示原 `$E9` 小灰球，未 Owned 明确清除旧球图块；无独立地区身份的普通物种回退到原物种位，其他战斗类型不使用此标记。按 `wEnemyMonSpecies2` + `wWildEncounterFormMarker` 解码原始形态，不以变身后的 `wEnemyMonForm` 判断；无效非零标记不当作普通形态。**图鉴列表三态、球尺寸／颜色和现有 PAL 均不改**。用户反馈 120 的实际普通／地区形态小球独立判定正常；旧版变身专项已测，121 不改变身实现，因此不重复要求变身回归。
- [x] **S6 首次捕获新形态自动展示该形态图鉴（`DEX-5.62.121`，用户确认核心行为通过）**：用户要求普通／地区形态不论捕获顺序，每个形态首次捕获均弹出对应详情，重复捕获同形态不弹。新代码在捕获专用重载之前读取原始 Species+遭遇形态标记的 Owned，暂存到 `wPokedexViewForm` 临时字节，仍按原时机登记形态 Owned；再将 208 物种级 Owned 置位，并以暂存的独立形态捕获前状态决定是否弹出。图鉴原有外部入口已经从重载后的 `wEnemyMonForm` 选择本次形态，不更改默认形态排序。**用户已实测确认：此前尚未 Owned 的另一形态在成功捕获后会进入图鉴，核心缺口已修复。** 本轮反馈没有单独说明重复捕获已 Owned 形态是否不弹窗，也没有逐一确认不同形态详情内容及全部捕获顺序，保留为有条件再检的边界，不要求为此重复整套回归。此前已验收的变身、HUD 小灰球、PC 入箱无需重测。
- [ ] **S6 边界留存（非本轮必测）**：若后续恰好再次捕获已 Owned 的同一形态，可确认是否不重复弹出；如出现弹窗显示不是本次实际捕获的形态，再针对性定位。当前无反例，不要求额外准备变身或重复捕获的整套测试。
- [ ] **图鉴详情 START／SELECT 新按键方案**：按用户 2026-10-13 新要求，将 **START 设为向后／下一个已 Seen 的地区形态循环切换**，不得预览未 Seen 形态；将 **SELECT 设为查看当前 Species + Form 的背面图**，可在正面／背面间返回。现有 `engine/menu/pokedex_info.asm` 是 START 后一形态、SELECT 前一形态，此项需要回收 SELECT 绑定，并确认图鉴详情的内部／外部调用、不同形态素材、异色和翻页显示互不残留；不能影响图鉴列表本身 SELECT 叫声和 START 地区入口。尚未修改 ASM，也未实测。
- [ ] **S4 余下最小验收**：同物种普通／地区形态分别捕获前后确认图鉴独立资料权限、两形态完整收集状态；图鉴列表滚动、进入详情后返回、退出重开及保存读档，确认灰／彩球刷新无串色；未来有条件再验喵喵／肯泰罗多形态与 Blue++／非 CGB。野外 HUD 逐形态捕获球已在 120 完成用户核心实测，不再作为此项待验。
- [ ] **新增形态必须易于维护**：当前 42 条只是阶段性规模。固定 `Species + Form` 对应持久槽位，不以描述符表的排列位置或某次代码重排确定存档位号；增补时审查正常与地区身份的唯一性、位容量、初始化、统计边界、存读档和描述符覆盖范围。具体说明见 `docs/REGIONAL_DEX_114_STAGES.md`。

- [~] **洗翠／伽勒尔／帕底亚 9 种地区形态框架（源码已接入，尚待验证）**：沿用既有 Species + Form 机制，为洗翠卡蒂狗／风速狗／霹雳电球／顽皮雷弹、伽勒尔蛇纹熊／直冲熊／双弹瓦斯／呆呆王及帕底亚肯泰罗火炽种登记 9 条描述符、独立完整头数据、升级／进化表、调色板、正背图及 BANK 引用；复用 `ANIM-5.62.110` 已保存的 18 张 PNG。8 个野生入口按地图／遭遇槽位分配，没有替换整个物种，其他槽位仍可生成普通形态；已有 15 种阿罗拉形态不动。当前仅完成源码接入及静态引用／补丁回放检查，**未完成 Red／Hard ROM 链接或实机验收，不能视为已正式完成**。
- [ ] **九种新增地区形态的剩余占位资料统一定稿**：`ANIM-5.62.111` 首次接入时的玩法资料均为占位；后续已在 `5.62.112` 校正 Special 总和与图鉴体型，并在 `5.62.113` 用旧版已验证 PAL 恢复其中八种形态的普通／异色配色（**伽勒尔呆呆王未改 PAL**）。这些已核对字段不再笼统标为待修；**其余属性／四项种族值分配、捕获率／经验／成长曲线、升级招式、TM／HM／导师兼容、进化条件及形态继承、图鉴分类与描述、野外地图／等级／遭遇槽位／出现率仍为占位**，须后续逐项确定。补齐的 9 个 `*_CATCH_RATE` 只是沿用普通物种数值的符号别名，不代表地区捕获率已定稿。
- [ ] **进化链与获得方式后续补齐**：当前只有既有物种可表示的地区形态进化规则，伽勒尔直冲熊缺少堵拦熊物种，暂不新增不存在的进化目标；九种形态的野外产出地点和概率均为临时安排，实际分布、获得渠道和同地图普通形态共存比例以后统一确认。
- [ ] **ROM、BANK 与游戏路径验收（仍未完成）**：此前链接器报 `Slot Machine Tiles 2` 无法放进 `$34`，参考旧 `rppred.map` 已把原本可跨 bank 访问的类型相克段、老虎机第二组图块、宝可梦笛唤醒与 Route20 分类器迁到 `$30`，地区形态描述符与同 bank 数据仍放 `$34`；又按已有阿罗拉写法补齐 9 个未定义的 `*_CATCH_RATE` 常量。**迁移后尚无新的成功链接结果**，应在用户环境用匹配 RGBDS 的 `make map` 检查 Red／Hard 两版并复查新 map；再测野外普通／地区形态同场出现、捕获、队伍／PC 存取、读档、进化、图鉴、正背图与异色调色板。以上均不标记为已通过。

**地图与剧情**

- [ ] **黄版火箭队剧情融入主线**：在现有火箭队事件基础上补入黄版特色故事；需先确定追加 NPC、地图、章节、对话和事件触发条件。
- [ ] **模仿少女镜像队伍对战**：以后新增与模仿少女对战并使用玩家相同宝可梦的功能；对战触发条件、复制范围、队伍顺序／等级等规则尚未确定。
- [ ] **真新镇南侧增加居合斩解锁的草地**：新增可供较早获得宝可梦的草地区域，使用居合斩障碍控制到达时机；不要与现有向南通往红莲方向的道路重复理解。
- [?] **红莲岛早期抵达后的道馆／建筑进入与难度控制**：若玩家从真新镇南行提早抵达红莲岛，需要确定道馆及相关建筑的进入条件、所需徽章，以及是否使用低等级队伍；当前尚无明确的等级切换规则，先制定设计再开发。

### 暂缓／保留候选设计

- [-] **统一招式威力、命中率和其他特殊效果的平衡**：待招式全集确定后集中调整，不对未指定的招式擅自修改。
- [-] **降低 Special 能力的附加效果概率**：这里特指初代单一 `Special` 能力被降低的附加概率，不泛指攻击、防御或所有能力下降效果；曾考虑降至 10%，但适用招式及当前值仍待确定，按用户决定暂缓，不将旧概率表的其他能力条目当成此项错误。
- [-] **训练师 AI 的额外先手能力及换人预判审查**：未来可能允许部分训练师宝可梦以一定概率不按常规速度顺序先攻，或检查 AI 是否读取玩家当回合换人信息；当前全部 AI 相关增量不排期。
- [-] **MoveDex 属性图标分层合成**：未来可考虑底图圆框与属性形状独立组合，现有完整图标方案继续使用。
- [-] **按当前场景重排背包可用道具**：保留隐藏不可用道具或将其移到末尾的想法；当前分类背包和常规光标逻辑不改。
- [-] **通过事件切换 Normal／Snowy World**：现有世界状态可用于显示和模式切换，但尚无明确的剧情事件方案，暂缓设计。
- [-] **常磐森林北侧独立草地区域**：专属地图／遭遇分布尚未定案，现阶段不添加。

> ROM 空间清理和删除低价值功能的原计划已取消：当前空间不是瓶颈，无需再追加瘦身任务。网页存档编辑辅助工具属于独立工具，不加入本项目开发待办。

## 分类任务看板（从 HUR-5.62.32 开始逐补丁维护）

> 用途：以后新窗口先看这里，就能按**类型 + 状态 + 顺序**判断哪些已移植、哪些还没改。下面的 `Current RPP Roadmap` 和 `Legacy Upstream Wishlist` 保留原来的详细背景；旧条目的 `[x]` 仅表示原文所述功能已存在，不自动代表本次用户实机测试过。
>
> **固定流程：一次只处理一条补丁 → 静态审查 → 用户运行测试 → 单独交付该补丁的验收 TODO 和提交日志 → 用户确认并提交 → 再单独交付下一项功能。** **不得把上一项验收与下一项功能补丁打包交付。** 分类用于查找，合并仍按①～⑩执行，不能按分类随意调整依赖顺序。
>
> 当前情况：**①～⑩已依照用户反馈完成本轮移植与验收；⑩最终保留 `VTC-5.62.51`（原始移植 `c0cf8a93`，从 `SUB-5.62.42` 进入伏特攻击动画专项），保留5×5／6×6／7×7动态目标中心、第一道中心释放、中间三道全屏横扫、第五道中心收束以及双方镜像高度。用户提供51版与52版对比视频，认为延长首尾停顿改善不明显，明确选择51版并确认已撤销52版；52版仅是临时对照，不纳入正式版本或本次补丁。⑦缩小 +2 回避仍保持，Stomp／Body Slam 反制另列长期待办；⑧电推麻痹概率等少见边界未逐项确认；⑤部分数据项目仍只有静态核对。低血量 `Danger` 报警后最后命中音效异常已由用户指出，可能影响多个技能，保留后续公共音效专项，本次不修复。此次仅更新 TODO 和准备提交日志，不改动画代码／版本、不编译 ROM；Git 提交由用户自行完成。**

> **动画逐次移植（第 5 次，正式定版）**：基于 `ANIM-5.62.77`，独立合入 `d825f292`（原 `DK-5.62.66`）的 Draining Kiss 七锚点、双波浪、妖精属性色与 Absorb 吸收／返回衔接。正式版本号 `ANIM-5.62.78`；此前高音、Lovely Kiss、伏特攻击、飞天／冲浪／队伍图标不回退。源分支用户明确选用 66 版外观，64／65／67／68 试验方案不纳入现行实现；如有具体画面反馈，另行修订。

### 动画类（Animation）
- [x] **`ANIM-5.62.151` — 毒击 Quick Attack 独立动画移植收口**：从 GUNK `74e3492c` 移植消失／速度线／回场、Shadow Punch 式预加载；独立 `$61` 灰白 16×16 小 HIT、`SFX_BATTLE_1B` 刺击音效及 **8 帧 HIT＋1 帧清场＋10 帧过渡**，保留 `$46,$5B,$14` 毒液与 Acid／Sludge 轨迹。**用户确认本次已进行 151 动画游戏测试，随后要求收口；未逐项说明双方朝向、低血量音效以及 Quick Attack／Shadow Punch、Acid／Sludge 回归结果，故不写作全部场景通过。** 150 已经独立审查的毒击 `77/256` 普通中毒概率本次代码未修改，用户不再重复抽样；概率未获新的实机专项验证。本环境只做静态及补丁回放检查，未编译／链接 ROM 或核实 MAP；本项不新建专项验收文档。
- [x] **`ANIM-5.62.109` — 双针（Twineedle）双向对称粗针与独立双轨动画**：在 `ANIM-5.62.98` 主线上为双针增加专用浮动 ROMX 动画，使用独立 `gfx/twineedle_projectiles.png` 生成 8 个 OBJ 图块，两套 16×16 粗针分别朝右上、左下，沿金银版式 2:1 斜线对称布置两条相距约 13.4px 的轨道；飞行 20 帧，命中时在两条轨道各绘制一个亮点（4 帧）。我方按敌方 5×5／6×6／7×7 前图尺寸分别选取命中中心，敌方使用反向轨迹命中我方后图。Twineedle 仅替换技能本体动画调用，继续走通用逐击受击反馈；保留 `ANIM-5.62.97` 敌方多段短横震、`ANIM-5.62.98` 双针逐击中毒／替身保护及其他招式素材与音效。**用户反馈**：此双针方案的相关场景已经实测；本次从独立补丁移植到主线后完成源码和资源静态核对，未额外编译 ROM 或重新运行模拟器，不把移植后的独立验证写作已完成。
- [x] **`ANIM-5.62.92` — 聚宝功金币旋转投掷与音效正式定稿（延续 ANIM-5.62.85）**：复用 RPP 原金币 `$4B/$4C` 生成的旋转素材，双方沿同一路径正向／倒序进行 18 帧斜向投掷，每 2 帧切换姿态；按敌方 5×5／6×6／7×7 尺寸定位中心，保留 6 帧 HIT 及 `$52` 原 7 段／35 帧平滑旋转弹跳。飞行改用金银版 `GSSFX_PAY_DAY_RAZOR_WIND`，命中改用 `GSSFX_PAY_DAY_COIN` 双脉冲金币音效，不再叠加 Pound；命中前恢复共用 OBJ `$6D/$6E` 图块，不新增 WRAM 或复制音效序列。用户已明确确认现有演出与音效定稿，撤销原“命中后弹跳衔接”和“抛出及命中音效”两项后续优化 TODO；不采用 3 帧 HIT 试验。
- [x] **`ANIM-5.62.96` — 种子机关枪（Bullet Seed）动画移植**：从 GUNK `81554630`（源分支 `ANIM-5.62.92`）适配至聚宝功主线，在原 Barrage `$8C` 槽改为草系 2～5 次连击；每段独立发射十颗绿色种子，间隔 5 帧、飞行 20 帧、飞散 16 帧，沿用现有 Energy Ball 圆环图块与敌我方向锚点。保留聚宝功专属 PAY_DAY 入口／金币音效和原有其他动画。多段受击短横震单独在 `ANIM-5.62.97` 移植，种子本身轨迹和命中音效未改；**待回归**：Substitute 特殊场景；本主线未进行模拟器验收。
- [x] **`ANIM-5.62.97` — 全局多段攻击逐击短横震**：移植 GUNK `b470046a`（源 `ANIM-5.62.93`），在通用 `PlayApplyingAttackAnimation` 路径按敌方多段招式效果和 `AttackingMultipleTimes` 判断每击短横震（B=2），含 Double Kick、Twineedle、Bullet Seed 等；原招式覆盖表搬到浮动 ROMX，保持普通招式与聚宝功自身震动／音效。**证据范围**：源分支用户曾观察多招式正常，本主线未执行模拟器复测；Substitute 被击破后的反馈待专项确认。
- [x] **`ANIM-5.62.78` — Draining Kiss 七锚点双波浪及吸收定版**：来源 `d825f292`／`DK-5.62.66`，专用 `$39` 七锚点、我方与敌方独立末三段 OAM 轨迹、妖精属性调色板，衔接原有 Absorb `$21` 收缩与 `$22` 返回；末端帧采用两帧停留而非额外曲线移动。保留普通 Lovely Kiss 的 `$12` 九锚点双波浪，高音及其他招式不改。源分支比较后选用66版效果，本次对照源提交指令、位移数据、动画入口和配色恢复，按正式版本记录；出现问题再按反馈另行修改。
- [x] **`ANIM-5.62.77` — Lovely Kiss 近大远小双波浪定版**：来源 `d8ee44ec`／`LK-5.62.62`。9个原X锚点和8段原时序保持；专用OAM逐关键点Y偏移 `0,0,-3,-1,-2,0,+4,+4,+1`，近波由约32px加深至35px、远波从32px收敛至26px，末端Y=49；保留查表变速、远侧波峰浅弧与末端离场。已核对源码、动画入口和原提交说明，按正式版本定稿；后续发现具体问题再调整。
- [x] **`ANIM-5.62.76` — Lovely Kiss 位移节奏迭代**：来源 `6cfbb95a`／`LK-5.62.61`，6对(Y,X)位移查表、波峰浅弧、速度分配已引入；作为第4次定版的前置提交保留，不是单独的最终视觉方案。
- [x] **`ANIM-5.62.75` — Lovely Kiss 逐帧轨迹基础**：来源 `b145d3e5`／`LK-5.62.58`，专用OAM轨迹和9个原锚点保留；作为历史可回溯的独立增量提交。
- [x] **`ANIM-5.62.74` — Hyper Voice 双环**：来源 `5c2cc45e`／`HV-5.62.54`，金橙双圆环、延迟回声、独立ROMX渲染器已接入，原主线功能维持。

- [x] **① `HUR-5.62.32` / `32b5022c` — Hurricane（暴风）**：独立风柱、持续风线、Thunder 音效、双向演出和受击反馈已移植；**用户反馈已运行测试，暂未发现明显问题**（2026-10-08）。尚无逐项测试清单，不把各测试场景写成分别通过；以后若复现异常再重开。
- [x] **② `SP-5.62.33` / `2c3b12a8` — Sucker Punch 专属动画与 Dark 命中配色**：仅动画、音效与配色的独立移植；**用户反馈已运行测试，暂未发现明显问题**（2026-10-08），未提供逐场景测试清单，不推定各项均独立通过。② 提交日志已准备；是否完成 Git 提交，以用户自己的仓库为准。现代失败判定仍属于③。
- [x] **⑥ `SW-5.62.37` / `75ac4ff2` — Steel Wing（金属翼）金银版动画**：已单独移植并完成本轮用户验收（2026-10-08）。复用 Iron Tail 的 Gold/Crystal Metallic 开场，跳过铁尾 Wobble/HIT_BIG 后半段，恢复场景后接 Wing Attack 的三组 closing pairs；使用钢系配色。增加敌方出招后的竖震反馈及 BG0 顶行预清理；保留原铁尾、翅膀攻击及招式数据。**用户反馈三组建议场景均已测试、暂未发现异常**：我方金属翼演出，敌方金属翼受击竖震与顶部残影，连续使用金属翼／铁尾／翅膀攻击后的画面恢复；未提供额外的逐帧或全部边界条件验证，不扩大实测结论。⑥提交日志已准备，正式 Git 提交由用户完成。
- [x] **⑩ `VTC-5.62.51` / `c0cf8a93` — Volt Tackle 五道电流、三档动态中心及受击反馈**：在⑨ `SUB-5.62.42` 之上独立移植伏特攻击专属动画。复用 Spark 的 Thunder Wave 充电演出及 Quick Attack 速度线消失，接5道电流（每道8姿态、通常每姿态2帧）：**第一道由施放者中心向外扫出；第二～四道保持全屏交替横扫；第五道收束在对方中心**，随后显示电击爆发与受击反馈并恢复宝可梦。敌方前图按5×5／6×6／7×7尺寸选择几何中心，电流五道高度依次在88～52／88～48／88～44之间均匀分布，双方用同一高度组正序／倒序、X方向镜像；5×5／6×6／7×7的敌方中心分别为OAM `(132,52)`／`(136,48)`／`(132,44)`，我方后图使用 `(48,88)`。**用户已提供51版双方演出视频并核对起点、全屏扫线、末端收束；与52版视频比较后认为额外首尾停留效果不明显，明确选择保留51版且已撤销52版**。早期50版“全部五道中心到中心”方案已否决，49版三档中心思路保留在51实现中。原⑧反伤／麻痹和⑨替身逻辑未改；正常攻击受击反馈、Bank `$3E` 渲染器继续保留。**验收范围**：视频检查与用户选择支持本次动画方案，不代表已逐项验证所有姿态的视觉中心、地区形态、连续使用／颜色恢复、低血量声音及全部结算边界。低血量报警音效问题转后续独立专项；本次仅改 TODO，不修改动画或游戏版本，不编译 ROM。

### 战斗功能 / 结算类（Battle logic）

- [x] **`MOVE-5.62.148` — GUNK 007 第一批招式效果移植（源码审查收口）**：基于已提交 `ANIM-5.62.146`，完成吸取之吻 75% 回血、暗影爪高暴击、龙息／放电 77/256 麻痹、水之波动 51/256 混乱、暴风 70% 基础命中及 77/256 混乱、蹭蹭脸颊电属性免疫／替身阻断和替身恰好破裂修复；保留 146 伏特攻击动画。用户确认蹭蹭脸颊打替身不麻痹、原动画正常；独立审查对吸取之吻替身结算进行了 261,120 组数值模拟。**148 修复后替身及其余概率未完整实机专项复测，本环境未编译／链接 ROM，也未确认 MAP 空间。** Git Commit/Push 由用户执行。

- [x] **`ANIM-5.62.98` — 双针（Twineedle）每击独立中毒判定**：移植 GUNK `2ddc8ddb`（源 `ANIM-5.62.94`），在敌我共同的每击伤害结算后独立进行 `$34/256`（20.3125%）中毒抽取；保留两击与首击已中毒的继续攻击，取消原整招末尾多余的第三次中毒判定。用命中前替身状态阻断穿透（包括本击刚好击破替身），沿用原有目标倒下与状态免疫判断，保留 `ANIM-5.62.97` 短横震。**测试范围**：原 GUNK 分支用户曾观察首击或次击中毒；当前聚宝功主线尚未实机验证，替身击破、属性免疫、已有异常状态、提前击倒及双方交互仍需最小回归。
- [ ] **Roar / Whirlwind 的 -6 行动优先度**：当前多级优先度框架仍将这两招按 0 处理；另立招式优先度修复任务，和下方既有的“训练家战吼叫／吹飞强制换人”任务分别核对，不在这里重复新增强制换人待办。
- [ ] **训练家 AI 道具／换人与技能行动的统一排序**：检查旧框架“先按所选技能排序，后决定道具或换人”的时序；统一行动意图和优先度结算，并回归 Sucker Punch 成功判定及一般同优先度速度比较。
- [~] **Nuzzle（蹭蹭脸颊）麻痹与 Substitute**：已在 `MOVE-5.62.147` 移植电属性免疫、命中前替身标记、取消第二次命中判定及恰好击破替身修复；用户反馈实际测试命中替身时不会麻痹，未提供敌我／逐个边界的完整记录。其他 Substitute 异常状态由专项任务另行处理。
- [ ] **Bide 与 Substitute 的特殊结算**：核对储存伤害、蓄力期间受击和反击落点；Bind／Wrap 的束缚回合规则与 Counter 替身／OHKO 边界已在下方 legacy 候选表列出，不重复新建。

- [x] **③ `SP-5.62.34` / `5ca3afb3` — Sucker Punch 现代失败判定**：先手且目标选择伤害招式时方能成功；变化招式、后手、Recharge、换人及道具行为有专门失败检查；失败显示 `But it failed!`，我方进入判定前扣 PP。包含 Trainer AI 单次提前判定、Mirror Move 实际招式 ID、MoveDex 和 `$CCE0` WRAM 状态。**用户反馈已实机测试，暂未发现明显问题（2026-10-08）**；进一步代码逻辑复审未发现明确阻断问题。未提供各边界场景逐项结果；Trainer 道具/换人的全局排序仍为旧架构限制。③提交日志已准备，实际提交由用户完成。④已移植并获用户测试反馈。
- [x] **④ `PRI-5.62.35` / `ddddb20e` — 多级技能优先度及 ExtremeSpeed 区分**：源码已单独移植；**用户反馈已运行测试，暂未发现明显问题（2026-10-08），后续源码逻辑复审未发现明确阻断问题**。优先度以 `+7` 偏移编码：ExtremeSpeed `+2`、Sucker Punch/Baby-Doll Eyes/Ice Shard/Bullet Punch/Quick Attack `+1`、普通 `0`、Counter `-5`；同优先度仍按 Speed / 同速随机决定顺序。Roar、Whirlwind、Teleport、Bide 暂保持 `0`，不提前升级效果机制。未提供逐项边界测试记录，不将联机、AI 道具/换人等特殊场景标记为全部通过；旧架构中训练家道具/换人决策时序仍待以后复查。**未调整③失败判定或已验收动画，④验收提交日志已单独准备；是否 Git 提交以用户仓库为准。**
- [x] **⑦ `BSE-5.62.38` / `ff4fec55` — 伤害型能力副作用、Gen I Special 平衡**：已单独移植；**用户反馈已运行测试，其他效果暂未发现明显异常（2026-10-08），但未逐项提交所有概率、双侧、替身／击倒、能力极限等边界测试结果**。共享 Move ID 概率表统一伤害附加能力变化（10% / 20% / 30% / 命中后必定）；Metal Claw / Meteor Mash / Steel Wing / Silver Wind / AncientPower / Mind Blast 的自身能力提升及 Draco Meteor 的自身 Special 下降在目标被击倒前处理。Gen I 共用 Special 平衡及 MoveDex 说明保持本次移植内容；吐丝降速度2级、瞬间失忆提升 Special 1级、**缩小每次提升回避2级（10 PP）**。经讨论确认维持缩小 +2，不应用此前尚未验收的 `BSE-5.62.39`（+1）试验修正。⑦验收只更新 TODO，不再改游戏代码；实际提交由用户完成。
- [x] **⑧ `RCL-5.62.41` / `7ecf21ce` — 反伤比例及 Flare Blitz / Volt Tackle 状态效果**：已独立移植并按用户反馈完成本轮验收（2026-10-08），**目前所测场景未发现明显异常**。按真实 Move ID 分配反伤：Struggle 1/2，Flare Blitz／Volt Tackle／Wood Hammer 1/3，原有其他 RECOIL_EFFECT 招式保持 1/4；火推约10%烧伤、电推约10%麻痹接入普通状态副作用路径。目标直接被击倒时先结算使用者反伤，目标 HP 归零后不再附加异常状态；替身不能被附加状态穿透（源码路径已检查，边界待实测）。**用户实测记录**：己方、敌方分别使用闪焰冲锋，均观察到对方至少一次烧伤；约十余次共观察到两次烧伤，样本不足以验证精确触发率。**未逐项确认**：伏特攻击麻痹概率、各招式反伤数值、直接击倒后反伤、未命中／属性免疫、替身及双倒等特殊场景。⑧附带链接空间修复：首次构建遇到 Bank `$34` 的 `Red Bedroom PC` 无法放置，将该独立区段迁至 Bank `$3E`，入口仍通过 `BANK(OpenRedBedroomPC)` 动态选择 Bank；用户随后继续运行测试，但未报告卧室 PC 专项检查／新版 MAP 数据。⑨替身多段结算另在 SUB-5.62.42 实现，⑩电推专属动画仍未移植；本段保留⑧验收记录。
- [x] **⑨ `SUB-5.62.42` / `d41f0048` — Substitute 多段攻击与反伤结算时序**：已在⑧验收后源码上独立移植；**用户已运行测试并反馈可以继续，暂未报告明显问题（2026-10-08）**。多段攻击击破目标替身时，本次命中只作用于替身，其余段数可继续命中本体；攻击者自身替身在多段攻击期间避免每段重复切换，目标承伤与反伤结算后再恢复，反伤致使用者濒死则不重画替身。反伤继续使用⑧的比例及状态结算规则。**验收范围限制**：用户未提供双方替身、多段击破、双倒、替身状态穿透等场景的逐项结果，不将这些情况分别记为通过；源码已静态检查双方入口、跨 Bank helper 与 KO 返回路径，仍需遇到问题时再复查。本轮仅更新 TODO 和⑨提交日志，不改游戏代码／版本、不自行编译 ROM、不包含⑩。
- [ ] **缩小的后世代反制（后续独立专项，非下一版）**：以后再考虑为 Stomp（踩踏）和 Body Slam（泰山压顶）增加“目标实际使用过 Minimize 时，跳过一般命中／回避判定并使伤害×2”的特殊规则；Fly / Dig 无敌阶段和正常属性免疫仍应保留，单纯 Double Team 不触发。需单独审查双方判定、状态清除和伤害结算。**当前未实现，后续独立处理；下一项⑨也不加入。**

### 招式 / 数据类（Moves & data）

- [x] **`MOVE-5.62.149` — 三牙双追加效果源码审查收口**：Fire Fang／Ice Fang／Thunder Fang 的畏缩均为 `51/256`（约 19.92%），原有约 10% 灼伤／冰冻／麻痹分别独立抽取，两种效果可同时触发；原有替身、击倒和属性免疫处理不变。**独立源码审查反馈未发现明确逻辑错误；149 尚无本分支 ROM 编译与实机回归证据**，不视为概率大样本或全部边界场景实测通过。
- [~] **追加混乱概率核对**：`MOVE-5.62.147` 已对 Water Pulse／Hurricane 分别移植约 20%／30% 混乱和暴风 70% 命中，并阻断命中替身的追加混乱；待主分支验收，其他混乱招式维持既有规则。
- [x] **`MOVE-5.62.149` — 恶之波动／龙卷风／意念头锤源码审查收口**：Dark Pulse／Twister／Zen Headbutt 畏缩均为 `51/256`（约 19.92%），Zen Headbutt 基础命中率调整为 90%；按实际 Move ID（含派生招式）选择概率，Bite／Headbutt／Stomp 等原规则不变，MoveDex 已同步。**独立审查认为源码符合目标，尚待本分支编译和实机回归**，不以审查代替运行验收。
- [x] **`POISON-5.62.150` — 第三批中毒／剧毒效果源码审查收口**：从 GUNK `2f5a9796` 迁移 Poison Jab／Gunk Shot 的普通中毒 `77/256`（30.078125%）、Poison Fang 的剧毒 `128/256`（50%）；按实际 Move ID 兼容派生招式并同步 MoveDex，保留 Poison Sting／Twineedle、Smog／Sludge、Sludge Bomb 与 Toxic 的原有规则。**用户转述的独立源码审查结论为逻辑符合需求，未发现须立即修复的问题；用户未单独实机测试 150**。本环境未编译／链接 ROM、未核实 MAP；敌我双方、替身、属性免疫、已有异常、直接击倒和派生招式的运行边界均未独立验收。
- [~] **Draining Kiss（吸取之吻）替身吸血修复**：148 已在源码中修正未破、恰好击破、超额击破替身时的吸血基数，按 `max(1, floor(min(计算伤害, 替身受击前 HP) × 75%))` 计算；击破替身仍能回血，其他吸收招式维持 50%。数值模拟通过，但**148 修复后仍待用户实机复测**。
- [-] **迷唇姐（Jynx）专属吸取之吻：待定，暂不实现**：候选需求为迷唇姐使用时威力翻倍、回复比例改为 100%。**148 和下一版（GUNK 008）都不修改**；等用户决定后再单独立项，不影响其他宝可梦的通用规则。
- [ ] **Skull Bash（火箭头锤）蓄力与物防强化，后续独立实现**：按用户指定，在开始蓄力时立即提升使用者的物理防御，蓄力回合结束后再发动撞击；后续实现前核对两回合时序、物防提升时点、蓄力中断、再次出招及敌我双方流程。**149 仅明确需求并更新 TODO，不修改现有招式行为；不并入下一项 009。**
- [ ] **Sky Attack 现代追加效果**：审查神鸟猛击的畏缩及高暴击等目标规则、触发率与两回合蓄力／释放时机；明确规范后独立修改，不捎带其他两回合招式。

- [x] **⑤ `AUR-5.62.36` / `e630f377` — Rolling Kick → Aura Sphere（波导弹）**：源码已移植并完成本轮用户验收（2026-10-08），用户分别测试了我方/敌方使用、目标处于无敌状态时使用，以及动画结束后的画面残留，反馈**暂未发现明显问题**。招式沿用 `$1B` ID，威力80／格斗系／特殊／20 PP，使用 Swift 必中效果；Fly/Dig 无敌交互沿用当前战斗机制。特殊攻击的实机伤害数值、6处升级学习表及对高闪避目标的普通必中场景**未由用户实测**；对应招式数据、分类表和学习条目已静态核对，不将其写为运行通过。⑤提交日志已准备，正式 Git 提交由用户完成。

### 菜单 / UI 类（Menu & UI）

- [ ] **MoveDex「Anim」动画预览**：将主列表当前的 Anim 占位入口接入所选招式动画预览，正确保存／恢复菜单与地图资源，不把技能真实战斗效果当作预览执行。
- [ ] **MoveDex「Effe」机制详情**：将 Effe 占位入口接入技能效果／追加概率说明；文字必须跟随当前 RPP 实际规则而非照抄后世官方描述。
- [ ] **MoveDex SELECT 编号／ABC 排序**：支持按 SELECT 在招式编号顺序与字母顺序间切换，并保留 Seen / Use 状态、光标定位和菜单返回行为。
- [?] **MoveDex Steel / Dark / Fairy 类型图标最终美术选择**：当前图标可用，交接文档仍有多组候选稿未获明确选定；仅在用户决定后替换素材，不作为程序缺陷自动修改。

- [x] **`ICO-5.62.73` — Party 小图标性别主题色（用户验收）**：队伍图标在菜单加载时按玩家性别显示男红／女绿；正确读取 WRAM Bank 1 中的性别并恢复调用方 Bank，OBJ palette 0 不影响 HP 血条独立的 BG 绿／黄／红调色板。保留 38 类图标、208 只物种映射、双帧动画和普通／SELECT 换位流程；用户测试最终方案未报告问题。

- [x] **`ICO-5.62.63` — 208只宝可梦队伍小图标分类最终定稿（38类，用户确认）**：以已验收的 `ICO-5.62.62`（36类）为基线，依用户修订的208只宝可梦图鉴 XLSX 逐行确认，D/E 多列均读取，**E列的具体图标指令优先于D列旧 ✓／×**，即使某行已有 ✓，后列的新选择也必须落实；无明确更换指令的物种不擅自改。最终仅调整25只宝可梦，其他183只保持原样。新增金版原始16×32双帧 `FOX`（六尾／九尾、喵喵／猫老大、卡蒂狗／风速狗、伊布及8种进化形态，共15只）和 `HUMANSHAPE`（凯西／勇基拉／胡地3只），类别36→38；复用原有 `SHELL_GS` 给大钳蟹／巨钳蟹／化石盔／镰刀盔4只，`BALL_M` 给多边兽1只，`BLOB_GS` 给熔岩虫／熔岩蜗牛2只。化石盔／镰刀盔虽在 D 列标 ✓，仍以 E 列“二代shell”为准；菊石兽／多刺菊石兽继续使用一代 `HELIX`。保持黄版皮卡丘、一代与金版先前验收分类、动态加载引擎、正常／SELECT 换位无白闪机制、208只映射及固定列对齐。**用户最终反馈**：“都看过了，没问题，定稿吧，这是最后一版”；据此将本轮图标专项标记为定稿，后续不再以待选类别继续开新批次；不将笼统反馈夸大为每个 HP、命名／通信交换等边界逐项通过。此验收清理**仅修改 `TODO.md`**，不改图像、引擎、源码映射、Bank、文件权限或游戏版本号（仍为 `ICO-5.62.63`）；AI未编译 ROM 或执行 Git 提交。


- [x] **`ICO-5.62.62` — 第六批一代／二代队伍小图标去重与精选细分（最终36类，用户反馈后收口）**：以已验收的 `ICO-5.62.61`（34类）为基线，本版最终仅新增金版 `ODDISH`、`FISH` 两种16×32双帧模板，合计**36类**。`ODDISH` 只分配给走路草／臭臭花／霸王花／美丽花；喇叭芽家族仍用一代 `GRASS`。`FISH` 只分配给角金鱼／金鱼王／鲤鱼王；墨海马／海刺龙／刺龙王改用一代 `SNAKE`，灯笼鱼／电灯怪仍用 `WATER`。波克比、皮皮、皮可西、皮宝宝继续使用一代 `FAIRY`，正式撤销此前尝试加入的金版 `CLEFAIRY`；撤销金版 `EQUINE`，小火马／烈焰马保留一代 `QUADRUPED`。相对5.62.61仅调整**10只**宝可梦映射，其他**198只**不变。此前38类初稿、37类修订稿均已被最终36类方案取代，不作为提交内容。**核查依据**：一代 RPP 实际显示双帧与金版38张素材的对照显示 `MON/MONSTER`（两帧顺序互换）、`SNAKE/SERPENT`、`QUADRUPED/EQUINE` 两帧逐像素重复；`FAIRY/CLEFAIRY` 有一帧完全一致，另一帧相近，故不为微小差异再建类别。去重规则和检查步骤已写入根目录 `RPP_DEVELOPMENT_PITFALLS.md`，包含实际OAM镜像显示、两帧及其先后、调色板差异、已导入素材复用、208只映射与列对齐检查。**本轮验收**：用户在最终去除波克比专用妖精图标后反馈“没问题”，并要求清理提交；此处如实记载用户认可最终修订版，不夸大为每个场景都有单独录像。命名与通信交换无本版单项测试记录。**本次清理仅修改 `TODO.md` 和根目录开发踩坑文档**，不改图标素材／引擎／映射表／权限或游戏版本号（仍为 `ICO-5.62.62`）；AI未编译ROM或执行Git提交。

- [x] **`ICO-5.62.61` — 第五批队伍小图标细分类：SHELL／CATERPILLAR／MOTH／BLOB（用户测试后收口）**：在已验收 `ICO-5.62.60`（30类）上新增4种金版16×32双帧模板，合计34类、涉及14只宝可梦。保留一代 `HELIX` 给菊石兽／菊石多刺／化石盔／镰刀盔，仅将大舌贝／刺甲贝改为 `SHELL`；`CATERPILLAR` 对应绿毛虫／铁甲蛹／独角虫／铁壳蛹／毛球，`MOTH` 对应巴大蝶／末入蛾，`BLOB` 对应臭泥／臭臭泥／瓦斯弹／双弹瓦斯／百变怪。其余194只物种映射不变；不替换原有 `HELIX` 素材，不修改动态加载、无白闪换位和特殊动画引擎。四张原始素材来自用户提供的 `pokegold-master(1).zip`；新增映射遵守根目录 `RPP_DEVELOPMENT_PITFALLS.md` 的固定列对齐。**用户本轮反馈**：按本版建议完成三组测试（四类图标双帧及 HELIX／SHELL 区分、新旧六人混搭和普通／SELECT 换位、摘要／菜单返回及不同 HP 下的切帧），随后回复“都测过了”并要求按惯例验收收口，本轮未报告明显异常；此处记录用户反馈，不声称每种极端排列均有独立实测证据。**命名与通信交换没有单独报告**，不记作已通过，不要求每批素材更新重复通信专项。此次验收清理**只更新 `TODO.md`**；`data/mon_party_sprites.asm` 已满足根目录列对齐规则，208只的映射、图像、动态加载／无白闪换位引擎、Bank 和游戏版本（仍为 `ICO-5.62.61`）均不变。AI未编译ROM或执行Git提交。

- [x] **`ICO-5.62.60` — 第四批金版队伍小图标：胖丁、地鼠、水母与格斗类（用户测试后收口）**：以已验收 `ICO-5.62.59` 的26类动态加载引擎为基线，新增4类（JIGGLYPUFF、DIGLETT、JELLYFISH、FIGHTER），合计30类；覆盖16只宝可梦：Jigglypuff／Wigglytuff／Igglybuff，Diglett／Dugtrio，Tentacool／Tentacruel，以及 Mankey／Primeape／Machop／Machoke／Machamp／Hitmonlee／Hitmonchan／Hitmontop／Tyrogue。四张均取自用户提供的金版源码 `gfx/icons/`，使用原始16×32双帧素材；核对现存队伍图标 PNG 无同图可直接复用，现有宝可梦战斗立绘不作为队伍双帧图标使用。其余192只的类别不改，动态引擎、无白闪换位逻辑、已验收的旧素材均不改；`data/mon_party_sprites.asm` 新行遵守根目录 `RPP_DEVELOPMENT_PITFALLS.md` 的逗号、第二列与备注列对齐规范。**用户本轮反馈**：已按本版建议完成四组测试（新图标双帧、六只新旧混搭、普通／SELECT 换位、摘要／菜单往返及 HP 动画），用户回复“都测了”并要求按既定流程收口，未反馈明显异常；此处仅依据用户反馈，不声称提供了逐项测试录像。**通信交换和命名入口没有单独测试记录**，不能记为已独立验收；后续仅在相关路径改动或出现问题时有针对性复测。此次验收清理**仅更新 `TODO.md`**：不改映射表（已满足根目录列对齐规则）、素材、动态加载与无白闪换位引擎、Bank 或游戏版本号（仍为 `ICO-5.62.60`）；AI未编译ROM或执行Git提交。

- [x] **`ICO-5.62.59` — 第三批金版队伍图标：高辨识度模板（用户实测后收口）**：在已验收的 `ICO-5.62.58` 动态加载引擎上新增10类、覆盖24只宝可梦，总类别由16增至26，保持208只映射完整。按金版原始物种归类，三条初代御三家中 Bulbasaur／Ivysaur／Venusaur 用 BULBASAUR，Charmander／Charmeleon 用 CHARMANDER，Charizard 和 Dragonite 用 BIGMON，Squirtle／Wartortle／Blastoise 用 SQUIRTLE；另加入 GYARADOS、SNORLAX（含RPP额外的小卡比兽）、SLOWPOKE（含呆呆王）、LAPRAS（仅乘龙）、GEODUDE、POLIWAG（含蚊香蛙皇）。所有新素材均为上传金版源码的原始16×32双帧PNG，不镜像，不修改旧素材、引擎／换位映射；普通鸟／虫／鱼／四足等广覆盖模板暂缓。**用户本轮反馈**：已检查前四组（御三家、六只混搭、普通／SELECT换位、摘要及菜单返回），第五组的血量动画也已查看／测试，未报告明显异常；**通信交换明确未测试**，命名入口及其他未单独报告的细节不记为逐项通过。此次按反馈验收收口；清理仅修正 `data/mon_party_sprites.asm` 的列间排版、更新 `TODO.md` 和根目录 `RPP_DEVELOPMENT_PITFALLS.md` 的永久规则，不改任何图标映射、素材、动态引擎或游戏版本号（仍为 `ICO-5.62.59`）；AI未编译ROM或执行Git提交。

- [x] **`ICO-5.62.58` — 第二批金版队伍小图标：洛奇亚／凤王（用户测试后收口）**：沿用 `ICO-5.62.57` 已验收的动态加载引擎，为 Lugia、Ho-Oh 各增加 1 类图标（`$0E`、`$0F`），使现有图标从 14 类增至 **16 类**；使用金版原始 16×32 双帧 PNG、跨 Bank 素材指针，仅改变洛奇亚与凤王两只的图标映射。其他物种、原 14 类、无白闪的普通／SELECT 换位引擎均保持不变；两张新素材以非镜像四图块显示。**用户实测反馈**：“测过了，没什么问题”，据此完成本轮验收；反馈未逐项列出独立动画、混搭队伍、普通／快捷换位、摘要返回、命名／通信交换和黄／红 HP 帧速的逐项结果，不能写为这些边界全部分别通过。**验收清理仅更新 `TODO.md`**，不修改引擎、映射、PNG、ROM Bank 或游戏版本（仍为 `ICO-5.62.58`）；AI 不编译 ROM、不执行 Git 提交。

- [x] **`ICO-5.62.57` — 动态图标引擎换位白闪修复（用户复测收口）**：在 `ICO-5.62.56` 实机测试中，普通换位和 SELECT 快捷换位均出现旧版 `5.62.55` 没有的短暂白闪；原因为换位后重载队伍图标时关闭 LCD。最终 `5.62.57` 在换位时只交换六项“队伍位置 → VRAM 原图块槽位”的 WRAM 映射，OAM 通过映射选图，取消这两条换位路径上的 LCD 关闭与重复 VRAM 加载；首次进菜单／摘要返回仍沿原入口正确刷新图块及映射。**用户已对修复补丁复测并反馈“没问题”，本轮据此收口**；没有逐场景视频或子项测量，不将所有极端边界写成分别通过。验收清理仅改 `TODO.md`，保持 `ICO-5.62.57` 游戏版本、源码与素材不变，AI 未编译 ROM 或执行 Git 提交。

- [x] **`ICO-5.62.56` — 队伍小图标按成员动态加载框架（已并入 `ICO-5.62.57` 验收）**：借鉴 Yellow Legacy 的按队伍成员加载机制，以每物种 1 字节图标类别映射和 ROM 内 3 字节跨 Bank 素材指针替代固定 4-bit 类别槽位；队伍最多六只，每只两帧共 8 Tile，按队伍位置加载到 VRAM，而非预载所有类别。保留原 14 类与全部物种映射、双帧外观以及精灵球／螺旋特殊抖动、黄版皮卡丘绘制；原始 PNG 不改，只新增运行图集和交换圆圈素材。用户表示已测试此前要求的五组主要场景，`5.62.56` 唯一明确报告的回归是普通／快捷换位白闪，已在 `5.62.57` 修复并获复测反馈；**最终采用 `5.62.57`，不单独验收含闪白的 `5.62.56`**。当前仍只含 14 类，约 28～30 类是后续逐批规划，并非本轮已实现。

- [x] **`ICO-5.62.55` — 第一批4类队伍小图标融合（本轮用户测试后收口）**：以 `VTC-5.62.51` 为功能基线，`ICO-5.62.53` 首次导入4类、覆盖13只宝可梦：黄版 Pikachu（Pikachu／Raichu／Pichu）、金银 Staryu（Staryu／Starmie）、Ghost（Gastly／Haunter／Gengar／Misdreavus／Mismagius）、Bat（Zubat／Golbat／Crobat）；保留原10类及其余物种映射，总计14类，仍在4-bit类别上限内。沿用既有HP切帧速度，四类图标均加载16×16双帧（每帧4 Tile），继续使用现有VRAM布局空位；原10类及导入素材安置于 Bank `$38` 以缓解 Bank `$1C` 空间压力。**最终修正**：`ICO-5.62.55` 恢复皮卡丘家族按黄版原始方式水平镜像左侧图块，身体与尾巴在两帧中一同变化；Staryu／Ghost／Bat 和既有 Helix 继续采用非对称四图块绘制。`ICO-5.62.54` 的仅微调第二帧图案方案已被55版取代，**不是正式验收版本**。**已确认范围**：用户此前反馈另三类图标已测试、未见明显异常；皮卡丘家族最初有踏步感，后提供黄版和55版运行录像，对照后两帧轮廓与切换节奏相符，本轮决定收口。**未逐项报告**：红血／黄血各档速度、命名、交换、混搭队伍全部排列、连续进入／返回及残留等场景，不能写成全部实测通过。本次验收仅修改 `TODO.md`，不再改图像、OAM逻辑、Bank布局或游戏版本号（仍为 `ICO-5.62.55`）；AI未编译ROM或执行Git提交。

- [x] **队伍小图标专项分类定稿与后续维护边界（`ICO-5.62.63`）**：208只宝可梦的图标映射已按用户最终表格确定，采用10种一代原图、黄版皮卡丘及27种金版模板，合计**38类**，全部208只均有类别映射；本轮不再规划新的图标类别或改用 Yellow Legacy 的写实图标。分类判定结合两代实际双帧、帧序、OAM水平镜像与配色去重，遵守根目录 `RPP_DEVELOPMENT_PITFALLS.md` 的列对齐／去重规则。以后若出现独立缺陷可专项修复，但**不得在定稿清理中重新分配类别、重绘PNG或重构已验收引擎**。**这里的38类是 `ICO-5.62.63` 历史验收基线，不是当前类别总数；`ICO-5.62.81` 作为后续独立专项仅为 Scyther／Pinsir／Kabutops 新增第39类，其余205只维持定稿映射，实机验收另见本文件顶部。**已知皮卡丘源 PNG 右半与 OAM 镜像后的屏幕呈现不同，属可选独立素材维护事项，不视为本次阻塞；命名／通信交换在本轮无单独验证记录，不得写成全部通过。

- [~] **`MENU-5.62.31` 菜单显示与返回流程**：源码已记录完成与静态检查；原 TODO 中仍有运行验证事项，不能因暴风通过而自动关闭。
- [ ] **PP 道具招式列表显示 `当前PP/最大PP`**：原 TODO 明确列为后续任务，暂不改。

### 地图 / 移动类（Overworld & traversal）

- [x] **`SRF-5.62.64` — 冲浪坐骑图像分流：皮卡丘／拉普拉斯／普通图像（用户核心场景验收）**：基于 `ICO-5.62.63` 增加会冲浪的拉普拉斯作为第三种坐骑外观：对水面交互时依次优先选择会冲浪的皮卡丘、会冲浪的拉普拉斯，否则沿用其他会冲浪宝可梦的普通图像（`SeelSprite`）；通过队伍菜单指定冲浪时保留用户实际选中的宝可梦外观，不受队伍中皮卡丘优先级覆盖。地图、队伍界面返回涉及的贴图加载共用图像选择入口，复用已有拉普拉斯地图素材，不改飞天。**用户测试反馈**：用户描述五组关键场景无异常——队伍菜单分别指定三类冲浪宝可梦时图像正确；三者都有且都能冲浪时对水面交互显示皮卡丘；皮卡丘不能冲浪、拉普拉斯能冲浪时显示拉普拉斯；皮卡丘与拉普拉斯都不能冲浪、其他宝可梦能冲浪时显示普通图像；全队没有可冲浪宝可梦时水面提示平静。以上只代表用户列出的覆盖范围，不等于所有队伍排列组合均已逐项测试。**边界**：地图切换、进入队伍／摘要界面后返回的持续图像，未获得独立明确的实机复测记录，保留出现问题时的针对性回归；没有另行测试移除队员后的图像降级等特殊状态。**WRAM／空间**：`wSurfingLaprasFlag` 复用原本未命名的 `$D7AD` 字节，未增加 WRAM 总长度；保留 `wd728` bit 2 的皮卡丘标志，不将它与其他功能 bit 混用。**验收清理只更新 `TODO.md`**，不改变已测试的汇编、素材、Bank 布局、文件权限和游戏版本字符串（仍是 `SRF-5.62.64`）；完成静态符号与补丁正反向核验，但没有编译 ROM 或代替用户执行 Git 提交。
- [x] **`ICO-5.62.73` — 飞天图标分流与性别主题色（用户验收）**：飞行地图显示所选宝可梦的 16×16 Party 图标，实际飞行动画按类别选择图像；鸟类沿用原版方向／振翅贴图，其他类别使用现有金版双帧图标。飞行地图光标、实际飞行动画与 Party 小图标统一按性别显示男红／女绿，普通地图鸟 NPC 配色不变。保留原飞行路径，不新增素材、不修改图标类别映射；用户测试最终方案未报告问题。

### 道具 / 进化类（Items & evolution）

- [x] **`EVO-5.62.27`**：进化石等级门槛提示和冰之石；沿用原 TODO 的已实现记录，本次未重新测试。
- [x] **`ITEM-5.62.28`**：队伍消耗道具连续使用；沿用原 TODO 的已实现记录，本次未重新测试。

### 形态 / 培育 / 系统类（Forms, breeding & systems）

- [x] **`FORM-5.62.13`～`FORM-5.62.25`、`BRD-5.62.26`**：沿用原 TODO 已实现记录，本次未重新测试。
- [ ] **Day Care 增设 PC、满队伍时转存到 PC**：原 TODO 的待办，暂不改。

### 修复 / 审核类（Bugfix & audit）

- [x] **低血量 `Danger`／通用命中音效衔接（`SFX-5.62.141`，核心场景已实测通过）**：公共 `WaitForSoundToFinish` 遇 `Danger` 提前返回，已仅在 `MoveAnimation` 开始／结束及 `PlayApplyingAttackSound` 前的三个等待入口改为 `WaitForBattleAnimationSFX`，红血按实际 CH5～CH8 状态等待，上限 180 帧并保留 `wSFXDontWait`；正常 HP 使用原有等待，不修改 Crysaudio 全局音频接口。**用户实测**：与上一版对照确认此前确有尾音残留，141 中伏特攻击、电光和撞击等普通招式音效已恢复正常，且玩家和敌方均测过；不虚构测试次数或逐条命中结果。**仍未专项确认**：十万伏特、连续多段招式、命中／未命中／免疫、战斗动画关闭、静音与 BGM 音量 0、180 帧上限触发等。与三声渐弱低 HP 警报 TODO 不同。详见 `docs/BATTLE_DANGER_SFX.md` 和 `docs/AUDIO_HANDOFF_141.md`。
- [ ] **Leech Seed/Toxic、OHKO/Counter、连续攻击等遗留问题**：原 TODO 的候选修复；具体范围详见下方 `Legacy bugfix candidates still worth auditing`，本次不改动。
- [~] **Mimic/Disable 与 Substitute 状态防护**：沿用旧综合条目的部分实现／待审查状态；**Disable 仍未限制为只禁用目标上一回合实际使用的招式**，不应将整体的部分审查状态视为这一机制已经完成。

### 长期规划 / 待决定（Backlog & design）

- [?] **TM 是否恢复消耗制**：仍待设计决定，不因本次提交改变。
- [ ] **地区扩展、天气、特性、性格、长期 UI/引擎计划等**：见下方 `Legacy Upstream Wishlist — Audited Against Current Project`，保留原始状态和细节，暂不集中修改。

## Current RPP Roadmap

### Completed

- [x] FORM-5.62.13 through FORM-5.62.25 — regional-form instance identity work: Link Trade, Hall of Fame, Transform, Capture, Trainer/Gift/NPC Trade/Evolution, random wild encounters, Starter, Fishing, Headbutt, Static Wild/Ghost Marowak, and persistent-marker compile-time guards.
- [x] BRD-5.62.26 — Day Care / Breeding producer uses the stored parent's persistent form marker and gives the baby the same registered runtime Form when supported; otherwise it explicitly falls back to `FORM_NORMAL`.

### User-tested — Independently imported battle animations

- [x] SP-5.62.33 — Sucker Punch animation-only: two purple punch passes, Dark HIT_BIG palette and new sound events, integrated without the separate modern success/failure gate. User reports testing the move without noticing obvious problems (2026-10-08); do not interpret this as confirmation of each player/enemy/repeated-use case. The ③ battle-logic patch is still pending, and the actual Git commit remains user-controlled.
- [x] HUR-5.62.32 — Hurricane: Polished Crystal wind-column renderer, five persistent high-speed streak sets, Thunder timing, bilateral animation support and normal post-hit feedback imported in isolation from Energy Ball branch `32b5022c`. The user reports having tested this move and observed no obvious problem (2026-10-08). This closes the previously pending general runtime check based on user feedback; individual player/enemy, palette/WX restoration and follow-up move/menu cases were **not separately documented as passed**. Reopen if a reproducible issue appears. Commit message prepared; actual Git commit must be made in the user's repository.

### User-tested — Battle logic

- [x] SP-5.62.34 — Sucker Punch modern failure gate from `5ca3afb3`. Source audit of turn order, damaging-move type, action intent, failure/PP flow, Mirror Move ID, AI early decision and `$CCE0` WRAM found no definite blocking issue. **User reports runtime testing without obvious problems (2026-10-08)**; individual edge cases not separately certified. Existing general Trainer item/switch priority timing is a broader architectural limitation. ③ commit message prepared; actual Git commit remains user-controlled. Does not include ④ priority tiers.

### User-tested — Priority / Battle logic

- [x] PRI-5.62.35 — Move priority tiers imported independently from `ddddb20e`: +7 offset, ExtremeSpeed +2 > priority +1 moves > normal 0 > Counter -5. Same-tier Speed/tie logic unchanged; Roar/Whirlwind/Teleport/Bide keep priority 0 pending a full action/mechanics review. **User reports runtime testing without obvious problems (2026-10-08)**; individual edge cases are not separately certified. Source review found no definite blocking issue; Trainer AI item/switch decision timing remains a broader architectural limitation. ④ acceptance log prepared; no ROM build or Git commit by assistant.

### User-tested — Steel Wing animation

- [x] SW-5.62.37 — Steel Wing Gold/Crystal animation from `75ac4ff2`; reuse Iron Tail Metallic intro, restore display and call Wing Attack closing pairs; Steel type palette; enemy-side vertical shake and BG0 top-row cleanup. **User reports all three requested test scenarios completed without obvious problems (2026-10-08): player use, enemy use including vertical shake/top-row residue, and alternating Steel Wing / Iron Tail / Wing Attack with display restoration.** No additional frame-by-frame or rare edge-case certification is implied; acceptance log prepared, no assistant ROM build or Git commit.

### User-tested — Battle stat effects

- [x] BSE-5.62.38 — damage-triggered stat side effects and Gen I Special balance from `ff4fec55`. User reports runtime testing with no obvious issues in the tested scenarios (2026-10-08); individual edge cases were not independently certified. **Minimize remains +2 evasion / 10 PP** by user balance decision; String Shot remains -2 Speed, Amnesia +1 Special. The experimental BSE-5.62.39 +1 change is **not** applied. Future, not-next-version standalone task: Stomp and Body Slam deal 2× damage and bypass ordinary accuracy/evasion against a target that used Minimize, while keeping Fly/Dig and type-immunity exceptions; not implemented here. ⑦ acceptance log prepared; no assistant ROM build or Git commit.

### User-tested — Recoil and secondary status

- [x] RCL-5.62.41 — imported `7ecf21ce` as ⑧ recoil and Flare Blitz / Volt Tackle side effects, plus isolated Bank $34 placement repair. **User reports testing Flare Blitz from both sides and observing burn once on each side without obvious problems (2026-10-08)**. Approximately two burns across a dozen-plus attempts is observational only, not an accuracy test for the roughly 10% status chance. Recoil fraction values, Volt Tackle paralysis, direct-KO and Substitute boundaries, and Red bedroom PC interaction have no separately reported complete runtime verification. The Bank move retains the dynamic `BANK(OpenRedBedroomPC)` lookup; no new MAP/ROM build was performed by the assistant. Recoil logic and game version remain unchanged during this TODO-only acceptance. Commit message prepared; actual Git commit belongs to the user.

### User-tested — Substitute / multi-hit / recoil timing

- [x] SUB-5.62.42 — imported ⑨ (`d41f0048`) after RCL-5.62.41. **User reports having tested the feature and asks to proceed (2026-10-08), without reporting obvious problems.** No itemized pass report was supplied for both-side Substitute, multi-hit break, recoil double-KO or status penetration; do not infer that every edge case was verified. Source audit covered substitute restoration, post-damage recoil timing, both actor branches, and Bank helper symbols. ⑦/⑧ acceptance status has been reconciled in the category board; Minimize remains +2, and the Stomp / Body Slam counterplay is a future standalone item. No assistant ROM build or Git commit. ⑨ acceptance message prepared; ⑩ remains unported.

### User-tested — Volt Tackle animation / dynamic impact center

- [x] VTC-5.62.51 — ⑩ Volt Tackle animation from `c0cf8a93` plus three-size target center, first sweep from user center, middle three screen-wide alternate sweeps, and fifth sweep ending at the target center. User supplied runtime videos of both actor directions and a 51-versus-52 comparison; 52 only increased dwell by six frames (~0.1 s), with little visible gain, and user reports reverting it. **51 is the selected acceptance baseline; 52 is not included.** No new ROM build or Git commit by the assistant. Low-HP hit SFX conflict remains a separate unresolved issue, possibly cross-move; not every size/form/recoil or audio edge case has an individual pass result.

### User-confirmed — Final 208-species Party icon classification (ICO-5.62.63)

- [x] ICO-5.62.63 — final user-approved Party icon classification: 38 icon classes, 208 species mappings. The user-edited 208-row XLSX supplied the decisions across D and E columns, with a specific E-column instruction overriding an older D-column checkmark/cross. Relative to the accepted 36-class ICO-5.62.62, exactly 25 species mappings were changed and 183 were preserved; new Gold FOX (15 species) and HUMANSHAPE (Abra/Kadabra/Alakazam) two-frame assets were added. Existing SHELL, BALL and BLOB templates were reused for the other seven changes, including Kabuto/Kabutops per the specific E-column SHELL instruction while Omanyte/Omastar remain HELIX. The user reported having reviewed the result with no issues and explicitly declared this the last/final icon version; close out this icon-classification project without planning more import batches. This is feedback-based acceptance, not independent per-case proof for every HP, nickname or link-trade boundary. The closeout changes **TODO.md only**, keeping source, icon art, icon engine, permissions and in-game version ICO-5.62.63 unchanged. No assistant ROM build or Git commit.

### User-tested — Gen I / Gold Party icon refinement and deduplication (sixth batch)

- [x] ICO-5.62.62 — accepted the final 36-class revision based on ICO-5.62.61 (34 classes): import only Gold ODDISH for the Oddish/Belossom family and Gold FISH for Goldeen, Seaking, Magikarp (10 species mappings changed; other 198 unchanged). Keep Gen I FAIRY for Togepi and Clefairy family; do not retain proposed CLEFAIRY. Keep Gen I QUADRUPED for Ponyta/Rapidash; do not import EQUINE. Use legacy SNAKE for Horsea/Seadra/Kingdra; retain WATER for Chinchou/Lanturn. Earlier 38-class and 37-class drafts were superseded, not part of the accepted version. A source-and-rendered two-frame comparison identified exact duplicate pairs MON/MONSTER (frames swapped), SNAKE/SERPENT and QUADRUPED/EQUINE, and one identical FAIRY/CLEFAIRY frame. The durable cross-generation duplicate-screening procedure is recorded in root RPP_DEVELOPMENT_PITFALLS.md. User reported “没问题” after the final Togepi-to-FAIRY correction and requested formal closeout; that feedback does not establish independent test results for every animation and menu edge. **Link trading and naming have no separately documented pass.** Closeout changes only TODO.md and the root pitfalls note, not sprite mappings, PNGs, icon engine, file modes or version ICO-5.62.62. No assistant ROM build or Git commit.

### User-tested — Gen I / Gold Party icon category refinement (fifth batch)

- [x] ICO-5.62.61 — accepted four Gold 16×32 two-frame Party icon classes (SHELL, CATERPILLAR, MOTH, BLOB), refining 14 of the 208 species mappings and increasing the current class count from 30 to 34. Original Gen I HELIX stays assigned to the fossil family, while Shellder/Cloyster use the distinct Gold SHELL art; Caterpillar, Moth and Blob split select species out of broader legacy groups. The user reported having tested the three requested categories of cases: the new two-frame icons and HELIX/SHELL distinction, a mixed party with normal/SELECT slot swaps, and summary/menu returns with HP animation; no visible issue was reported and the user requested routine closeout. This records user feedback rather than independent full coverage of every extreme arrangement. **Link trading and naming have no separately documented test result.** Closeout changes TODO.md only, preserves existing 104-row / 208-species icon mapping and column alignment, icon assets, dynamic engine, swap behavior and game version ICO-5.62.61. No assistant ROM compilation or Git commit.

### User-tested — Curated Gold Party icon imports (fourth batch)

- [x] ICO-5.62.60 — accepted four Gold 16×32 two-frame Party icon templates (JIGGLYPUFF, DIGLETT, JELLYFISH, FIGHTER), covering 16 mapped Pokémon; total class count increased from 26 to 30, with the other 192 Pokémon mappings unchanged. The user reported completing the four requested test groups, including new-frame appearance, six-member mixing, normal/SELECT swaps without reported flash, menu/summary returns and HP-related animation, and asked to proceed to routine closeout. This records user feedback without asserting independently supplied frame-by-frame evidence. **Link trading and naming have no separate test report.** Closeout changes TODO.md only: the source mapping already meets the durable root alignment rules, and code, PNGs, Bank layout and game version ICO-5.62.60 remain unchanged. No assistant ROM compilation or Git commit.

### User-tested — Curated Gold Party icon imports (third batch)

- [x] ICO-5.62.59 — ten additional distinct Gold two-frame Party icon classes for 24 Pokémon (26 total classes across the project), preserving the remaining 184 species mappings and the dynamic-load/no-flash swap engine. User reports testing scenarios 1–4 (starter families, mixed six-member party, normal/SELECT swaps, and summary/menu returns) and checking the HP-related animation subset of scenario 5 without an apparent issue. **Link trading was explicitly not tested**; do not imply naming and every other edge case were independently validated. Closeout changes only TODO.md, column whitespace in data/mon_party_sprites.asm, and the durable root development pitfalls note; unchanged icon IDs, art, engine and game version ICO-5.62.59. No AI ROM build or Git commit.

### User-tested — Gold legendary Party icon imports (second batch)

- [x] ICO-5.62.58 — imported separate Gold two-frame Party icons for Lugia and Ho-Oh, extending the existing dynamic-load icon table from 14 to 16 classes. Only these two species mappings changed; existing atlas, Pikachu/Gold icon assets and the 5.62.57 swap-no-flash engine remained unchanged. After applying and testing 5.62.58, the user reported “测过了，没什么问题” (tested; no obvious issues), so this batch is closed on that feedback. Individual pass reports were not supplied for both animations, party mixes, ordinary/SELECT swaps, summary returns, naming/trade or yellow/red HP animation speeds; do not imply independent full coverage. The acceptance cleanup changes **TODO.md only**, keeps game version `ICO-5.62.58`, and involves no assistant ROM build or Git commit. Later optional icon batches and PNG normalization remain separate.

### User-tested — Dynamic Party icon engine and swap regression

- [x] ICO-5.62.57 — accepted the 5.62.56 → 5.62.57 Party icon engine refactor after user runtime tests. 5.62.56 introduced one-byte icon class IDs, ROM banked pointer lookup and per-member (up to six) two-frame tile loading, retaining the existing 14 templates and special Ball/Helix/Pikachu behavior. The user stated the requested five primary test groups had been exercised and reported a visible LCD white flash on both ordinary and SELECT party swaps. 5.62.57 retains loaded tiles in VRAM and swaps six slot-to-tile mapping bytes instead of disabling LCD; after applying the fix, the user reported the tests were fine and requested closeout. This is user feedback, not independent frame-by-frame confirmation of every edge case. No Lugia/Ho-Oh/starter icons are imported yet, and the planned approximately 28–30 types remain future work. **The closeout patch changes TODO only**, leaves game version `ICO-5.62.57`, executable source, assets and layout unchanged; no assistant ROM build or Git commit.

### User-tested — Party menu icon imports (first batch)

- [x] ICO-5.62.55 — accepted first batch of four icon templates mapped to 13 Pokémon species: Yellow Pikachu for Pikachu, Raichu, Pichu; Gold/Crystal Staryu, Ghost, and Bat for the mapped species. The user reported the three non-Pikachu templates looked fine in runtime tests. Pikachu initially looked like walking in ICO-5.62.53; the interim ICO-5.62.54 frame-only adjustment was superseded. ICO-5.62.55 restores Yellow's mirrored-left-half OAM composition while keeping Staryu/Ghost/Bat/Helix asymmetric; later Yellow and 55 runtime videos were compared for both poses and animation rhythm. This acceptance is limited to the observed footage and prior feedback; low-HP speed, trade, nickname, repeated menu transitions, sprite residue and all mixed-party cases have no separately documented complete pass. **Cleanup changes TODO only**, leaves game version `ICO-5.62.55` and source/assets untouched, with no assistant ROM build or Git commit. Later batches remain undecided; all-species icon replacement is not planned.

### User-tested — Moves / animation

- [x] AUR-5.62.36 — Aura Sphere from `e630f377`; replaced Rolling Kick at ID $1B, Special Fighting 80 power, 20 PP, Swift-style hit effect, MoveDex, six level-up entries, and separate animation/SFX. **User reports having tested both sides using the move, use against an invulnerable target, and post-animation visual residue, with no obvious problems (2026-10-08).** Special damage output, level-up learnset in gameplay, and a high-evasion accuracy case were **not tested at runtime**; source data/classification/learnset entries were statically reviewed. ⑤ acceptance log prepared; no assistant ROM compilation or Git commit.

### Completed — Evolution / Items

- [x] EVO-5.62.27 — evolution-stone Party UI reads the matching evolution entry's minimum level dynamically: below the requirement it shows `LvXX+`, at/above the requirement it shows `Able`, and actual use below the requirement gives a short level-specific no-effect message. Failed selections do not play the use sound or consume the stone and return to the same Party selector. This already covers cases such as a Lv28 Pokémon whose stone evolution requires Lv30; no separate Lv28 reminder is needed.
- [x] EVO-5.62.27 — add `ICE_STONE` in the former `$1B` unused slot, make it a normal purchasable item, and migrate Alolan Vulpix from the temporary `SUN_STONE` substitute to `ICE_STONE` at level 30.

### Completed — Party Consumables

- [x] ITEM-5.62.28 — repeatable out-of-battle Party consumables stay in the Party workflow while stock remains. HP/status medicine, vitamins/Rare Candy, PP Up, Ether/Max Ether/Elixir/Max Elixir and their berry equivalents allow another valid target after success; failed field use does not consume the item or force a return to the Bag. Single-move PP items reopen the move submenu on the previously selected move, while Elixir/Max Elixir return to the Party selector. Explicit cancel, zero remaining quantity, battle medicine use, evolution-stone success, and TM/HM teaching keep their existing exit rules. Existing class-specific success/denial audio is preserved.

### Completed in source — Party Item Menu Polish

- [x] MENU-5.62.31 — use a light Party redraw on PP-move-menu cancellation and TM/HM target retry, without the repeated palette whiteout. Clear overlaid menu tiles with BG transfer paused; keep initial Bag-to-Party graphics initialization and normal Party-to-Bag restoration.
- [x] MENU-5.62.31 — place only the PP-item move window at row 6 (lower border row 11, just above the message frame at row 12); preserve the selected move on repeat use, leave success/no-effect result text visible, and reopen the move list without replaying the question. Battle and other move-selection menus are unchanged.
- [x] MENU-5.62.31 — play `SFX_HEAL_AILMENT` on successful PP Up, sharing the existing PP-restore success path; no-effect and PP-Up-at-limit choices do not consume stock or play the success sound. PP Up continues to set its one-use flag through the `wUsingPPUp` / `wd11e` shared WRAM address.
- [~] MENU-5.62.31 — source cleanup and static patch checks completed; emulator/device verification remains for menu no-flash/complete-border cleanup, text legibility, cursor and cancellation handling, TM/HM retries, and normal PP Up counts. Do not mark runtime behavior as user-tested until these checks are performed.
- [ ] MENU-5.62.31 — when using PP Up or a PP-restoring item, show the target move's current PP and maximum PP (e.g. `current/max`) in the move-selection/confirmation UI, so the actual available PP and full PP are visible.

### Planned — Day Care

- [ ] Add a usable PC inside the Day Care.
- [ ] Allow Pokémon received from the Day Care to be sent to the PC instead of being blocked solely because the party is full. Confirm the exact receive paths (baby, withdrawn deposited Pokémon, or both) when implementing.

### Future design decisions

- [?] TM consumption model — the upstream final source already leaves TMs in the Bag after successful teaching, and the current fork retains that behavior. Reconsider later whether this project should restore consumable, single-use TMs or keep infinite-use TMs.

### Legacy bugfix candidates still worth auditing

- [ ] Leech Seed / Toxic shared damage counter interaction.
- [ ] Toxic becoming normal poison after switching.
- [ ] OHKO move behavior still tied to Speed.
- [ ] Counter edge cases involving Substitute / OHKO moves.
- [ ] Partial-trapping move turn-lock behavior.
- [ ] Whirlwind / Roar behavior in trainer battles.
- [ ] Rest interaction with stat changes caused by status conditions.
- [?] Rage issues — define the exact remaining bugs before changing behavior.
- [~] Mimic / Disable random-selection behavior — some paths were modernized, others still need a focused audit; **Disable still needs to be restricted to the opponent’s move actually used on the previous turn**.
- [ ] Multi-hit moves currently calculate damage/accuracy only for the first hit.
- [ ] Poké Ball zero-shake failure still uses the old "You missed the Pokémon!" behavior/text.
- [~] Substitute protection against status — several paths have explicit checks, but the behavior is not yet fully unified.

## Legacy Upstream Wishlist — Audited Against Current Project

This section preserves the original author's roadmap. Status markers reflect the current branch as of the BRD-5.62.26 closeout; unchecked entries are not promises that they will be implemented.

### Engine updates and New Features

- [ ] Cleanup pokered-gbc code (optimizations)
- [ ] Add support for larger tileset images, like Polished Crystal
- [ ] Add support for setting XY Flip/Palette Attributes as part of block data?
- [ ] Real-Time Clock, with Day and Night
- [ ] More modern Berry System, allowing you to plant and grow new ones instead of the Gen 2-like current system
- [ ] Expand Pokédex beyond 255 (mimic ShantyTown's "expand-dex" branch)
- [ ] Allow for more than one proper region, so Johto can happen
- [ ] Individual menu sprites for all Pokémon
- [ ] Pokégear/Pokénav equivalent
- [ ] Rematches with Trainers and Gym Leaders, no annoying phone calls
- [x] Bag has multiple pockets and more storage space
- [ ] Held items
- [ ] Special split into two stats
- [x] New available move pool, with a lot more thought put into it this time
- [ ] Weather effects in-battle
- [ ] Abilities (can enable or disable during intro)
- [ ] Natures (can enable or disable during intro)
- [x] Infinite-Use TMs — already present in the upstream final source; the current fork retains it for now, but the TM consumption model may be reconsidered later.
- [~] New Pokéball types
- [ ] Dive areas
- [ ] Battle Tower
- [ ] Battle Factory
- [ ] Battle Tent
- [ ] Pokémon World Tournement
- [~] Player customization options
- [~] Rewritten Trainer AI
- [ ] Secret Bases
- [ ] Surfing Pikachu minigame (ported from Pokeyellow)
- [ ] Ruins of Alph puzzles (waiting for PR from ShantyTown)
- [ ] Bug Catching Contest
- [x] Possibly add Forms
- [ ] Use IVs and EVs instead of DVs and Stat EXP, old DVs become a mini Personality ID
- [ ] Gain EXP on catching a Pokémon

### Bugfixes from Vanilla RB

- [ ] Leech Seed/Toxic shared damage counter
- [ ] Toxic becomes normal poison if you swap
- [ ] OHKO moves based on speed
- [x] Crits ignore stat-ups from both Pokémon
- [x] Agility negates speed-loss before boosting
- [ ] Using Counter on moves used against your Substitute
- [ ] Using Counter against OHKO moves to instakill
- [ ] Trapping moves prevent opponent doing anything
- [ ] Whirlwind and Roar do not work in trainer battles
- [ ] Rest does not undo stat changes from status afflictions you had, such as Burn
- [?] Rage issues
- [~] Mimic and Disable choosing moves at random
- [ ] Multi-hit moves deal same damage for each blow
- [ ] Make Pokéball break with zero shakes instead of "You missed the Pokémon!"
- [x] Stat-up too high making your stat roll over to ultra low values
- [~] Substitute not protecting against status
- [x] Remove badge boosts, to be more modern

### Unsorted Notes

- [ ] Pokégear/Pokénav would replace Town Map, have a VS Seeker option, a radio, etc.
- [ ] Several things in WRAM could stand to be optimized, such as event flags and map script bytes
- [ ] Hide/Show routine needs work. Probably better to redo it based on normal flags somehow, like Gen 2
- [ ] IndexToPokedex and PokedexToIndex are pointless now, and can be removed
- [ ] Remove the weird TM Name Generation routine, TM Case will work differently.
- [ ] Add even more trainer classes and cameo trainers
- [ ] Johto needs songs from Crystal, of course
- [ ] Johto should include areas that were in Polished Crystal/Christmas
- [ ] Battle Tower will be in Johto
- [ ] Pokémon World Tournement will be where Pokéathalon was in HGSS
- [ ] Battle Tent will be in Celadon
- [ ] Battle Factory will be in Johto with the Battle Tower
- [ ] Instead of CheckForHex and CheckForElectroBall, there should be one routine to calculate variable BP moves
- [ ] Once Held Items are a thing, Acrobatics needs to be variable BP, too
- [ ] Any checks for hard-coded map IDs need to also check wCurRegion when the time comes
- [~] New trainer AI will be more modular, and AI_BASIC will be at least be generically intelligent
- [ ] Pull Swimmer F data out of Beauty class list
- [ ] Consolidate Leader classes and Elite Four classes
- [ ] Maybe change Trainer DVs back to checking AI Number, instead of Trainer Class, once those are consolidated
- [ ] If Natures are disabled in intro, do not display on status screens, and use a neutral nature always
- [ ] If Abilities are disabled in intro, do not display on status screens, and use a blank ability for everyone
- [ ] EXP on catch is annoying, since a lot of variables are reused during the EXP Gain process. Will require a lot of testing.

### 地区形态追加移植（Polished Crystal）
- [~] **Polished Crystal 地区形态追加移植 18 项（5.62.112 已提交，待 ROM／实机验收）**：以 5.62.111 为基础，为 16 条原已存在 Species 的缺失地区形态与 2 条自定义进化映射登记数据、正背图、指针及进化形态继承；提交记录可见 `9030352f`，但提交不等于运行验收。完整清单在 `docs/REGIONAL_FORMS_111_INTEGRATION.md` 的“Polished Crystal 18 项追加移植”章节。
- [ ] **地区形态其余占位资料后续统一定稿**：42 条形态的 Special 五项总和与身高体重已静态复核；`5.62.113` 的 8 种首批地区形态恢复旧版验证 PAL，PC18 的 18 种形态继续保留来自 Polished Crystal 的普通／异色 PAL，伽勒尔呆呆王 PAL 尚无本轮旧版验证依据，不擅自替换。仍需定稿的包括属性、四项能力分配、捕获率／经验／成长率、升级／TM／HM／导师招式、进化条件、图鉴分类与描述、野外分布；保留伽勒尔猫老大=喵头目、洗翠玛狃拉=大狃拉的自定义进化映射，后续验证运行行为。
- [ ] **缺失 Species / 专属进化后续规划**：`CORSOLA`、`TYPHLOSION`、`QWILFISH`、`WOOPER` 基础物种不存在；`SIRFETCH_D`、`MR__RIME`、`CURSOLA`、`OVERQWIL`、`CLODSIRE` 无可复用的普通进化型，暂不移植，绝不只放图片冒充可用物种。

### 地区形态 Special 与图鉴体型校正（当前 42 条；等待 ROM 验收）
- [~] **地区形态五项总和守恒（静态完成）**：42 条中修正 18 条 Special、保留原本合规的 24 条，均遵守 `普通五项总和 - 地区形态 HP/攻击/防御/速度`；尚待游戏实际链接及对战／存档验收，不得标为运行测试通过。
- [~] **地区形态体型数据完成源码收口（Bulbapedia × Polished Crystal）**：本次实际工作区补丁包含 42 条形态，逐项重新比对其最终显示值：40 条符合 Polished Crystal 原始公制值，伽勒尔蛇纹熊／直冲熊按 Bulbapedia 验证。36 条独立体型记录各字段只覆盖与普通形态不同的值；六尾、九尾、阿罗拉喵喵、伽勒尔呆呆兽、伽勒尔蛇纹熊／直冲熊 6 条完整继承。原有六尾、九尾、喵喵、呆呆兽、直冲熊及肯泰罗共六份普通图鉴重量已精准修订；没有重复体型字段需要再次删除。静态数据校核完成，ROM／实机显示仍待验收。
- [ ] **后续验收**：运行与项目匹配的 RGBDS `make map`，检查 `$34` 描述符和 `$3E` 体型表 ROMX 容量；在 Pokédex 逐条确认 42 条地区身高／体重、Special 与形态标记、存取档及进化路径。
- [ ] **其他占位数据仍需统一定稿**：属性、捕获率／经验、成长曲线、招式／TM／导师、进化和获取方式本轮均未改动，不能因本次修正 Special/体型而视为已完成。

### S7 验收收口：图鉴详情 START／SELECT 与背图跨物种刷新（DEX-5.62.124；122/123 为未提交中间版）

- [x] **图鉴内部 Info 已实测通过（124）**：SELECT 在当前真实 Species + Form 正/背面之间切换；上下换物种时保留当前正/背方向；START 循环切换已发现形态，且在背面状态下仍能正确切换。用户本轮明确报告三种切换正常、图片区域未再出现所反馈的花屏／图块破碎。122、123 是修复过程中的中间版本，不另列为未完成的待验收功能。
- [x] **源码复核／不重复造轮子**：三种切换调用同一个 `PokedexData_RenderSwitchedEntry`；背面图复用 `UncompressMonSprite`、`LoadUncompressedSpriteData` 及既有 `vFrontPic`，只补必要的背图 7×7 tilemap 排布。124 在 49 个图块全部上传后才重新发布 PAL0；先等待白色图片 PAL 实际生效。未发现有必要在本轮重写/合并的并行渲染路径，故验收收口不改 ASM。
- [~] **朝向会话偏好（已实现、未单独获得本轮测试反馈）**：`wPokedexFacingPreference` 复用栈前空闲的 WRAMX Bank1 一个字节，bit0 为正/背，bit7 只限定内部 Info 初始图像拦截；图鉴退出后保留朝向，新开游戏／返回主菜单清为正面，不加入 SRAM。用户本轮已确认跨物种／跨形态维持朝向，未明确专项报告退出图鉴再进入或重启边界，不在此处冒称已测。
- [ ] **非阻塞边界**：日后需要时确认退出/重进图鉴的朝向偏好、返回主菜单/重启后默认正面；其他 ROM/显示模式与极端菜单跳转未逐项确认。允许正常的短暂白色遮罩，不将它与破碎图块混为一谈。无需重新做已通过的变身、捕获、PC、野外 HUD 及列表灰／彩球回归。
- [ ] **下一功能阶段**：赠送／领取、进化、通信交换等真正获得地区形态的独立 Seen／Owned 登记；大木博士地区形态研究统计；以及当前 42 条地区形态的后续玩法资料定稿和更多多形态组合边界。
- **提交状态**：上一次已提交基线依据用户 121 ZIP 导出记录为 `DEX-5.62.121 / 0ce0b967`；124 实测通过不等于本环境已执行 Commit。此次是验收清理三件套，正式日志累计跨度 `DEX-5.62.121 → DEX-5.62.124`，代码游戏版本仍为 124。

### S8 最终收口：DEX-5.62.128 / S8-004（124 后续 Party／PC 功能与捕获弹窗回退）

- [~] **Party／PC 状态页 SELECT 临时正背切换保留 126 的实现**：普通 Party、战斗 Party 与 Bill's PC 存取详情共用 `StatusScreen`；按 SELECT 使用当前物种／形态背图，UP/DOWN 换宝可梦保持朝向，退出并再次进入恢复正面。START 不新增实时动作，入场按住 START／SELECT 查看原特殊数值的入口不改。复用已有 SRAM 49-tile 缓冲／双 PAL 刷新与固定 tilemap；背图的七列在 SRAM 中预先调序，无第二套 VRAM 上传系统。
- [~] **验证范围须严格区分**：用户在 125 已实测 Party、战斗 Party、PC 存取详情的 SELECT 可以切换正背，但报告撕裂。126 针对不同图块排列加入修复；之后用户没有明确反馈“126/127 Party／PC 撕裂已消失”，因此不能标为完全验收通过。现阶段依用户要求**保留原样**，不再为了捕获弹窗修改 StatusScreen。PC「丢弃」不进入详情页，不属于正背切换测试入口。
- [x] **首次捕获自动弹出的图鉴恢复旧规则（128 源码回退）**：放弃 125 SELECT、126 自定义文本输入与 127 “A 翻页同步换背”三个实验方案，恢复 124 图鉴外部单次页面的 `TextCommandProcessor` 与原 A/B 等待，**仅显示正面，不新增 SELECT／START 正背切换**。保留 121 已实测的“每个未 Owned 的新形态首次捕获仍弹图鉴”、真实形态/资料权限与原有 208 物种计数。不是撤销 121 首次形态捕获功能。
- [x] **删除多余的捕获弹窗专用代码**：移除 `PokedexData_ExternalPageInput`、`PokedexData_ExternalAdvanceToBack`、`PokedexData_DrawExternalDescription`，还原 HOME 只接受内部图鉴的图像加载拦截；临时 WRAM 字节仅服务 Party／PC，未引入 SRAM 迁移。内部图鉴 124 的 SELECT、START、上下换物种及跨会话朝向逻辑不变。
- [ ] **后续仅在相关问题出现时专项复核**：Party／PC 在 126 更新后是否仍出现旧撕裂；另有 124 内部图鉴退出再进与重启边界尚未明确专项反馈。不要求重复旧变身、满队入箱、野外 HUD 小球和图鉴列表灰／彩球整套测试。
- [ ] **后续功能**：赠送／领取、进化、通信交换来源的地区形态 Seen／Owned 登记；大木博士地区形态研究统计；当前形态名单及属性招式进化获得方式定稿。
- **提交基线**：目前可核实最新干净 ZIP 仍为 `DEX-5.62.121 / HEAD 0ce0b96768ce88911828c0973fb8641eee84adde`；尚无更晚 Git Commit 的确认。正式本次清理日志和累计补丁按 **121→128**，增量按实际 **127→128**；若用户已经自行提交 124，应在新 ZIP／HEAD 下重建累计基线，不能伪称该提交已经确认。


### S9：DEX-5.62.129 / S9-001 — 真实获得来源的独立地区形态登记（核心实测通过）

- [x] **赠送／领取**：普通 `GivePokemon` 与显式地区形态赠送均在成功入队或直接入箱后读取实际持有形态 marker，再登记独立 Owned（同时 Seen）；箱满失败及实验室预览不登记。Starter 实际入队桥也只在加入成功后登记。
- [x] **成功进化**：继承现有最终目标形态解析／写入流程，完成 Party 记录后在同一浮动入口处理物种级图鉴标记与对应地区形态 Owned；取消进化不登记。地区目标可与原物种或原形态不同，依最终 Species 和 marker 判断。
- [x] **NPC 交换**：实测收到宝可梦后更新独立 Seen／Owned，发送及预览不登记。
- [~] **通信交换**：代码已接成功接收路径并保留通信进化入口；缺少双端实测，不将 NPC 交换结果外推。
- [x] **129 核心验收**：用户已分别验证赠送地区形态、成功进化、NPC 交换收到地区形态；三项正常。两份可撤销测试补丁均已撤销，不包含在正式源码或本次累计补丁中。
- [ ] **剩余边界**：通信交换双端、赠送失败／箱满特殊情况与更多形态组合按需专项测试；此前已通过的捕获、变身、PC、HUD 不重复要求回归。
- [ ] **仍待完成**：大木博士地区形态研究统计和地区形态数据定稿；涉及其它来源时继续基于实际成功加入的 Species + marker 扩展，禁止借预览入口自动解锁。


### S10：DEX-5.62.130 / S10-001 — 大木博士地区形态研究统计（待专项实测）

- [~] **新增地区形态研究页**：在大木博士本人和博士 PC 原有物种图鉴评价结束后，显示 `Seen / 实际登记地区形态总数` 与 `Owned / 实际登记地区形态总数`。扫描 `RegionalDexSlots` 实际条目，排除 `FORM_NORMAL`，当前预期分母 42；新登记的地区形态无需手工修改分母。
- [~] **保护原有评价**：保留 208 物种 Seen/Owned、原评价分档、名人堂专用评价缓存；Seen 与 Owned 从已经保存的独立形态位表动态读取，不新增存档字段，不重复累计同一身份。
- [ ] **最小专项测试**：新存档博士评价为 0/42、0/42；首次遇到地区形态仅 Seen 增加；成功获得后 Owned 增加，重复遇见/捕获不重复增加；普通形态不增加地区数量；博士本人和博士 PC 显示一致。名人堂保留旧流程（静态分支已保留，按需验证）。
- [ ] **仍待独立收尾**：通信交换双端实测、地区形态名单与属性/招式/进化/分布等玩法资料定稿；129 已实测的获得渠道与旧图鉴/变身/PC 功能无须整套重测。
- **状态**：130 已制作源码补丁，未执行 ROM 编译、游戏实测、Git Commit/Push；待专项验收，不提前生成提交日志。


### S10：DEX-5.62.131 / S10-002 — 地区研究页数字后死机修复（待专项实测）

- [~] **修复显示中断**：130 版显示 `Seen: 0/42` 后，`TX_NUM` 后的 `para` 被当成文本命令解析；研究页两处数字命令结束后补 `text ""`，让 `Owned` 分段和结尾 `done` 都按字符串控制码处理。不修改计数逻辑、ROM Bank 规划、形态身份或存档。
- [ ] **最小复测**：新档分别通过大木博士本人和 PC 打开评价，确认 `Seen: 0/42` 后能翻至 `Owned: 0/42` 并正常关闭；随后使地区形态 Seen/Owned 各增加一次，再确认数字正确、重复不加，普通形态不改变地区计数。名人堂旧路径按需检查。
- **状态**：131 仅完成源码修复与静态/补丁检查；ROM 链接和游戏实测仍由用户完成，不将此次修复提前标为通过，不生成提交日志。


### S10：DEX-5.62.131 / S10-DOC-003 — 地区研究页定版清理（本轮仅维护文档）

- [x] **用户确认以现有 131 方案定稿**：保留大木博士原 208 物种评价后追加的地区研究页；研究数量依据形态身份表中排除普通形态后的 42 条地区形态动态统计。131 仅在两处 `TX_NUM` 后补 `text ""`，不改变统计、固定身份、存档、名人堂与既有交换／捕获流程。**这里的“定稿”是版本方案收口，并非用户已确认 131 能正常运行。**
- [~] **研究页实际运行状态**：130 的 `REGIONAL FORMS / Seen: 0/42` 后卡住已有用户截图；131 已做文本命令层面的修复与静态／补丁检查，但尚未收到 131 编译、实际翻到 `Owned` 或完整退出的反馈；博士本人、博士 PC 与独立计数仍为待验。不得把 130 的出错现场当作 131 修复通过的证据。
- [ ] **最小后续验证**：新档在博士本人和博士 PC 两个入口分别确认原评价正常、`Seen: 0/42`、`Owned: 0/42`、退出对话；地区形态仅见过时 Seen 增加、获得时 Owned 增加、重复不加，普通形态不加。ROM 链接、地图 Bank 空间、另一游戏版本及名人堂边界未获本轮新验收；已有 129 赠送／进化／NPC 交换与旧功能无须无故重测。
- [ ] **与本版定稿分开的后续专项**：通信交换双端及部分 Party／PC 显示边界测试；42 种地区形态属性、招式、进化、野外分布、获得方式与图鉴资料仍按各自旧 TODO 继续，不写成已经完成。
- **交付／Git 基线**：本次 S10-DOC-003 仅改 4 份维护文档，游戏版本仍 `DEX-5.62.131`；增量基于已交付 S10-002 的 131 文件状态，全量基于用户本轮上传的实际 130 工作区 ZIP。导出记录显示最新 Git HEAD 为 `88853cab`／`DEX-5.62.129`，因此拟提交日志覆盖 **129→131** 而非 131→131；未自行编译 ROM、Commit 或 Push。

## BATTLE-5.62.200T — 临时测试历史已于正式 200 清理

- 200T-001～004 的过程、用户受测证据与未覆盖边界已合并至 `docs/BATTLE_200_FINAL_RULES_AND_ROUND2.md`；测试源代码与 7 号道路特殊遭遇均不属正式版本。
- 200T-004 的平局归物理不是“只改测试数据”：它已成为正式 200 Dynamic Spark 判类规则；而其他尚未确认的反击体验改动仍留第二轮讨论。

## TEXT-5.62.205 — 逐字显示优先刷新（205 验收清理）

- [x] **保留 205 局部刷新优化**：`PrintLetterDelay` 仅在当前图块指针位于下方六行且 BG 自动传输开启时提出一次性请求；`GbcPrepareVBlank` 在预备窗口调色板之前选择下方区域，遇到待消费的调色板批次、静态全屏调色板重建或传输关闭则使用原刷新次序。没有导入 Polished Crystal 字库，也没有重写 `ScrollTextUpOneLine`。
- [x] **文字速度与存档不变**：Fast=即时、Normal=1 帧、Slow=3 帧（沿用项目现有选项），未改变 `wOptions`、字库、滚行等待、SRAM。此前仅调整 Slow 为 2 帧的候选已由用户撤销，不属于正式 205。
- [x] **用户实际录像范围**：用户提供 205 NPC 对话录像，并将 204 和 PC 的录屏用作观感对照；205 Normal 的逐字显示更连续，205 Slow 仍为原 3 帧节奏。录像未见明显 NPC 对话花屏；这不是战斗、菜单、两种 ROM 或全部显示场景的全面验收。
- [x] **独立构建版本管理**：正式 Red/Blue 显示 `TEXT-5.62.205`；编译期可选战斗测试 ROM 仍显示 `B-5.62.204-T09`。常规功能版本升级不自动修改测试设施代号；`Makefile` 的独立测试对象和入口不变。
- [ ] **本地剩余最小测试**：正式 Red/Blue 构建与链接、查看新 MAP；Normal/Slow 的普通 NPC 长对话，战斗文字与 HP/HUD 更新、对话结束返回地图时的调色板，以及必要时独立测试 ROM 的旧标签检查。特别观察其他屏幕区域短暂延后刷新的可能。AI 未构建 ROM、未进行 Git Commit/Push。
- **准确 Git 基线**：最新用户提供的干净 `BATTLE-5.62.204` HEAD `6d87cab1c761adae4ff58d4fcaa997fd4a502296` → 当前清理 `TEXT-5.62.205`；清理增量以前次已应用的 `TEXT-205-001` 为前置，基线全量从 204 HEAD 出发，两者互斥。详见 `docs/TEXT_REFRESH_205_REVIEW.md`。

## IMP-5.62.206 / 独立测试模式 T10（待编译／待实机验收）
- 在已交付 `IMP-5.62.206` 变身者功能上，向测试 ROM 保留的 Pokey 菜单增加 `IMPOSTER TEST` 子菜单，共 15 个选场景；原 01 SPIKE／02 2-HIT／03 RECOIL 保留。只在 `BATTLE_TEST_BUILD` 生效；正式 ROM 仍为 `IMP-5.62.206`，测试 ROM 标记 `I-5.62.206-T10`。
- 覆盖玩家／敌方首发，玩家中途换入、昏厥补位，训练师敌方主动换出／昏厥补位，Fly／Dig 失败，百变怪对百变怪，离场重新入场，双倒延迟，替身、敌方换目标不重触发、阿罗拉形态、扩展技能身份和失败后手动 Transform。具体操作与预期详见 `docs/BATTLE_TEST_BUILD.md`。
- 待验：用户本地 `make red/blue/test-red/test-blue` 编译与 MAP/Bank、Pokey 四选一及五页菜单的 A/B 行为、15 场景逐项录像。场景 05 的主动换人是脚本在回合边界调用真正的 SwitchEnemyMon，不证明 AI 回合决策；双倒必须自然发生才证明延迟变身。
- 本轮没有修改正式 ROM 战斗逻辑、存档结构或地图对象。禁止把静态审查／补丁回放写为 ROM／手机 PASS；正式验收清理和 Git 日志等用户要求后再进行。


## IMP-5.62.206 / 独立测试模式 T11 — 修复敌方换人及合并场景（待验）
- 用户实机指出 T10-05 在回合边界插入 `SwitchEnemyMon`，使敌方该回合可能再次行动。修正仅在测试 ROM 的原生 `TrainerAI` 行动槽进行一次性强制换人，以 Carry 标志结束敌方行动；**没有修改正式版训练师换人后手优先级，也没有修改变身核心或旧三组测试**。
- **合并**：03 玩家换入+原 09 离场再入场；06 Fly 自动失败+原 15 失败后手动 Transform；12 原不重触发+双方同回合换人。合并后仍保留五页共 15 个菜单位置。
- **新增/替换**：09 敌方百变怪在训练师首发倒下后补位；12 双方同回合换人、变成换人前目标并不重复触发；15 Juggler 的原生随机 `SwitchOutAI` 对照场景。05 第二回合在敌方行动槽执行换人，不再于 round boundary 直接换；06 第三回合把敌方 Fly 改为 Splash 以方便可靠的手动重试。
- 测试版标记 `I-5.62.206-T11`；正式 ROM 仍为 `IMP-5.62.206`。具体操作、可重复与随机测试的区分见 `docs/BATTLE_TEST_BUILD.md` 的 T11 节。开发期未编译/未实机回测/未生成 Git 提交日志。新增补丁须由用户选择增量或基线全量之一应用，不能叠加。


## IMP-5.62.207 / TEST-207-T12（开发待验，2026-10-24）

- 测试场景菜单改为 `PAGE x/5`：仅在 PAGE 行左右切页，翻页后光标固定在该行；A 不触发，B 取消；仍是 15 项测试，不改队伍/场景配置与旧三组。
- 入场自动变身在 Battle Animation ON 时播放原版 Transform 的完整动画（包括图形替换），并恢复此前保存的动画 ID/type；动画 OFF 仍直接重绘。手动 Transform、失败判定、出招/换人行动优先级、Party 永久技能数据不变。
- 正式 ROM 版本 `IMP-5.62.207`；测试 ROM 缩短为 `TEST-207-T12`；仍需要用户本地构建及 ROM 实测。
- 用户已反馈 T11 重点抽查约四项没有观察到异常；15 原生 AI 换人通过快速存读档看到了概率触发，无需反复重复；本反馈不能扩大为全部 15 项及 T12 已验收。
- 最小后续测试：菜单跨页与取消、01 入场新动画、05 或 12 的换入回合、按需动画关闭路径。更多历史场景无回归信号不强制重测。


## TEST-207-T13 — Pokey 精简对话与测试二级菜单（待用户快速验收）

- [~] **Pokey 单条提示**：从公共 `GameVersionText` 获取版本并显示 `Ver: TEST-207-T13` / `Start test?`，保留 YES/NO，删除第二段操作提示与旧 RUN-009 警告；测试版以外的 NPC 和菜单均不改变。
- [~] **按用途分成两大类**：一级仅有 `SUBSTITUTE TEST`（二级为原 01 SPIKE、02 2-HIT、03 RECOIL）和 `IMPOSTER TEST`（原 15 场景五页）。保留所有 18 项测试的队伍/触发设置与既有 PAGE 左右翻页行为。
- [ ] **最小设备复测**：YES/NO、两个子菜单选择和取消、替身一项入场、IMPOSTER 首/末页翻页与退出。既有变身者场景已由用户专项观察且无新异常，本轮不要求再逐一重跑 15 项。
- **交付状态**：相对于用户上传的准确 T12 Worktree 生成增量；经 ZIP 内 `current_worktree.patch` 反向还原的干净 `TEXT-5.62.205 / HEAD 54b4eb5f` 生成累计全量。无 ROM 编译/链接/手机实测，无 Git Commit/Push；本轮不生成提交日志。正式 ROM 仍 `IMP-5.62.207`。


## TEST-208 / T14 测试入口优化（待用户验收）

- Pokey 去掉旧的 `Start test?` YES/NO；对话直接进入两个分类。删除 `TX_RAM wBuffer` 显示版本的脆弱路径，菜单底部以 ROM0 的 GameVersionText 绘制简短 `TEST-208`。
- 重构菜单的屏幕缓存与退栈：`SUBSTITUTE TEST` / `IMPOSTER TEST` 按 B 回 `SELECT TEST`，顶层 B 才退出；首次进入无 PAGE 菜单选第 1 项，有 PAGE 菜单选 PAGE，左右翻页保留 PAGE 光标。
- 新增 `docs/IMPOSTER_TEST_REVIEW_T14.md`，归档变身者规则、原 3 项替身交互、15 个当前场景、用户测试范围与独立审查要点。所有战斗夹具和正式 ROM 的变身核心保持不变。
- 本轮未由 AI 编译 / 链接 ROM，也没有运行设备验证。用户已反馈原有场景未发现明显问题，本次只需最小菜单回归，尤其取消与版本显示。不得提前视为 Git Commit。

## IMP-5.62.207 / 变身者入场自动变身功能（正式收口，2026-10-24）

- [x] **入场触发**：玩家与敌方百变怪在首发、主动换入及昏厥补位时自动尝试变身；双方同时昏厥时等待新敌方目标装载后再消费一次性挂起标志。
- [x] **复用原 Transform 核心**：沿用当前项目对 Fly/Dig 半无敌目标、施术者已变身、同物种且同运行时形态的失败判定；自动失败静默返回，不额外消耗行动或 Transform PP。成功复制战斗临时数据与扩展招式身份，不覆写 Party 永久四招或目标 HP。
- [x] **动画**：Battle Animation 开启时播放原生 Transform 动画；关闭时直接重绘。手动 Transform 保留原执行路径。
- [x] **用户验收反馈**：用户确认本轮相关功能与测试场景均已测过，未发现问题。该记录是用户反馈，不代表本环境另行编译／链接 ROM 或完成联机验收。
- [ ] **独立边界**：联机双端同步、异常战斗终止后再开战、全部地区形态组合及正式／测试 Red/Blue 的新 MAP 尚无本环境构建证据；只在出现相关需求或风险时专项复核，不重复要求已验收的 18 个场景。
- **提交拆分**：本功能单独作为第一笔 `feat(battle)`；测试 ROM、NPC、场景夹具和分页菜单属于第二笔测试工具提交。正式 ROM 版本 `TEXT-5.62.205 -> IMP-5.62.207`。

## TEST-209 / T15 测试工具与菜单验收收口（2026-10-24）

- [x] **测试菜单**：Pokey 直接进入 `SELECT TEST`；主菜单为 `SUBSTITUTE TEST` 与 `IMPOSTER TEST` 两类；子菜单 B 返回上层，根菜单 B 返回地图。IMPOSTER 五页各三项，进入时默认 PAGE，左右翻页保持 PAGE 光标，边界不循环；底部版本直接显示 `TEST-209`。
- [x] **BG 状态恢复**：进入时保存 `H_AUTOBGTRANSFERENABLED` 原值；退出或确认场景时恢复地图、等待一帧完成图块传输，再恢复原开关值，避免原值为 0 时遗留菜单图块。
- [x] **场景与用户反馈**：保留 3 项 Substitute + 15 项 Imposter 场景。用户确认相关功能与测试场景均已测过、未发现问题；无需再次逐项重跑。
- [x] **风险复核**：动画脚本标志由原生 `MoveAnimation` 结束流程清理；双倒挂起标志有玩家新入场重置及敌方有效补位消费。没有静态证据要求改动正式战斗核心。
- [ ] **工程验证边界**：本环境未执行 ROM 编译／链接或生成新 MAP；联机双端、异常战斗终止后的新战斗仍需有针对性时再专项检查。
- **提交拆分**：测试 NPC、场景夹具、分页菜单、测试版本标签及相关说明独立作为第二笔 `test(battle)`；依赖第一笔 `feat(battle)` 的正式变身者运行时功能。


## TRF-5.62.208 / TEST-210 — 手动 Transform 成功后同回合执行复制招式（开发待验）

- [x] **续执行入口**：`TransformEffect` 改为短 `callab` 网关，浮动 ROMX 的 `TransformMoveFollowup_` 调用共享 `TransformEffect_`。成功结果通过 Carry 明确返回；网关按 Mimic 的 HL continuation 约定清理 `JumpMoveEffect` 临时返回地址，再进入 `CheckIfPlayerNeedsToChargeUp` / `CheckIfEnemyNeedsToChargeUp`，不重跑行动前状态检查，也不新建第二个回合。
- [x] **玩家选招**：直接手动使用 Transform 并成功时，打开普通四招菜单；选择复制招式后重载当前招式数据，执行该招的正常 PP、EXT 身份、蓄力、命中、MoveDex 与伤害流程。该早期版本原本按 B 会错误执行高亮槽，已由 TEST-215/type 3 修复（按 B 无效）。Link 不能二次交换招式槽，因此沿用 Mimic 的同步方式，从复制槽随机选择。
- [x] **敌方选招**：敌方直接手动使用 Transform 并成功后，从新复制的敌方四槽随机选取一个非空招式；若列表异常全空则回退 Struggle。失败、已经变身、同物种同运行时形态、Fly/Dig 半无敌目标均不进入续执行。
- [x] **边界隔离**：只对根行动本身为 Transform 的成功分支追加复制招式；由 Mirror Move／Metronome 等派生出来的 Transform 不额外生成第二层行动。自动 Imposter 继续直接调用 `TransformEffect_`，不会弹出手动选招菜单或额外攻击。
- [x] **版本／文档**：正式 ROM 标记 `TRF-5.62.208`，测试 ROM 标记 `TEST-210`。既有 3 项 Substitute + 15 项 Imposter 测试夹具不变；本轮不新增菜单场景。详细规则与最小测试步骤见 `docs/TRANSFORM_SAME_TURN_FOLLOWUP.md`。
- [ ] **用户最小验收**：玩家侧成功 Transform 后选择复制招式并在同一行动中执行；敌方可用 Transform 的非 Ditto 使用者成功后会随机执行复制招式；Fly/Dig 失败不追加招式；确认 Transform PP 与复制招式临时 PP 各扣一次、扩展招式身份正确。Battle Animation ON/OFF、红蓝双构建、Link 双端同步与新 MAP 尚未由本环境验证。
- **Git 基线**：本轮用户上传 ZIP 声明分支 `常规功能备份`、干净 HEAD `eae3e430690fcc798083887b09d44e891717cead` / `TEST-209`；本阶段只制作开发补丁，不 Commit/Push、不生成正式提交日志。

## TEST-213 / TRF-5.62.208 — 手动 Transform 续招菜单旧屏缓存修补（待用户 ROM 验证）

- [x] 已阅读用户 `06测三次.mp4`；录像显示在 06 后续回合玩家成功 Transform 并选择复制招式时，已落地的敌方精灵图像可能被异常抹除。这与 Fly/Dig 正常隐藏**施招者自身**的动画不同。
- [x] 静态定位：回合开头 `SaveScreenTilesToBuffer1` 可能保存敌方升空后的隐藏图；原 `TransformMoveFollowup_` 第二选招菜单结束后无条件恢复旧 `wTileMapBackup`。候选改为第二选招前刷新当前画面缓存，不改 Fly/Dig 状态和战斗行动。
- [x] 测试版本 `TEST-212 → TEST-213`；15 项测试矩阵不变，正式 `TRF-5.62.208` 不变。
- [ ] TEST-213 ROM 尚未由项目所有者本地编译/验证。优先重跑 06 后续成功 Transform→Fly 并看比雕图像、01 普通续招、08 正常蓄力；必要时 07 的 Dig 恢复。检查正式/测试 Red/Blue MAP/Bank 和动画开关。
- [ ] 本轮不代表 15 项均完成验收；不执行 Git Commit/Push。
- **增量基线**：准确已交付 `TEST-212` 开发候选；累计全量基线：`eae3e430690fcc798083887b09d44e891717cead`（此前 ZIP 导出的 HEAD），不得互叠补丁。


## TEST-214 / TRF-5.62.208 — 复杂交互优先的双向 Transform 矩阵（开发待验）

- [x] **以实际 TEST-213 工作区为起点重排测试菜单**：保留 TEST-213 玩家第二次选招菜单前刷新画面缓存的修复；15 个槽位改为玩家／敌方后手 Fly、Dig、EXT、KO、Substitute 镜像，另保留 PP/RESTORE、真实双方同回合换入、双方同物种变身失败及两项先手蓄力对照。简单的先手／后手 Tackle 场景不再占用主菜单。
- [x] **组合时序**：01–04 串联第一次对半无敌目标变身失败、下一回合目标完成 Fly/Dig、后手 Transform 成功并执行复制的 Fly/Dig；05/06、07/08、09/10 分别覆盖 EXT、KO、Substitute 的玩家／敌方镜像。
- [x] **测试构建隔离**：敌方固定槽 1 仅用于 `$41/$43/$45/$47/$49/$4e`，并要求 `wTestSuiteGuard == $5a`；玩家 EXT 身份只在 `$45` 回合边界注入。正式 Transform／Imposter 算法、正式版本 `TRF-5.62.208`、Party/SRAM/WRAM 布局与原 3 项 Substitute 测试不改。测试标签为 `TEST-214`。
- [ ] **最小验收顺序**：先测 01 的敌方图像缓存问题，再测 02 镜像；之后 03/04 Dig、05/06 EXT、09/10 Substitute；最后检查 07/08 KO、11 PP/RESTORE、12 AUTO-BIDIR、13 BOTH-FAIL 和 14/15 蓄力对照。所有结果仍待用户本地编译／实测。
- **基线与交付**：用户上传 `TEST-213.zip` 的导出 HEAD 为 `eae3e430690fcc798083887b09d44e891717cead`，源码为包含未提交 Worktree Patch 的实际工作区。增量补丁以该 ZIP 的 TEST-213 工作区为前置；累计全量从该 HEAD 重建并包含此前工作区差异与 TEST-214。两份补丁只择一应用，不叠加。
- **验证边界**：AI 不编译／链接 ROM、不生成 MAP、不执行 Git Commit/Push。静态源码与补丁回放不等于 TEST-214 游戏通过；15 项均未验收。


## 城都 P2-003（REG-5.62.214 / TEST-221，待构建及实机）

- [x] 已在旧保存块复用六个未引用地址，建立地区+稳定 local ID 当前/前一地图身份和双 magic 校验；不占地区图鉴 $D7A4–$D7AB。
- [x] 新游戏初始化、旧存档读档归一化、存档前同步地区身份；当前仍 0 张已激活城都地图。
- [ ] 用户四目标可用构建及 MAP 验证，重点 ROM0、Bank $41、存档块地址不变。
- [ ] 最小实机：既有旧档继续→存档→读档；新游戏初始化→存档→读档。
- [ ] 首次城都地图正式接入前增加地图切换的地区身份提交点及失效回退；不得用旧城都编号别名。


### REF-336 batch Johto Pokecenter development candidate (awaiting user ROM/device verification)
- Enabled Gold 5x4 shared treatment center 1F for Ecruteak, Olivine, Cianwood, and Mahogany, using stable physical IDs 160, 30, 42, 77.
- Outdoor door source coordinates Gold (23,27), (13,21), (23,43), (15,13). Existing gatehouses/warps remain unchanged. 52 -> 56 active maps; 119 -> 131 registered warps.
- Two exit carpets, one nurse, last-successful-heal ID, original town-map landmark and existing Fly unlock only; PC storage/2F/extra NPCs deferred.
- User to build Red/Blue/TEST MAPs and confirm ROM0 >= 64B; review ROMX headroom, cross-town transfers, floor edge and four START selections on a handset. No assistant ROM build/link, Commit or Push.

### REF-339 联合洞穴边缘/颜色问题（2026-11-04，用户截图反馈）

- [x] Gold 原始 Border `$09` 与 RPP 专用 `$21` 黑边框差异已定位，1F/B1F共用边框。
- [x] 使用已有像素相同的不可通行 tile `$05` 替换 `$21` 黑色块内容（仅图外填充，不动地图布局/传送）。
- [ ] **用户实机验收**：1F/B1F四周显示的洞穴背景是否与金版相符，是否保持图外阻挡及上下楼。
- [x] **联合洞穴固定暗色调色**：Gold 原版 `UnionCave1F/B1F/B2F` 地图属性均为 `PALETTE_NITE`，不随昼夜切换。当前已开放的1F/B1F使用完全对应Gold NITE RGB5的 `CAVE_*` 颜色；不是 `PALETTE_DARK`（需要闪光）模式。待用户手机画面验收。
- [ ] B2F 暂不开工，等待本层边框和调色问题解决。

### REF-339 联合洞穴固定 NITE 调色（开发候选，待手机验收）

- [x] 对照用户 Gold 源码 `data/maps/maps.asm` 的 `UnionCave1F/B1F/B2F = PALETTE_NITE` 与 `engine/tilesets/timeofday_pals.asm` 固定夜间标志，纠正此前把洞穴看作随时间变色的错误。
- [x] 用原有 `CAVE_GRAY/RED/GREEN/BLUE/YELLOW/BROWN/LIGHT_BLUE` 替代 `JOHTO_UNION_CAVE` 的 `INDOOR_*`；七组 RGB5 与 Gold `gfx/tilesets/bg_tiles.pal` NITE 逐组匹配。
- [x] 继续保留上一批的 1F/B1F 金版边缘和 B1F 楼梯调色、Warp、Surf、水域碰撞；B2F 未开放。
- [ ] 本机 Red/Blue/TEST 编译、MAP 空间、1F/B1F 固定暗色效果、楼梯/Surf/边缘和旧存档需由用户验证。
- [ ] 下一阶段一层一层推进B2F；不再为联合洞穴规划随时钟切换配色。
