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

# REF-376D@ — 潮旋演出与海水

队伍菜单只登记动作，返回地图后与 A 键共用 Gold 顺序的消障演出；海路三图使用 Gold 水纹、花朵和潮旋调度及水色暂存。事件、存档、地图地块和连接保持不变。

# REF-376C@ — 招式名称段迁移

仅调整 Move Names 的 ROMX Bank，不更改名称、战斗、动画、地图、存档或事件。 详见 `docs/REF376C_MOVE_NAMES_BANK_RELOCATION.md`。

# REF-376B@ — 潮旋视觉修复

恢复 Gold 四帧潮旋环境动画，修正九条相邻地图预览条带；不改变实际换图坐标、事件、碰撞及 SRAM。详见 `docs/REF376B_WHIRLPOOL_VISUAL_SEAMS.md`。

# REF-376A@ — WHIRL-01 测试候选

41 号水路原版四处潮旋增加 A 键与城都队伍菜单入口，Surf 状态下可按 Gold `$07 → $36` 地块消除，仅开放原潮旋碰撞格；暂不要求徽章，不增加事件或存档字段。未编译、未设备验收，四个漩涡列岛入口仍关闭。

# CLEAN REF-375｜暗洞 Flash 自动询问

关东岩山隧道两层在未照明且队伍成员已学会 Flash、取得 Boulder Badge 时询问；城都黑暗穴两图和擂钵山四层暂不检查自动 Flash 徽章。每个洞穴家族每次访问最多询问一次；出洞重进重新判断。Yes 显示实际成员昵称，播放 Gold Flash 音效并在白光峰值切换地点牌；No 保持黑暗并直接交接地点牌。手动 Flash、其他场地技能、地图及存档布局不改。用户认可 375S 过渡观感，完整设备验证未执行；见 `docs/CLEAN_REF375_AUTO_FLASH_FINAL_REVIEW.md`。

---

# CLEAN REF-372｜TM/HM 机器与升级招式整理（正式候选）

> **唯一对外发布标签：`REF-372@`。** 上一次正式版本为 `REF-371@`（分支 `常规功能备份`；导出记录 HEAD `58d15635e269d0e5d51365894decc22935002aec`）。开发过程中的字母后缀只是未提交候选，不代表独立的 Git 版本；正式结果见 `docs/CLEAN_REF372_TMHM_FINAL_ACCEPTANCE.md`。

- **恢复**：TM01 百万吨重拳、TM11 泡沫光线、TM12 水枪、TM50 替身、HM05 闪光；2号道路助手给予 HM05，玉虹游戏城以 7700 代币兑换 TM50；玉虹百货仍提供 TM37 喷射火焰。
- **保留**：TM04 钢翼、TM16 铁尾、TM20 金属爪、TM21 终极吸取、TM23 龙息、TM30 暗影球、TM34 头锤、TM35 原始之力、TM36 岩石封锁、TM37 喷射火焰、TM41 燕返、TM43 恶之波动、TM49 魔法闪耀等既有机器用途。
- **新增/补齐升级途径**：吹飞、忍耐、聚宝功、愤怒、龙之怒、瞬间移动、自爆，以及梦幻的炸蛋、生蛋、神鸟猛击、三重攻击；遵守前形态会学则正向进化保留、宝宝形态不自动反向继承。
- **地区形态**：按七个字节的实际槽位修正全部已确认的错行、补齐独立形态机器资格，并保留测试用 TEST ROM 玉虹大厦助手；后者不出现在普通红/蓝版。
- **边界**：尚无本次四目标 ROM 编译、实际 MAP 空间、手机机器教学/闪光/兑奖等运行验收；不把静态测试当作实机通过。按项目规范准备两笔 Git 提交，由用户在真实仓库执行。

---

# CLEAN REF-369｜冰之通路怪力／玩家落洞阶段收口

> 当前正式整理口径：`REF-368@` → `REF-369@`。以下说明是当前实现与验收边界；下方 `REF-369A@`～`REF-369V@` 条目为开发过程历史，不可把中间阶段的“未开放”“已修复尝试”当作当前事实。完整审计与后续计划见 `docs/CLEAN_REF369_ICE_PATH_STRENGTH_PIT_ACCEPTANCE.md`、`TODO.md`。

- **当前实现**：五张冰之通路地图的楼梯／出口／滑冰；B1F 四块怪力石头的方向碰撞、四洞状态与落洞反馈；B2F 对应落石；玩家四个 PIT 单向落至 B2F；黑色静音洞穴过渡；Gold 风格局部烟尘；洞穴灰紫石头；B2F 保存返回不再出现已复测的花屏。
- **明确保留的差异**：Gold 烟尘精确并发/逐帧未做等价证明；B2F 已落石头可能在玩家落地后才显示，上一轮无效 `UpdateSprites` 预刷新已撤销；关东使用原有推石动画但取消整块闪烁，双子岛落石事件未重写；骑车进入 ICE 的项目自定义策略保留。
- **尚未实现/验收**：Rock Smash、NPC、野怪、道具与相关剧情；城都 Fly 与 Gold 地点顺序差异；关东双子岛非正常上岸嫌疑；REF-369A 旧 SAV 的 D855 历史风险；完整四洞/四石头/旧档/四目标 ROM/MAP/全量审计。用户对 REF-369V 当前核心体验表示满意，**不等于上述事项已全部验证**。
- **本次清理原则**：不改游戏行为，只正式化版号与工具/文档；正常功能首次提交，工具/回归及文档第二次提交。见最新项目规范。

---

## REF-369Q@ · Gold boulder-anchored dust tracking (development)

Johto Gold dust tracks the accepted boulder sprite and captured push facing rather than the target tile or live player input. It freezes at the last visible sprite position after PIT disappear. Keeps Kanto path, save bits, text and quake unchanged. Source-only checks; ROM/device Gold visual matching pending.

## REF-369P@ · Ice Path fall text and Gold temporary dust lifecycle (development)

B1F boulder fall feedback now invokes map text ID5 via DisplayTextID (wait/close/restore) instead of raw PrintText; START clears stale transient dust. Johto dust begins with the accepted push and snapshots its target cell position, so hiding the stone cannot drag its dust away. Kanto event and collision paths unchanged. ROM/device acceptance outstanding.

## REF-369O@ · Gold Strength movement/dust and SFX frame correction (dev)

RPP overworld Strength movement uses 16 logical (30 Hz) steps = 32 rendered frames; its Gold dust must persist 64 rendered frames (2x movement) and cycle visual phases every four rendered frames. The push-to-pit check remains after the complete step, the stone disappears before pause/strength/earthquake, and Johto no longer plays the extraneous RPP SFX_CUT after each push. Kanto still plays its original legacy sound and uses its old no-flash dust. ROM/device validation outstanding.

## REF-369N@｜Gold Strength 烟尘四角组成纠错（开发态）

Gold FacingBoulderDust1/2 均为四个相同 8×8 图案排列的 16×16 烟尘，修正 REF-369M 单 OAM 图块显示过小的问题。该烟尘随推动创建，掉洞后保留原临时状态，不额外重复生成。关东去闪烁与冰之通路震动不变；ROM、MAP、手机 Gold 对比待验收。见 docs/REF369N_GOLD_STRENGTH_FOUR_QUADRANT_DUST_DEV.md。

## REF-369K@ · Ice Path B1F only: remove shared-palette boulder flashing (development)

Keep the established boulder dust OAM motion but suppress the legacy rOBP1 initialization and eight palette flips only on Ice Path B1F. Other maps, notably Kanto Seafoam, continue to run unchanged legacy visuals. This is not yet a Gold-identical temporary dust lifetime or earthquake, and is unverified on device. See `docs/REF369K_ICE_PATH_NO_GLOBAL_FLASH_DEV.md`.

## REF-369H@｜冰之通路 B1F 推石撞固定岩石（开发态）
用户手机截图确认 REF-369G 可推动石头能与固定岩石/墙体重叠。根因是 stock `GetTileTwoStepsInFrontOfPlayer` 的 D/E 只代表前方一格（当前石头位置），旧 Ice Path 包装误当二格目标，导致所有源石头 FLOOR 格被误判为合法推动。现在根据 `$ffdb` 朝向再推进地图坐标一格，才查 Gold WALL/FLOOR/ICE/PIT；保留 sprite 碰撞、已满坑禁止、存档位、落洞演出，玩家 PIT 仍关闭。新增 20×36 四方向逐格参考检查、墙/边界/坑专项与负向故障注入；详见 `docs/REF369H_ICE_PATH_PUSH_TARGET_COLLISION_DEV.md`。待新版 ROM 手机验收。

## REF-369G@｜冰之通路四块怪力石头落洞反馈（开发态）
以 Gold `IcePathB1F.asm` 原版石头落洞演出为依据，补上四块石头落入未填 PIT 后的 30 帧停顿、Strength 音效、80 步地震和文字提示，继续保留独立 PIT/石头事件位、源图隐藏与下层静态落石显示。REF-369E 保存花屏修复和 REF-369F 边界修复不变；玩家踩洞仍封闭，四块石头完整实机碰撞和落洞流程仍需测试。详见 `docs/REF369G_ICE_PATH_BOULDER_FALL_FEEDBACK_DEV.md`。

## REF-369F@｜修复冰之通路外围岩石边界（开发态）
按 Gold 地图属性核对，B1F 与 B2F Mahogany 地图对象边界块应为 `$19` 岩石，却被早期 REF-367K/368A 误设成 `$09` 地面。只修正两处 Border Block，保留 REF-369E 隐藏精灵修复、不动 `.blk`、Save、事件位、碰撞及 BANK0；新增五层及负向审计。详见 `docs/REF369F_ICE_PATH_GOLD_BORDER_CORRECTION_DEV.md`。用户已确认 REF-369E B2F 保存后不再花屏；本轮地图边界仍需手机验收。

## REF-369E@｜冰洞 B2F 保存返回隐藏落石精灵 ID 修复（开发态）
撤销 REF-369D 无实机效果的 Save 返回图块重载；修复 B2F 四块未落石头（及 B1F 已掉落石头）将 Sprite ID 写 0 的逻辑。由于 HOME CloseTextDisplay 后的 InitMapSprites 会读取全部对象图片 ID 并减一，零 ID 下溢到 $FF 越出 SpriteSheetPointerTable。仅用非地图坐标 $FF/$FF 隐藏，保留合法 SPRITE_BOULDER 图片 ID 与分配槽，事件位及碰撞策略不变。尚须手机复测，不能宣称花屏已修，详见 docs/REF369E_ICE_PATH_HIDDEN_SPRITE_RELOAD_DEV.md。

# REF-369D@｜Ice Path Save 实际返回路径修复（待手机验收）

用户 REF-369C 视频明确 Save 后继续花屏。核对跳转发现 Save 实际走 `StartMenu_SaveReset → HoldTextDisplayOpen`，**完全绕开** REF-369C 所改的 `StartMenuPrepareClose`；此前的检查器误把旁路逻辑当作有效修复。REF-369D 将地图专属 atlas reload 放入真实 Save 调用链，去除错误的旁路修复，静态预算 Bank $04 +8B、ROM0 +0B；版本 REF-369D@，不更动事件位、地图和 SRAM。开发状态、未验证风险及补丁应用规则详见 `docs/REF369D_ICE_PATH_SAVE_LIVE_RETURN_DEV.md`。ROM/MAP 与手机结果仍需用户验证。

# REF-369C@｜Ice Path 保存后显示恢复候选

- [x] Save 返回路径只针对 Ice Path 在 START full-restore 关闭时重载现有 tileset atlas；自动识别有／无图鉴的 Save 菜单索引。
- [x] 复用 HOME 的 LCD-off tileset loader，不新增 BANK0、WRAM/SRAM 或存档位，不修改 REF-369B PIT 事件位隔离和迁移。
- [x] 新增恢复路径源码审计与 10 个错误注入用例，接入当前工程门禁。
- [ ] **待手机实测**：保存后是否立即恢复正常、有／无图鉴、普通地图及上下楼梯回归。用户旧视频只证明 REF-369B 花屏，并非 REF-369C 验收。
- [ ] 四石头与落洞仍为 WIP，ROM/MAP 和旧迁移总审计问题未收口。

详见 `docs/REF369C_ICE_PATH_SAVE_SCREEN_RESTORE_DEV.md`。

# REF-369B@｜第一阶段：存档事件位清查与隔离

- [x] 查清 D852–D855 每一位的当前归属；将 Ice Path PIT 状态改到 D852 bits 2–5、迁移签名用 bits 6–7，源石头状态使用 D853 bits 4–7。
- [x] 修正 REF-369A 的 `EVENT_9D7 / 8 + 1` 越界到 D855 的错误；迁移只清理 D852/D853 的 Ice Path 自有位，保留 Seafoam 与 Dig/Escape Rope 锚点，完全不碰 D854/D855。
- [x] 新增事件位所有权静态审计和迁移掩码测试；更新当前审计入口。
- [ ] **WIP，不计完成**：四块石头推行/碰撞、石头落 PIT、B2F 落石显示与存档恢复仍需独立分阶段实测；玩家 PIT 仍封闭，未实现坠落传送/动画。
- [ ] 旧 REF-369A 存档若曾触发 PIT，D855 原值无法可靠恢复；首次进入 REF-369B 前备份。ROM/MAP 与手机验证未进行。

详见 `docs/REF369B_SAVE_FLAG_ISOLATION_STAGE1.md`。REF-369A 旧事件分配说明已标记为历史错误，不再作为当前依据。

## REF-369A@｜历史开发代码（功能仍为 WIP）

四块 B1F 石头、Strength 接线、石头落洞、B2F 对应石头显示代码保留在 REF-369B 工作树中，但此前出现存档事件位冲突，且用户截图确认运行行为异常。**这些玩法不算完成、不算验收通过**；碰撞、推石、石头落洞、B2F 显示与读档恢复都需分阶段重新验证。玩家本人 PIT 传送仍关闭。REF-369A 的 D855 事件分配错误已由 REF-369B 第一阶段修正，旧分配不再使用。详见 `docs/REF369B_SAVE_FLAG_ISOLATION_STAGE1.md`。

# CLEAN REF-368｜冰之通路五层及冰面滑行动画正式收口（Git 双提交材料）

- 基线：`常规功能备份`／`cd88452a05e9399b469f12fe2c6c89dd532dfcfb`（正式 REF-367）；最新用户上传 `REF-368G.patch` 工作区，目标正式游戏版本 **REF-368@**。
- 五层 Gold 冰之通路、70 张活动图、188 条方向 Warp；保留楼梯、跳崖、洞穴逃离、合法地面自行车、自动滑行以及步行滑行固定脚步帧。额外保留用户手机工作区五处 `jr`→`jp` 跳转修正，绝不回退到上轮 AI 版本。
- **骑车边界明确保留**：ICE 上不能新上车；已骑车从 FLOOR 进入 ICE 仍保持骑行，不会自动下车（当前自定义策略，不等于 Gold 原版严格 DUNGEON 下车规则）。用户观察到骑车动画并表示可接受；如需强制下车应另起运行代码开发与手机复测。
- **尚未完成**：Strength 推四石头、PIT 四落洞、碎岩、道具、NPC 等；无本轮四版本 ROM/MAP 和 ROM0 空间证据，不宣称冰洞所有玩法或全量历史审计已经完成。
- 累计未提交变更既有游戏功能又有 `tools/` 审计/测试，按最新规范 **模式 A**：单一 ZIP 内三份补丁、两份日志；01（已安装用户 REF-368G → CLEAN）与 03（干净 REF-367 HEAD → CLEAN）互斥；再用 02 暂时撤回工具/文档进行功能提交，反向恢复 02 后提交工具/文档。Git Commit/Push 由用户自己执行。
- 详细基线、测试命令、历史失败、实测边界与交付步骤见 `docs/CLEAN_REF368_ICE_PATH_SLIDE_FINAL_ACCEPTANCE.md`。

# REF-368G@：冰之通路滑行固定脚步姿势
在 REF-368F 实际自动滑行基础上修正角色动画：步行状态滑行时保持朝向帧并清零步行动画计数，不再交替迈腿；玩家位置仍沿正常步进/滚屏移动。已骑自行车时不套用固定脚步，保留骑车动画。复核五层均有自行车入口：1F/B1F/B2F卡吉侧/B2F烟墨侧/B3F分别 818/251/44/36/75 个可新上车 FLOOR 格；673 个 ICE 格不可直接新上车。维持 70 图/188 方向 Warp；Strength/PIT 未做，ROM/MAP 与手机验收待用户。详见 `docs/REF368G_ICE_PATH_SLIDE_FIXED_POSE_DEV.md`。

## REF-368F@：冰之通路五层的实际自动滑冰
在真实玩家完整步进、下帧输入、普通碰撞与地图载入处接入 ICE 自动滑行。保存上一步方向并在冰面强制继续，碰撞后解锁转向，跨图/对战/脚本清除；五层 Gold role Bank 采用局部读取坐标返回 Z 标志。维持 70 图/188 方向 Warp；怪力石头和落洞仍未做。仍需 ROM/MAP 与手机验收。详见 `docs/REF368F_ICE_PATH_LIVE_AUTO_SLIDE_DEV.md`。

## REF-368D｜修复 B1F 楼梯、两张地图跃崖与洞穴退出
修复 B1F Gold 第八梯 `(11,27)` 原误写成第七梯 `(5,25)` 导致的硬阻挡与错传送；补足步入碰撞放行。1F 新接四个方向跳崖，Blackthorn B2F 六方向跳崖保持，两图均走真实 `HandleLedges` 公共入口；五层自行车 FLOOR 判断复核。对照黑暗洞穴补入冰之通路 Dig/逃洞绳室外来源记录与安全出口。活动图 70、方向 Warp 188。尚无 ROM/手机验收；ICE 滑行、Strength、PIT、碎岩、物品等未开发。详见 `docs/REF368D_ICE_PATH_STAIR_HOPS_FIELD_FIX.md`。

## REF-368C｜冰之通路最后地图 B2F 烟墨侧（ID97）
Gold 5×9 block / 10×18 格，B1F Gold #8 ↔ B2F 烟墨侧 Gold #1、B3F Gold #2 ↔ B2F 烟墨侧 Gold #2 四条路由已接，单向跳台/方向墙、地点牌、存档/Town Map/音乐已登记；70 活动图/188 方向 Warp。冰面暂普通行走，Strength 石头、PIT、Rock Smash、道具和 NPC 仍未启用。详见 `docs/REF368C_ICE_PATH_B2F_BLACKTHORN_FINAL_MAP_DEV.md`。

## REF-368B｜冰之通路 B3F 第四层普通步行候选
Gold B3F（ID98）开放，与 B2F Mahogany Gold #2↔B3F Gold #1 双向楼梯连通；Blackthorn Side（ID97）与 B3F 另一梯继续封闭。69 活动地图／184 方向 Warp；ICE、PIT、Strength、Rock Smash 与道具不新增。详见 `docs/REF368B_ICE_PATH_B3F_FOURTH_FLOOR_DEV.md`。

## REF-368A｜冰之通路 B2F Mahogany 单区开发候选
新增 Gold B2F Mahogany Side（ID96）单区普通行走、B1F↔B2F 一对双向楼梯、Ice Path B2F 地点牌、地图 Header 与音乐/存档/Town Map、FLOOR 允许新上车。68 活动地图／182 Warp；ICE 仍普通走路，B3F、另外一块 B2F、PIT 和 Strength 仍封闭。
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

## REF-367L：修复 Ice Path B1F 隐形怪力石头
- REF-367K 在 Gold B1F 四个固定石头坐标 (11,7)/(7,8)/(8,9)/(17,7) 提前实施硬阻挡，未生成对应可见对象，导致手机上看到无遮挡地面却撞墙。
- REF-367L 仅新增四个原版 SPRITE_BOULDER 静止对象，保持原版坐标及已有硬阻挡；未启用 Strength 推动/落洞和滑冰。专项审计增加对象数、坐标与阻挡一致性反向测试。
- ROM 编译、MAP ROM0≥64 B、手机显示与楼梯返回仍必须由用户验收。

## REF-367K@｜冰之通路 B1F 楼梯与普通行走开发候选
- Ice Path ID95 B1F（10×18 block／20×36 8x8 格）开放 Gold 资源、独立碰撞、Ice Path B1F 地点牌，1F ↔ B1F 两组 Gold LADDER 双向传送（1F #3/#4；B1F #1/#7），保持 Gold ordinal。
- B1F 四个 PIT、两处 B2F 楼梯保持封闭；四处 Gold Strength 石头坐标作为固定阻挡，暂不生成可推动对象。ICE 仍普通行走。ROCK SMASH、剧情、NPC、野怪未启用。
- 待用户 RGBDS 0.5.2 四版本编译、MAP ROM0≥64 B 与手机双方向楼梯/阻挡验收，不 Commit/Push。

## REF-367J@｜Ice Path 1F 楼层与自行车开发候选
- 地点提示改为 `Ice Path 1F`（使用原有楼层标记，不改变 Town Map）；ID70 允许在 Gold FLOOR／出入口地毯上使用自行车，不扩展到冰面上直接上车。ICE 滑行动作仍未接线。
- 其他城都多层洞穴的楼层地点牌缺项已登记 TODO，暂不处理。活动地图 66、Warp 176，B1F 楼梯保持封闭；ROM/MAP 与手机待用户验证。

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

## REF-367E 冰之通路 1F 专项（开发期，暂不开放）
- 遵循“一层一层做”：本轮**仅处理 IcePath1F ID70**，新增 96 个 Gold 8×8 图块的持久二进制、64 个 4×4 格区块、40×36 角色表的独立运行资源/12B Header 骨架及四条 Gold Warp 顺序。未修改 B1F/B2F/B3F 运行状态。
- Gold #1 `(4,19)`→Route44、#2 `(36,27)`→Blackthorn 为 DOWN 地毯；#3 `(37,5)`、#4 `(37,13)` 是通 B1F 的踏入楼梯，后两条在骨架中明确封闭，ordinal 不得压缩或误触发。
- 地图独立图像改用 `johto_ice_path_gold_96tiles.bin`，防止 `make clean` 删除 *.2bpp 资源。**1F 未链接至 ROM，仍 REF-366@、65 图／172 Warp**；当前尚无实际玩家滑冰接线、独立 tileset ROM0 碰撞安装与四版 ROM 验收。详见 `docs/REF367E_ICE_PATH_1F_STAGE.md`。

## REF-367D 开发前置｜Ice Path 原生滑冰方向状态控制（尚未链接游戏）
- 已新增 LR35902 原生滑冰方向记忆、继续强制朝向、撞墙退出与切图清零接口；按 Gold 五图 3,060 格逐格验证。当前**未接玩家步进**、不分配存档/WRAM、不启用地图；仍 REF-366@、65 活动地图、172 Warp。B1F Strength/PIT、冰洞专属图块和 Warp 仍待接线；Rock Smash 不做。详见 `docs/REF367D_ICE_PATH_NATIVE_SLIDE_HEADING_DEV.md`。

## REF-367C 开发前置｜Gold Ice Path 原生地形 ASM 进度（未启用地图）
- 在 REF-367B 资源和方向参考模型基础上，实现**未链接的原生 LR35902** ICE 滑动资格、Gold 方向墙与 HOP/PIT 前进一步判定，以及以 Gold 五图地形做实际 ASM 分支的逐格对照。暂未连接玩家方向键、场地动画、Strength、PIT 跨层和图形加载，**仍不能游玩**；版本保持 REF-366@，65 地图、172 Warp 不变，Rock Smash 延后。 `docs/REF367C_ICE_PATH_NATIVE_STEP_DEV.md`。

## REF-367B｜Ice Path 真实 Gold 滑冰/落洞/怪力模型（离线机制阶段，非 ROM 功能）
- 五张 Gold 地图新增 runtime block 资源，与源码块一致；新增未链接的 LR35902 角色查询草案和独立方向输入／冰面连续滑动、PIT 单向掉落、Strength 推石落洞的可执行参考模型与防回归测试。游戏地图尚未激活，REF-366@/65图/172 Warp 不变；不能称作已经可进入的 Ice Path。Rock Smash 继续延期，Strength 必须做。详见 `docs/REF367B_ICE_PATH_MOVEMENT_SPEC.md`。

## REF-367A Ice Path Gold 源资源准备｜非运行功能
- 已暂存五张 Gold Ice Path 地图的真实区块、独立冰洞图片/64 metatile/碰撞/调色参考及 3,060 格角色表；原版 22 Warp、673 ICE、4 PIT、8 HOP、78 方向墙已按格子冻结并有负向审计。**未启用地图、未修改 ROM、未开放洞口或冰面机关**。目标后续实现五图滑冰、Strength 推石入洞、各楼层和出入；Rock Smash/NPC/野怪/剧情继续暂缓。`docs/REF367A_ICE_PATH_RESOURCE_STAGE.md`。

## CLEAN REF-366@｜联合洞穴 B1F 阿露福遗迹两侧口（正式提交准备）
- 以已提交 REF-365@（HEAD `62a851e72ca00db23d4e7ac95aec83ee4d046804`）为全量基线，收口 REF-366A 开发候选。已活动 65 地图不变，注册 Warp 168→172；联合洞穴 B1F (3,3)/(3,11) ↔ 阿露福遗迹外围 (6,19)/(6,27) 两对方向、Gold ordinal、室外 CAVE 踩入与室内 DOWN 地毯碰撞维持候选行为；室外 CAVE 落地自动向下安全迈步。正式显示标签 `REF-366@`。
- 仅收口源码、审计工具和清理文档；Rock Smash、NPC、遭遇、剧情不做。用户反馈已能通过对应入口，但没有提供两处洞口完整正反向、四版本 ROM/MAP、存档及旧楼梯/冲浪的全部验收证据。不得将静态 PASS 冒充设备 PASS。
- 当前累计未提交差异同时含游戏 ASM 与 `tools/` 审计，按模式 A 两笔提交、三份 PATCH 与两份中文 TXT；完整限制见 `docs/CLEAN_REF366_UNION_CAVE_RUINS_FINAL_ACCEPTANCE.md`。

## REF-366A@ 开发候选｜联合洞穴 B1F 两处阿露福遗迹侧口
- 仅开放现有 Union Cave B1F(ID114) ↔ Ruins of Alph Outside(ID20) 两对 Gold 洞口；活动地图仍65，Warp 由168变172。遗迹外 (6,19)/(6,27) CAVE 踏入，B1F (3,3)/(3,11) DOWN 毯碰撞离洞；室外落点自动向南一格，B1F 目的地停在地毯。无 NPC/剧情/遭遇/道具/Rock Smash。
- 本候选须由用户编译 Red/Blue/TEST、检查新 MAP 和手机上下两口往返、方向限制、旧楼梯与水域回归；不得提前视作正式 CLEAN。

## CLEAN REF-365@｜黑暗洞穴 Gold 同层双区域与强制 Warp/Field Moves 入口审计（2026-11-10）
- 正式 Git 目标版本 `REF-365@`（相对已核实 REF-364 HEAD 加 1，去掉开发 C 后缀）。游戏运行 ASM 与资源沿用用户已反馈正常的 REF-365C：65 张活动地图／168 条 Warp，Gold 黑暗洞穴 ID190 ↔ ID99、Route31/45/46 三室外洞口、按角色地形的 Surf/Flash/Bike/HOP、ID99→ID190 `(17,1)` 自动下走 `(17,2)` 以及 Dig／离洞绳入洞来源保存。
- Rock Smash 技能和四块可碎岩石全部延期，不做 NPC／野怪／剧情／道具。工具提交新增实际 Warp 到达动作与公共 Bike 分派验收门禁，详见 `docs/CLEAN_REF365_DARK_CAVE_FINAL_ACCEPTANCE.md`。用户已确认洞内洞口及自行车修复正常；其余 Field Moves/旧档与四版新 ROM/MAP 未收到完整验收证据，不得宣称全部完成。
- 本轮累计有游戏 ASM 和 `tools/` 修改，按项目 `03_PROJECT_REQUIREMENTS.txt` **双提交模式 A**（功能、工具审计分开），清理交付 3 个 patch + 2 个日志；若当前手机已经打上工具门禁开发补丁，不能再套用本清理 01 的前置状态。
## REF-365C 追加｜全城都 Warp / Field Moves 入口防回归门禁（仅工具，不改游戏）
- 运行版保持 REF-365C@、65 图/168 Warp。`tools/johto_warp_field_entry_gate.py` 接入统一验证：冻结当前活动地图/路由库存，新增必须显式审查；沿八条 Dark Cave 路由和公众 Bike 入口追踪实际落点/自动迈步/危险格，检测曾漏掉的 ID99 自行车分派与 ID99→ID190 出洞迈步问题。Rock Smash 继续延期。详见 `docs/REF365C_WARP_FIELD_ENTRY_GUARD_DEV.md`。

## REF-365C@ 设备反馈修复｜洞内返程自动迈步与烟墨侧自行车（开发测试）
- 用户在 REF-365B 实机确认室外 Route45 进出正常，但同层洞内返程落点不会自动迈步；源码根因是 `JohtoPilotGateArrivalStep` 对 ID190/ID99 一律直接返回，漏判洞内返回目标。现在仅 **ID99 `(3,25)` → ID190 `(17,1)`** 的到达格在 Gold `CAVE` 上自动向下走到安全 `FLOOR (17,2)`；ID190 的 Route31/46 室外入口地毯和 ID99 的 `(3,25)` / `(23,3)` 都不额外移动（ID99 `(3,26)` 是墙，不能照搬）。保留方向限定和不连环 Warp。
- 用户反馈 ID99 无法使用自行车；根因是 `IsBikeRidingAllowed` 外层只分派 ID190，尽管 ROMX `JohtoDarkCaveBikeFloorAllowed349` 已兼容两张地图。已将 **ID99** 加到相同分派；仍仅 Gold FLOOR/合法地毯能上车，水、墙、跳崖和洞口不放行。ROM0/Bank0 未修改；场景走现有洞穴动画保护。
- 维护 `tools/johto_dark_cave_365_audit.py` 的两条实际调用链检查和错误注入测试，原 `test_rom0_relief_349.py` 的旧哈希比对通过剥离两张图专用新增分派恢复历史不变体，避免旧合同误报。使用 `jp z, .gateTop` 避免到达函数增长后潜在 JR 跳转过长。
- **保持不变**：65 张地图／168 条 Warp、31/46/45 室外路由、两个洞内方向触发、Surf/Flash/跳崖/Dig/离洞绳、Rock Smash 技能与碎岩物件延期；无遭遇、NPC、剧情。需要手机重新构建四版、审查 MAP、实测洞内返程和骑车，才可验收。未自行 ROM 编译／Commit／Push。

## REF-365 开发候选｜黑暗洞穴 Gold 同层双区域通路与 Field Moves（待 ROM/设备验收）
- 已把 ID99 Blackthorn side 接入第 65 张活动地图：30×36 Gold 角色碰撞、120 水格、14 定向跳崖、49 UP_WALL，独立 Surf/Flash/Bike/上岸判定；与 ID190 `(17,1)`→ID99 `(3,25)` 以及 ID99 `(3,25)`→ID190 `(17,1)` 使用不同 STEP_IN / DOWN 方向触发；Route45 洞口双向可登记，合计 168 条 Warp。
- Dig/离洞绳新增安全来源记录：户外从 Route31/46/45 进洞，洞内跨区不覆盖、存档保持；旧档无有效记录不强制返回治疗中心。野外遭遇、NPC、事件、道具未接入；**Rock Smash 技能和四块可碎石头全部延期，本版绝无可打碎对象**。
- 用户本机四版 ROM/MAP、ROM0≥64B 和 My OldBoy 正反向实测尚未完成。本批是开发源码，不是 CLEAN 正式验收。旧 REF-364 规划原文仅保留历史。`docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md`。

## REF-364 后续范围提示｜黑暗洞穴（只登记需求，尚未施工）
- 目前开放的是 Dark Cave 桔梗侧 ID190 ↔ Route31/46 的两对室外通路；**同层内部 ID190 `(17,1)` Gold `CAVE` 踩入 → 烟墨侧 ID99 `(3,25)`，返程从 ID99 的 `WARP_CARPET_DOWN` 向下触发**；ID99 与 Route45 尚未开放。原版无 B1F/B2F。
- 计划完成的地图基本功能包括两区域 Flash/Surf/定向 HOP/方向墙/Bike、四块 Gold Rock Smash、Dig/Escape Rope 按实际入洞来源安全返回，及全部室外/内部 Warp；NPC、训练师、剧情、物品和野外遭遇不在本阶段。Gold 没有 Strength 石头，不擅自增加。
- **本条只是未来需求**，不代表上述缺项实现。最新拓扑图/编号/验收合同见 `docs/JOHTO_DARK_CAVE_TOPOLOGY_AND_FIELD_MOVES_REF364.md`。

## CLEAN REF-364 TOOL-CLEANUP-2｜Union Cave 与 REF-364 现行审计收口
- B2F 审计不再冻结 REF-343 / 60 maps / 142 warps；Union Cave 测试覆盖 1F/B1F/B2F 三层 10 条洞穴路由与当前碰撞/楼梯规则。
- 当前 RPP header registry 与活动地图表为 64 张地图，注册 Warp 合同为 164 条；Surf、Town Map、音乐、Map Name Sign 与相关审计同步到当前 roster。
- 旧测试断言和故障注入锚点已更新到现行 Dark Cave / Burned Tower / 共享跳跃 guard / Surf 路径。详细验证与未完成输入见 `docs/CLEAN_REF364_TOOL_CLEANUP_2.md`。

## CLEAN REF-364 TOOL-CLEANUP-1｜离线工具去重（不改游戏版本）
- 预检查器唯一入口为 `tools/johto_table_assert_preflight.py`；根目录的字节相同副本已删除。
- REF-305 是当前 Gatehouse NPC 审计入口；6 行 REF-304 兼容转发 shim 已删除。
- 整类无条件跳过的 DEV-312 历史测试已原样归档到 `tools/archive/historical_tests/`，`.py.disabled` 不参与自动发现；被总迁移审计调用的 onboarding 审计模块保留。
- B1F-339、Collision-340 审计工具暂时保留。游戏版本仍为 `REF-364@`。详情见 `docs/CLEAN_REF364_TOOL_CLEANUP_1.md`。

## CLEAN REF-364｜图鉴地点 #054 去重
- `CheckMapForMon` 每组陆地／水面遭遇只记录一次 MapID，保证图鉴最终地点集合不变，并缓解 30B `wBuffer` 重复记录。正式版本 `REF-364@`；依据见 `docs/CLEAN_REF364_POKEDEX_HABITAT_ACCEPTANCE.md`。
- 地区形态遭遇是按地图+槽位区分，但图鉴 AREA 仍只按物种汇总，**尚未解耦**，本版不改地区形态显示；待另项设计。

## CLEAN REF-363｜双方训练师退场的 7 行同步与 CGB 属性保护（REF-361～363 合并提交）
- 由 CLEAN REF-360 已提交基线（用户补丁标注 `ab52a4620d5b262ede727d1a663995cf41192677`）一次合并 REF-361～363，游戏版本 `REF-363@`；原 REF-362 单独提交已由用户撤回。此前两个版本的退场改动只作为阶段记录，不再要求单独 Commit。
- `SlideTrainerPicOffScreen` 保留原 ABI，调用浮动 ROMX 实现。玩家向左 9 步、对方向右 8 步，各维持每步 2 帧；双方都暂停分三批的 AutoBG 更新并在每步通过 VBlank 单次提交完整 7 行 Tile ID，退出时恢复原 AutoBG 状态。玩家取 BG row 5～11，对方取 row 0～6。
- 统一使用 `$87` tile-only 复制，只更新 VBK 0，不改战斗 CGB 属性图；`home/vcopy.asm` 对 32-byte VRAM 行步进补齐跨 `$xxFF->$xx00` 的高字节进位。REF-361 曾错误使用按 Tile ID 查 palette 的 `WindowTransferBgRowsAndColors`，与战斗屏幕坐标 palette map 不匹配，导致局部跳色；已在后续代码中改正。原因与防回归规则保留在 `RPP_DEVELOPMENT_PITFALLS.md`。
- `363.mp4` 展示三次对方训练师向右退场（约 10.77、21.01、32.37 秒开始），可见位置以约 33 毫秒 / 8 像素的节奏推进，无明显分行错位或绿色/粉红跳色；此前 `362.mp4` 已覆盖男、女玩家向左退场颜色检查。录像不代表全部设备或战斗场景均已穷尽。
- 当前工作区全仓库 pytest 为 `908 passed, 35 failed, 196 skipped, 98 subtests passed`；原有 35 项历史失败未因此扩展。四种 ROM/MAP 构建与 Bank 余量仍待维护者归档。详见 `docs/CLEAN_REF363_BOTH_TRAINER_EXIT_ACCEPTANCE.md`。

## REF-362 阶段记录（原独立提交已撤回，并入 CLEAN REF-363）｜玩家训练师左退场原子刷新与 CGB 属性保护（2026-11-08）
- 游戏版本 `REF-362@`。玩家训练师向左退场继续使用 7 行单次 VBlank 图块更新、每步 2 帧；复制模式改为 bit7 tile-only，只更新 BG Tile ID，不重写战斗已建立的 CGB 属性图。`home/vcopy.asm` 补齐 32-byte VRAM 行步进跨 `$xxFF->$xx00` 的目标高字节进位。敌方训练师向右退场保持原路径。
- REF-361 初版把普通 `WindowTransferBgRowsAndColors` 属性复制路径用于战斗屏幕坐标 palette map，导致玩家训练师及对方 Pokémon 局部颜色异常；REF-362 保留 REF 自身 RGB555 / `W2_BgPaletteData` / `W2_SprPaletteData` 调色板体系，不移植中文版 Palette ID、颜色表、缓存或 loader。原因与防回归规则见 `RPP_DEVELOPMENT_PITFALLS.md`。
- 用户提供 `362.mp4` 并确认男、女主角均已实测；录像中未再观察到此前的绿色/粉红局部跳色，左退场流畅度保持。该验收只覆盖录像实际展示的场景，不扩写为所有硬件、战斗组合和四种构建均通过。详见 `docs/CLEAN_REF362_BATTLE_TRAINER_EXIT_ACCEPTANCE.md`。
- REF-362 定向静态测试 `40 passed, 1 skipped`；完整 pytest `908 passed, 35 failed, 196 skipped, 98 subtests passed`。未将历史失败写成全绿；Red/Blue/TEST Red/TEST Blue 最新 MAP 与 Bank 空间记录仍需维护者归档。

## REF-361 实施历史记录（并入 CLEAN REF-363）｜玩家向左退场 7 行同步刷新
- 用户实测确认 REF-361 左退场更流畅；女主角录像随后暴露 REF-361 普通属性复制路径的颜色问题，REF-362 已改为 tile-only 并由 `362.mp4` 完成男女主角颜色回归。REF-361 仅保留为历史阶段记录，当前实现与验收边界见 `docs/CLEAN_REF362_BATTLE_TRAINER_EXIT_ACCEPTANCE.md`。

## CLEAN REF-360｜Player PC 主菜单人物遮挡修复与 PC 菜单累计收口（2026-11-08）
- 游戏版本 `REF-360@`。Player PC 父菜单仅将原有一次 `UpdateSprites` 移到固定底部提示框 `TextBoxBorder`/`PlaceString` 完成后、BG 传输开启前；不增加刷新次数，不改公共精灵函数、宝可梦 PC、道具二级列表、数量框或存档。
- 本次累计收口 REF-357～REF-360：图鉴前卧室 Player PC 入口、父菜单优先显示与 B 松键门控、三条旧道具提问停用并保留注释、父菜单人物精灵遮挡时序修正。源码、版本、回归测试与维护文档同一次提交。
- 用户已明确确认 `360.mp4` 是 REF-360 ROM 实测；视频所覆盖的 Player PC 主菜单、道具存取/丢弃列表、数量确认和退出地图表现符合预期。该反馈不扩写为所有旧档、设备和所有菜单组合均已穷尽验证。
- 定向回归测试 128 项通过；完整 pytest 仍保留历史失败，详见 `docs/CLEAN_REF360_PLAYER_PC_MENU_ACCEPTANCE.md`。四种 ROM/MAP 的独立构建记录尚未归档。

### REF-360 实施历史记录（已纳入 CLEAN REF-360）｜Player PC 主菜单绘制后更新精灵遮挡
- 将父菜单既有 `UpdateSprites` 移至固定两行提示框绘制完成之后、BG 传输开启之前；不增加调用次数，沿用公共人物/地图精灵遮挡机制。针对人物压住 `What do you want to do?` 边框的单独问题；宝可梦 PC、道具二级菜单、数量框、B 松开与返回优化均保持原状。游戏版本 `REF-360@`；用户已确认 `360.mp4` 为本版 ROM 实测，最终验收边界见 `docs/CLEAN_REF360_PLAYER_PC_MENU_ACCEPTANCE.md`。

### REF-359 历史开发记录（已纳入 CLEAN REF-360）｜玩家道具 PC 旧提问不再抢占说明区
- Withdraw／Deposit／Toss 进入列表前的旧问句不再 `PrintText`；原调用、包装器、正文完整逐行注释保存。父菜单/数量提示、实时道具说明及 B 返回不变。版本 `REF-359@`。详见 `docs/REF359_PLAYER_PC_ITEM_QUESTIONS_DEV.md`。

### REF-358 历史开发记录（已纳入 CLEAN REF-360）｜玩家 PC B 返回提前显示父菜单
- 父菜单先画完（含两行英文固定提示），再等待上一轮 B 释放；既避免 B 长按连退，也不让等待遮住返回反馈。界面、存取、道具说明与宝可梦 PC 行为不变。游戏显示 `REF-358@`；详见 `docs/REF358_PC_RETURN_RESPONSIVENESS_DEV.md`。

### REF-357 历史开发记录（已纳入 CLEAN REF-360）｜#45 图鉴前开放卧室道具 PC
- 未取得图鉴：卧室 PC 直接进入原 Player's PC（Withdraw / Deposit / Toss / Log off），不提前开放 Bill's PC、Oak's PC 或 Pokémon 储存；存取流程与 REF-355/356 相同。
- 已取得图鉴：仍调用原 `ActivatePC` 进入完整 PC 菜单。领取图鉴时博士在获得音效后增加独立英文提示，说明家中 PC 升级并开放宝可梦存取；原博士对白不变。弃用的锁定提示连同调用和文字在原 ASM 位置保留注释；版本 `REF-357@`。仅实施 #45，其他参考功能不移植。
- 开发测试及操作指引见 `docs/REF357_EARLY_BEDROOM_PC_DEV.md`；尚未完成本轮 ROM 构建与手机验收。

- PC 菜单回归修复：玩家 PC 的道具说明缓存原与父菜单光标同占 `$CCD3`，导致存取/丢弃按 B 返回时下方出现错误光标；改为复用非战斗时空闲的 `$CD0A` Battle Bag 缓存，并等待 B 松开才将输入交回父菜单。详见 `docs/REF357_PC_MENU_CURSOR_B_RETURN_FIX_DEV.md`；已根据视频定位，待新版 ROM 复测。

## CLEAN REF-356｜数量选择长按 / BUY 余额限购（2026-11-08）
- 对照 ROM-1.42H 非汉化提交 #47：共用数量框方向键 ↑/↓ ±1、←/→ ±10；四个方向同样在首次按住约40帧后每5帧重复。↑/↓ 单次新按可在1和当前上限首尾跳转；**同一次持续长按到边界便停住，松开并再次按下才能回卷**；←/→ 只截断到边界，不首尾跳转。
- 商店 BUY 依据余额和单价限定最大可选数量 `min(99, floor(余额/单价))`；不足购买1件时沿用原余额不足提示，结账时仍进行原有检查。SELL、PC 和背包数量框仍依照原库存上限，不改变存档、交易、全局菜单速度或 REF-355 的道具说明及 Flash 行为。
- 游戏版本 `REF-356@`。用户已反馈本轮操作实测正常，141 项相关定向源码/分支测试通过；这不是四种 ROM 全量构建和 MAP 空间核验的替代证据。实施记录见 `docs/REF356_QUANTITY_REPEAT_DEV.md`；功能、测试和文档同一次 Git 提交。

## CLEAN REF-355｜Player PC / 商店 SELL 说明 + Flash 暗洞限制（正式收口）
- Player PC 存入/取出/丢弃与商店 SELL 使用既有两行道具说明；BUY、五分类背包和交易流程不变。
- SELL 旧提示的**调用两行、包装标签三行、正文四行**保留为 ASM 注释，不编进 ROM；直接显示道具说明，相关原因见 `docs/REF355_MART_SELL_DESCRIPTIONS_DEV.md`。
- Flash 仅在未照亮的关都 Rock Tunnel 或城都 Violet Dark Cave 使用；失败提示需先松开 A、再按新的 A 才关闭。详见 `docs/REF355_FLASH_DARK_CAVE_ELIGIBILITY_DEV.md`。
- 游戏版本 `REF-355@`。用户已确认当前候选的 PC、SELL 与 Flash 日常使用表现正常；87 项相关源码专项测试通过。正式收口仅更新维护说明，不改候选的有效游戏汇编、测试或版号。四种 ROM 的本轮构建与 MAP 仍缺独立证据，不能以静态测试替代。

## CLEAN REF-354｜Spark / 扩展招式动画正式收口（2026-11-07）
- 游戏版号固定 `REF-354@`，保留已验收候选的 Spark DE 保护、扩展动画身份纠正、分类表 ASSERT 及 TEST ROM 六个场景；**此次 CLEAN 不修改战斗/地图运行 ASM，也不调整测试场景行为**。
- 用户 `REF354.mp4` 的 22/23/24/26/27 场景表现符合既定测试目标；24 的敌方物理 Spark 可观察到 120→71 HP（49伤害），25 敌方特殊 Spark 仍待录像。录像不等于所有伤害路径与全部 ROM 构建通过。
- 已确认但未在本版修复的未来扩展限制、Counter 待定规则、Wing Attack 原生兼容动画选择及剩余验收，统一登记在 [`docs/REF354_BATTLE_FOLLOWUP_BACKLOG.md`](docs/REF354_BATTLE_FOLLOWUP_BACKLOG.md) 与 `TODO.md` 首段；请勿将待办写成当前所有玩家都能触发的故障。
- 本次清理按用户要求，功能、TEST-only 夹具、专项测试与文档**同一次 Git Commit**；01 当前 REF-354 修正版→正式收口、02 干净 REF-353→同一最终状态互斥二选一，不隔离工具/文档。

# REF-354 TEST 复核：补足 Spark/EXT 测试场景队伍接线；用 120HP 目标及100防御使65威力区别一眼可见。操作/预期见 docs/REF354_TEST_SCENE_ACCEPTANCE_GUIDE.md。

## REF-354 开发候选：Spark 伤害寄存器和扩展动画身份修复
- 修复 Dynamic Spark 分类覆盖伤害基础威力 D 的寄存器约定，保留原65威力、烧伤分类和物理/特殊判断；255项普通分类新增编译期长度检查。
- 扩展招式保留自身兼容动画 ID，避免 EXT04/06/07/08/09/13/17/27 与普通专用动画撞号；EXT02 嬉闹专用动画不变。
- TEST Red/Blue 的 Pokey 菜单扩为9页27项，新场景22–27，正式版无夹具。`docs/REF354_SPARK_EXT_ANIMATION_DEV.md`。

## CLEAN REF-353｜洞穴与房门共用黑色转场（已完成用户录像核对，待工程构建）
- Rock Tunnel / Johto Dark Cave 的正常洞口共用黑色渐暗与 LCD-on 安全载图；Flash 仅改变洞内明暗，不再决定 LCD-off。暗洞渐暗表逆向读取起点 `+11`，保证末阶段全黑，不提前显示新旧图层。
- 用户 `353修复.mp4` 的 Rock Tunnel 路线四次进洞与四次出洞（开 Flash 前后）未观察到转场白闪、室外旧图块拼接或角色残影；城都 Dark Cave 与音频/旧档、Red/Blue/TEST 仍待独立验收。
- 保留 REF-352 房门提速、CGB 地图 HBlank DMA、RGB555 普通明亮门渐暗和特殊 Warp/战斗旧路径；运行时源码收口不再改动。详见 `docs/CLEAN_REF353_CAVE_SHARED_DOORWAY_ACCEPTANCE.md`。

## CLEAN REF-352｜普通房门快速图形上传（351C 验收收口）
- 用户满意并批准 351C 房门视频表现；正式版本依据项目规则从 REF-351B 更新为 **REF-352**（开发 351C 的 C 后缀不带入正式版）。
- 仅普通 LCD-on 房门：`CopyVideoData` 在加载保护有效时复用 REF-351A 的 STAT 安全成对 `FarCopyData2`；文字框、玩家图形不再强制按每次 8 tiles 等 VBlank。完成主角图形后才解除旧地图刷新保护。
- 保留 REF-350 CGB 双层 HBlank DMA、REF-351B RGB555 渐暗及全部非普通房门旧 VBlank 路径。录像纯黑帧 16/19–20 相较汉化版 23/27；MAP 与其他机型路径仍待用户新构建验证。
- 见 `docs/CLEAN_REF352_DOORWAY_FAST_COPY_ACCEPTANCE.md`。本轮依用户最新明确要求，功能、版号、三份测试脚本与所有清理文档一次提交，不需要隔离补丁；由用户自行执行提交。

## CLEAN REF-351B｜普通房门 CGB 转场稳定源码基底
- 普通零偏移房门沿用 REF-350 LCD-on 地图加载与 HBlank DMA，保留 REF-351A 双字节安全 VRAM 复制。
- REF-351B 只对普通房门 CGB Fade 做 RGB555 R/G/B 独立通道缩放：F9 阶段约2/3、FE阶段约1/3；BG/OBJ 保持身份颜色索引并在同一 VBlank 阶段同步提交。
- 原始 BG/OBJ 调色板不被改写；DMG、Rock Tunnel、Dark Cave、Flash、Warp Pad、战斗回图等路径不启用本轮缩放。
- 当前源码已采用完整16位查表基址，不依赖 `bank2C` 单体 Section 内的 `ALIGN` 页对齐。游戏版本保持 `REF-351B`。
- 本轮清理只整理工具、回归测试与文档；尚未完成 RGBDS 0.5.2 汇编/链接及 Blue/TEST 同版 MAP、设备验收。详见 `docs/CLEAN_REF351B_ACCEPTANCE_AND_HANDOFF.md`。

## CLEAN-REF338｜烟墨市中心与海岸边框修复正式清理（模式A双提交）
- 在正式 `REF-337` HEAD `3345afba3ff541e04a73bbf56c8d688786842910` 上，累计新增烟墨市 Gold 5×4 Pokémon Center：活动地图 56→57、登记 Warp 131→134，稳定 ID85，保留其它中心和既有 Fly 限制。
- 修正六处户外边框：吉花市、浅葱市、40/41号道路、湛蓝市 `$05→$35`；卡吉镇 `$05→$71`。保留所有地图主体 `.blk` 与 Surf/碰撞逻辑，游戏版本仍为 `REF-338`。
- 清理仅对齐烟墨市旧负向测试的错误 ID、澄清联合洞穴 `$21` 专用不透明边框的注释，并收口文档；不改变任何游戏运行指令、图块和 Warp。
- 参考 `docs/CLEAN_REF338_ACCEPTANCE_AND_HANDOFF.md`。Gold 静态审计1672/1672通过，专项8/8通过；本环境全套 pytest 超时，不能写作全绿。用户需要 Red/Blue/TEST 最新 ROM/MAP 验收。

## REF-338 环境热修｜57图 Gold 边框全量审计
- 修复吉花市、浅葱市、40/41号道路、湛蓝市 5处将 Gold 海水 `$35` 错写为树墙 `$05` 的运行时室外边框，以及卡吉镇 Gold 岩石 `$71` 错写为树墙的边框。
- 不改 `.blk`、Surf 表、Warp、宝可梦中心、游戏标签 `REF-338`、ROM0 或其它 tileset 重映射；全量 Gold 对照见 `docs/REF338_GOLD_BORDER_FULL_SWEEP.md`。
- 本轮仅修源码可证实的六个边框差异。画面瞬态闪烁是否完全消失仍需同位置手机实测，不能由静态扫描证明。

## REF-338｜烟墨市 Gold 宝可梦中心（开发测试阶段）
- 以用户最新正式 HEAD `3345afba3ff541e04a73bbf56c8d688786842910` 的干净 `REF-337.zip` 为基线，保留其全部已验收功能、地图顺序和 Git 状态。
- Gold 烟墨市宝可梦中心门口 `(21,29)` 是原版第5个门，新增为烟墨市运行时第0号来源 Warp；门的 **destination Warp ID=0**，主角落在室内左地毯 `(3,7)`。两格出口 `(3,7)`／`(4,7)` 分别独立登记，均返回烟墨市原门口。
- 室内稳定 ID85、活动槽56，复用 Gold 5×4 中心资产、护士 Yes/No 与治疗动画。活动地图 56→57，已登记 Warp 131→134；其余地图稳定 ID/槽位不重排。修正的 Gold 20B ASSERT 紧邻资源，避免 REF-336 汇编尺寸故障。
- 治疗成功时记实际 ID85，START 对应已存在的 Blackthorn City Fly 第10行，仍要求解锁；**不**新增 Fly 目的地。二楼、PC 存储、黑屏返回、Teleport、周边其它建筑及白银山/石英高原继续关闭。
- 额外独立审计 Gold 第5门/室内地毯回城、目标 Warp ID、精准朝上开门、DOWN-only 两格地毯、治疗和 Fly 解锁；对越界落点/右侧落点/误回别的城镇等做负向故障注入。
- 本轮未编译或链接 ROM，也不执行 Git Commit/Push。用户安装后需分别构建 Red/Blue/TEST 与 MAP，检查 ROM0≥64B、相关 ROMX Bank 余量，并实机验收进门、左右出口、护士治疗和 START；静态审计不代表已实机通过。

## CLEAN-5.62.337｜九家城都中心正式收口（仅工具、测试和文档）
- 用户当前 `REF-337.patch` 从正式 HEAD `19c349b2` 回放后，与窗口候选3200文件内容一致。累计启用九家中心、56张活动地图、131条 Warp，保留原来源 ordinal 与 Fly 解锁门禁。
- 用户已确认圆朱市与卡吉镇 REF-337 两项落点修复后手机无问题；其余功能验收以已明确的反馈为限，不夸大为全部 ROM/存档通过。
- 清理阶段修正过期单元测试和历史室内路由生成器的131条 Warp 审计，统一根／tools 表长预检；游戏 ASM、地图及 `REF-337` 字符串不变。详见 `docs/CLEAN_REF337_ACCEPTANCE_AND_HANDOFF.md`。

## REF-337｜圆朱市与卡吉镇宝可梦中心入场落点修复
- 圆朱市中心入口 `(27,23)` 的目标地图 Warp ID 从4改为0，避免目标地图仅有两个一楼 Warp 时越界黑屏。
- 卡吉镇中心入口 `(13,15)` 的目标地图 Warp ID 从1改为0，进入后落在左侧地毯。
- `JohtoRegisteredWarpRoutes` 中的来源 ordinal（圆朱4、卡吉1）保持不变；室内两格出口和回城目标保持不变。
- 统一游戏版本为 `REF-337`；静态检查与补丁回放通过，ROM 构建及用户实机复验待完成。

## DEV-329 / REF-5.62.325｜29/46号道路门房双入口与门毯换道修复（测试阶段）

- 活动地图保持47张；不新增地图、不接洞内、不接剧情。
- Route46 Gold 两格 `WARP_CARPET_DOWN` 外部门毯 `(7,33)/(8,33)` 增加精确左右换道；横向 AfterStep 结果 `E=3`，不得触发向下碰撞 Warp。
- Route29 Gold `DOOR` `(27,1)` 增加从 `(27,2)` 面朝 UP 的 STEP_ON 进入阈值；到达门房后仍由 ID74 的原有纵向门房配置处理上门与下门。
- 强制审计覆盖 Route29/Route46/ID74 阈值表、7条 Gold Warp、13座活动门房/38格门毯、主审计中的 Gold 门房行为，以及 Route45/46 全部 Gold 合法跳崖方向和落地保护表。
- Gold 静态对照：Route45 83个 HOP 格/88个合法方向；Route46 19个 HOP 格/20个合法方向。此结果不代表手机逐项跳崖验收。
- 仍待用户本机编译 Red/Blue/TEST、生成新 MAP 并验证 ROM0≥64B；不由助手编译或链接。

## CLEAN-5.62.319 / REF-5.62.319｜43号路—愤怒之湖室外主线正式收口（2026-11-02）

- 激活并保留 Route43MahoganyGate（ID65）、Route43（ID67）、Route43Gate（ID66）与 LakeOfRage（ID68），活动地图总数 42；43号路南北门房、Route43↔愤怒之湖北侧接缝均使用 Gold 原版地图资源和稳定 ID。
- ID66 北侧 `WARP_CARPET_DOWN` 使用精确方向放行：允许从上方回踩与两格地毯横向换道，横向状态 E=3 不误触发出口；真正向下碰撞返回仍限定 E=1。用户已实机确认该门毯不再出现空气墙。
- 愤怒之湖室外采用 Gold 20×18 地图、300 WATER、5 Cut、6 个向下跳崖；Route43→Lake 的 10→20 宽接缝只开放 Gold 实际五条可走线，其余边缘 fail-closed。Lake 陆地移动正式分派到其 40×36 精确 Gold role grid，避免退回通用 tile passability 造成假空气墙。
- 两个上层跳崖 `(4,28)`、`(6,28)` 的落点本身仍是下一层 `HOP_DOWN`，按 Gold 保留连续两层跳崖；其余四个跳崖落普通 FLOOR。用户已实机查看 REF-319，反馈“没什么问题”。
- 愤怒之湖房屋、红色暴鲤龙、渡、训练师／道具及火箭队剧情仍未接入，不用临时对白或假事件占位；下一阶段必须继续以用户提供的 Gold／参考分支资料为准。

- REF-5.62.312 / DEV-314：ID65 纵向门房改用共享数据配置的进门、出门、落点和边界判断；门房地图、Warp、NPC 与未开放区域保持原样。
## REF-5.62.310 / DEV-312｜未来门房接入合同与通用 Gate_Coll 复用

- 新增 Route43 两座未来门房候选：ID65 `Route43MahoganyGate`、ID66 `Route43Gate`。Gold 均使用 5×4 `NorthSouthGate.blk`、`GATE` 环境、`JOHTO_GATE` 图块集及纵向 DOOR/下方 WARP_CARPET_DOWN 布局。
- 二者将复用已存在的 `Gate_Coll` 通用碰撞路径；源级执行器改为 profile 驱动的任意 stable ID，不再把 6/19/102 写死为唯一可验证对象。ID65/66 各 218 条 ASM 步进与 Gold 期望一致。
- ID65 Officer 对话与 ID66 Rocket 收费剧情/scene/callback 仍各自独立；本轮未恢复 NPC、未激活 Route43/Route44、未新增 Warp 或运行地图。
- 用户已确认旧六座门房完成，且之前要求测试的门房均已测试无异常；后续不重复安排旧门房测试。开发包为 `DEV-312`；因仅修改工具与文档，游戏内版本保持 `REF-310`。

## REF-5.62.310 / DEV-310｜公园门房回归 Gold 绿色／棕色

- 两座不同布局的国家公园门房共用原来独立 `JOHTO_PARK_GATE` 的全部 Gold 图块及颜色标签，但此前 2 个 PaletteSet 槽选了通用 INDOOR_GREEN/BROWN，和 Gold 原版底色不同。现改为复用正常门房已有的 Gold 专用 GREEN/BROWN，保留既有所有地图、Warp、走动、禁骑车、NPC 和关都颜色不变；原有 DEV-309 Bank `$4E` 节省已获用户 REF-309 MAP 对照确认。源码内统一短版 `REF-310`，REF-310 ROM/MAP 与实机配色仍待用户验收。

## REF-5.62.309 / DEV-309｜门房共用尺寸初始化（待本机验收）

- 保留十座门房各自布局和碰撞后端；仅合并 South 角色查询内五座 10×8 门房的 `B/C` 尺寸初始化，静态推算 Bank `$4E` 节约 19B，不涉及 ROM0 代码。游戏内统一为 `REF-309`，用户需核对新 MAP／实机行为。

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

## FIX-5.62.295｜圆朱市冲浪运行入口修复（待实机验证）

- `.294` 圆朱市20格Gold水角色已登记，但 `JOHTO_PILOT` 冲浪移动分派缺失对应Map ID，错误回退旧图块；接上 `.southModern` 的Gold水与安全岸边探针，并新增全活动地图Gold水覆盖的真实执行路径门禁。`TEST-231`不变，ROM0不新增指令。

## MAP-5.62.294｜37号路与圆朱市运行资源、双向连接及审计

- 在已检验的 MAP-293 Gold 资源基础上，接入 Route37 与 EcruteakCity 运行 Header、双向 NORTH/SOUTH 邻图镜像、稳定 ID/28 活动槽、ROMX $51 同 Bank 脚本、陆地空间角色、边界分派、音乐／Town Map／地点名。保留 Route38 和圆朱西门房为尚未开放的来源候选。
- 新增 `tools/johto_corridor_runtime_gate_294.py` 并挂入综合审计，针对连接源偏移、显示宽度、碰撞实际分派、同 Bank 脚本和封闭入口设负向检查，不以资料来源检查替代真实运行层验证。
- 项目版本 `MAP-5.62.294`、`TEST-231`。此处为待链接与设备确认的运行候选；缺少用户最新 MAP，不证明 ROM0 剩余 ≥64B 或新 Bank 实际可以链接，也不声称手机验收。

## MAP-5.62.293｜下一段Gold原图及成熟参考准入（非运行地图）（游戏版本仍 FIX-5.62.290）

- 已校验完整交接包，利用既有转换脚本核对Gold Route36→Route37→EcruteakCity，旁路预备Route38西门房和Route38。4张源地图和候选阻挡资源只放在`maps/johto_pilot/candidates293/`，不启用Warp/地图Header、ROM Bank或新Fly目的地。
- 新增`tools/johto_next_corridor_source_gate_293.py`并接入总审计，保护源字节、稳定ID21～24、真实Gold连接偏移及26图未开放边界；新增10个故障注入。详见`docs/JOHTO_NEXT_CORRIDOR_293_SOURCE_GATE.md`。
- 当前游戏版本仍FIX-5.62.290/TEST-231；不把地图源预处理写成可玩ROM。

## FIX-5.62.290｜CLEAN｜35/36号路及自然公园阶段用户确认与工具准入收口

- 截至用户最新 `.290` 工作区，26张城都活动图，涵盖满金北门房、35号路、自然公园及两座公园门房、既有36号路南/东双向连接；37号路与公园剧情仍未开放。用户实机反馈35→36右上残树已解决、目前没有观察到其他问题，不扩大解释成每个功能全部手机验收。
- 本轮清理不改 ASM、图块、地图、ROM或测试版本；正式字符串仍 `FIX-5.62.290` / `TEST-231`，并完整保留用户最新3个ASM文件14处长跳转`jp`修正。
- 现有通用审计 `TOOL-291/292` 已包含在用户工作区：20条有向连接全量登记，7处宽高差风险需各自显示合同；Route30南、Route32北历史残留错误可故障注入触发失败。详见 `RPP_DEVELOPMENT_PITFALLS.md` 首章。以后新增连接未审查必须先报错，不允自动推断预览条带。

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

## FIX-5.62.288｜公园与两座门房运行回归修复（开发候选）

- 新活动地图在ROMX碰撞分派有注册，但外围移动守卫 `JohtoPilotIsClosedOutdoorEdge` 漏注册公园及两座门房，导致走/骑车可能越过边界到黑区。新增显式守卫，保留仅在注册门毯正方向才Warp。
- 东门房部分Gold原转换角色将成熟可走区标成墙，接入NPC-243独立阻挡掩码（16B）；Park长草按成熟分支恢复4图块下半身遮挡，玩家/NPC共用。全部项目功能仍待新ROM+实机复测。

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

## FIX-5.62.275｜桐树林成熟碰撞/Cut/Surf/配色与桧皮镇西门房外景

- 还原 NPC-243 ILEX-217 的完整96项森林调色板、216字节阻挡掩码与地图专属步行/Cut逻辑；修复未砍 `$0F` 错误继承 Carry 并误判 `$2D` 已清除。
- 在现有 Gold 水格分派之外添加安全登陆判定，利用森林成熟步行掩码而不是空的 `.tilecoll`；保持关都、已验收跳崖、北洞口与自行车规则不变。
- 复用 GATE-202 桧皮镇室外左侧屋顶/墙面边框补丁，作用在地图块完整加载之后，不改 Gold 原版 `.blk`。
- 全部新增行为和负向故障测试均为静态验证，尚未取得新 ROM/MAP/设备验收；ROM0 加载钩子需用户本机链接核对64B安全余量。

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

## FIX-5.62.272｜ROM0 城都陆地碰撞分派外迁（开发候选）

- `.271` 新增跳崖跑步保护后，用户本机再度链接失败：`Home Copy Data` 无法放入 ROM0。根本原因是 ROM0 长期接近满载，而非 `CopyData` 例程有错。
- 将 `CollisionCheckOnLand` 的樱桃市导览之家入口例外、南线六图与33号路跳崖／地形分派迁到 ROMX Bank `$4F`；ROM0 仍保留前置区域边界、精灵与城都外门守卫，并按 E=0允许、E=1阻挡、E=2回退原生图块规则决定结果。原 `HandleLedges`、`JohtoSouthSpatialStep`、`JohtoRoute33StepPolicy` 不改。
- 这段 ROM0 的指令编码预算由 124B 降为25B，**源码估算释放99B**；历史 `.270` MAP 的26B余量不能证明 `.272` 已能链接。原有新编译 MAP ROM0 至少64B 的安全门槛仍保留。未编译 ROM，不执行 Git Commit/Push。
- 保留用户的 `jp` 跳转、PNG 源文件／自动生成 `.2bpp` 流程，正式版本 `.272`，`TEST-231` 不变。专项门禁与故障注入覆盖 ROM0 预算和跨 Bank 的三态返回语义。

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

## CLEAN-267｜联合洞窟南口与 Route33 用户验收反馈

- 用户确认进出洞正常、33号路不再花屏、骑车和 Fly 可用；不把未说明完整的“出洞时”反馈解释为已验收全部路线。
- 保留 `FIX-5.62.267` 运行功能、PNG→2bpp 构建规则和用户工作区的 `jp` 指令；本次清理不改变 ROM，未新增地图与剧情。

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

## FIX-5.62.264｜联合洞穴1F北口前置 Warp 资格检查

- 修复 `.263` 虽已限定向下碰撞出口，却在 `ExtraWarpCheck` 的上游前置判定遗漏洞穴地图、导致始终无法出洞的问题。
- 复用已有 Gold 坐标、方向、地图 ID 的最终检查，不引入额外可触发 Warp 的格子；洞内原地转为朝下且无自动步、洞外安全落点/骑车保持。
- 新增全链路静态轨迹与前置漏项故障注入；用户手机复测仍待完成。

## FIX-5.62.263｜联合洞穴1F 出入口与骑车修复（待用户实机验收）

- Gold 洞内 `(17,3)` 为 **WARP_CARPET_DOWN**，进洞后站在原 Warp 格，不再误作 DOOR 自动走一步。
- 朝下碰洞壁 `(17,4)` 才从该格出到32号路；走上、侧向碰撞或非 Warp 墙不触发。
- 32号路洞口 `(6,79)` 回程后只自动南移到 `(6,80)` 一步；底部 Route33 和 B1F/B2F 仍关闭。
- 恢复旧 NPC 分支已经验证的联合洞穴自行车图块许可，不放宽普通室内门房。
- 新洞穴入口／骑行专项静态审计接入迁移总门禁并通过失败注入。正式版本 FIX-5.62.263，TEST-231 不变。

## FIX-5.62.262｜ROM0 预算与 Gold Surf 运行期分派

- 借鉴旧 NPC 分支的 ROMX 原生地图判定，将8图运动时 Surf 判定由 ROM0 重复分派迁至扩展 Bank `$48`；保留关都原分支、吉花市 Gold FLOOR 岸线例外和洞穴 ROM0 碰撞表。
- 新增 ROM0/Bank `$48` 源码预算及标志 ABI 审计、旧 MAP 过时提示、独立新 MAP 64B 安全余量门禁与故障注入。没有 ROM 编译，不以静态预算替代链接结果。
- 游戏版本 `FIX-5.62.262`，测试版本未改。

## FIX-261｜联合洞穴1F编译断言修复与预检合并（待编译）

- 补齐活动槽位13的原版 Union Cave 音乐项，不更改前13张地图、门房继承音乐、Warp或碰撞。
- 将独立表长 ASSERT 工具并入主工程和地图迁移审计，对 Town Map 项目表、浏览索引表、GSC音乐表进行字节计数与反向故障注入；正式版本 `FIX-5.62.261`，测试版仍为 `TEST-231`。
- 这只是静态修复，不代表已经成功运行 RGBDS/ROM、MAP 空间已更新或手机实测通过。

## UNION-260 (development candidate, not yet device-accepted)

* Union Cave 1F: Route32 ↔ 1F door-only warp, dedicated cave blockset/tileset/collision, Gold 64-cell Surf and exact arrival step. Lower floors and Route33 remain closed.

## MUS-5.62.259｜城都北侧地图、门房音乐与骑车（用户已验收）

- 新增36号道路和遗迹北门房运行地图、原版上下门毯/实体门及单步到达；三座城都活动 GATE 依据真实进入侧继承正在播放的音乐，不主动重启同曲，遗迹北门房允许骑车。
- 北门房的中立地点弹窗修正；自动检测新活动地图地点名称、门房音乐／骑车合同，错误配置会阻止静态审计通过。
- Gold INDOOR 自然公园门房、36号路尚未开放的出口与剧情仍封闭；联合洞穴仅暂存资源，尚未激活。

## MUS-259 — Active Johto gate music/bike preflight (development)

- All three active Johto Gold GATEs inherit the entering side's RBY/GSC music scene without intentionally resetting the live song; north gate now allows bike use, while Gold INDOOR gates and Kanto keep their old restrictions. New migration preflight checks every active gate's policy and has mutation tests. Device verification pending.

## FIX-5.62.258（开发候选）

- 修复遗迹北门房误显示 `Johto` 的地点弹窗；扩充按活动地图自动审计所有道路名称、过渡门房及 Town Map／存档名称的防回归脚本。不改门房 Warp 和自动行走机制。

## MAP-5.62.257（开发候选，未实机验收）

- 新增阿露福遗迹北门房与36号路（安全范围），保持北门房 DOOR 与向下地毯的方向／自动走一步规则，外部未开发道路和胡说树事件暂不开放。

## FIX-256｜阿露福遗迹南侧通路与 Gold 方向跳崖（用户实机验收通过）

- 遗迹外围跳崖使用 Gold 坐标＋面向方向白名单，共16条物理安全的有向跳崖；复合转角保留 DOWN/LEFT 与 DOWN/RIGHT 的不同方向。
- Gold `(9,30)` 虽标记 `HOP_DOWN`，但落点 `(9,32)` 是 WALL，因此明确禁止向下跳；公共跳跃动画和执行器不变。
- 修复 Select 快捷功能调用后误开 Start 菜单的问题；用户报告 FIX-256 实机测试通过。
- 当前活动城都地图增至11张，新增 Route32 遗迹南门房与遗迹外围；南侧双向通路和横向门房已由用户测试。北门房与 Route36 仍未激活。
- 正式游戏版本 `FIX-5.62.256`，测试版本 `TEST-231` 保持。下一阶段竖向北门房需独立实现 Gold DOOR 自动 `D_DOWN` 到达规则，不可照搬横向门房。

## ALPH-SOUTH-002｜遗迹南侧通路运行时接入（已验收）

- Route32 ↔ 南门房 ↔ 阿露福遗迹外围双向通路已激活；稳定 ID102→slot9、ID20→slot10，活动地图共11张。
- 遗迹外围 Gold 48格 WATER 已接入 Surf，14个 HOP 碰撞格按16条安全方向登记；无 Cut 树。保留现有路线 Surf、门房骑车、地点栏、存档名与音乐映射。
- 遗迹拼图、研究中心、联合洞穴、北门房、Route36、National Park 及其他未完成出口继续关闭；不新增 SAV 字段，不改变关都行为。
- 用户已确认南侧门房与本轮 FIX-256 测试没有问题。详细地图与碰撞合同见 `docs/JOHTO_RUINS_SOUTH_RUNTIME_254.md` 和 `docs/JOHTO_RUINS_LEDGE_FIX_256.md`。

# FEATURES
There are a number of different types of updates that have been included so far.
This list is not necessarily complete, but it gives a good list and will be updated semi-regularly

## BUGFIXES
These are notable bugs from original Red that have been fixed

* Frozen Pokémon can thaw naturally, or if they use a move that thaws the user as part of its effect
* Waking up does not waste your entire turn
* Critical Hit and Focus Energy code ported from Pokémon Crystal
* Fixed Missingno. Glitch
* Counter can hit any Physical attack, not just any Normal or Fighting attack
* All attacks should have their Gen 6 typing and Base Power, almost all have Gen 6 effect
* Fixed type strength/weakness issues
* Fixed-Damage moves no longer ignore type immunity
* Swift can no longer hit during the "invulnerable" turn of an attack
* No more "Gen 1 Missing" (aka 100% Accuracy moves no longer accidentally have a 1/256 chance of missing)
* Pokémon do not skip learning a move if they gain enough EXP to skip over that level
* Pokémon can be assigned to learn more than one move per level
* Not necessarily a bug, but Old Rod can catch more than just Magikarp
* No NPCs making impossible claims about Pokémon evolving
* Fixed the bug where Item Evolutions can happen accidentally by level-up
* Changed Struggle to be ???-Type so nothing can be immune to it
* Player turns to face an enemy trainer, like in every game except Red and FireRed
* Defeating a Pokémon does not negate the need for HyperBeam to recharge
* Breaking a substitute doesn't negate HyperBeam, SelfDestruct/Explosion effects
* Dual-Type Pokemon do not display an incorrect message if hit by a move that is Super Effective against one type and Not Very Effective against the other
* Some Bide issues
* Sleep moves do not ignore accuracy and other status conditions when opponent needs to recharge
* Fixed Psywave desync glitch in link battles
* No healing moves failing on 255 or 511 HP
* No more permanent invincibility if fully paralyzed/hurt by confusion while using Dig or Fly
* Fixed Reflect/Lightscreen stat overflow bug
* Rest gets rid of Bad Poison
* Defense cannot become 0 after stat scaling
* Mirror Move/Partial Trapping move desync glitch fixed
* Substitute no longer kills the user if they have exactly 25% HP
* More


## NEW FEATURES
These are notable features which have been added

* Gender selection (Red or Leaf)
* Running Shoes (2x faster than walking)
* Faster Surfing(2x faster than walking)
* Faster Bicycle(4x faster than walking)
* Full Color
* Updated graphics
* Replaced audio engine with Pokémon Crystal's
* Physical/Special Split
* Dark, Steel, and Fairy types
* Several new Pokémon (NO FAKEMON)
* Several new moves from newer generations
* Manual Transform can immediately execute one copied move in the same action after a successful transformation (TRF-5.62.210; player confirms with A, B is ignored; enemy/Link paths choose a copied move automatically). A successful Transform now clears the acting side's stale Disable slot/timer state; failed Transform preserves it, and later Disable still works normally.
* New evolution methods added
* Updated move pools for all Pokémon, inspired by XY/ORAS (not exact)
* Berry Trees (working off of a step counter)
* New trainer classes added
* Trainers have individual names
* Animated EXP Bar in battle
* Caught indicator icon for Wild Pokémon
* EXP Share functions like Gen 6 (But is NOT given at the start of the game)
* BW/2 Repel System
* Pack holds 30 items instead of 20
* HM Moves usable without manually selecting them from the party menu
* Ability to use Headbutt outside of Battle, like GSC or HGSS
* Flash is a TM instead of an HM
* New areas in Kanto
* Limited Johto pilot area: 11 active maps including New Bark Town, Routes 29–32, Cherrygrove City, Violet City, Guide Gent's House, Route 31 Gate, Route32 Ruins Gate, and Ruins of Alph outside. Active Surf, Cut, ledges, and gate behavior follow Gold-scoped map rules; the north gate, Route36, caves and unfinished story rooms remain disabled.
* Navel Rock, Faraway Island, and Southern Island from Pokémon Emerald are all included
* Breeding at the Day-Care
* Smarter AI for Boss trainers (Normal Patch) or All Trainers (Hard Patch)
* Item Descriptions in Mart and bag menus
* Move Relearner
* Move Tutors
* Move Deleter
* Shiny Pokémon (1/1024 wild Pokémon are shiny)
* Pokémon have genders
* Chain-Fishing for Shinies
* More


## BEHIND-THE-SCENES FEATURES
These are probably only interesting to people wanting to use this as a baserom

* Pokémon IDs sorted by Pokédex Number internally
* Trainer sprite and AI no longer forced to be the same for every trainer within a class
* Trainer classes do not all have the same DVs
* Trainers can have individually assigned DVs for certain Pokemon, ie Lance has a shiny Dragonite
* New more flexible (and more readable) format for giving trainers' Pokémon custom movesets
* Variable overworld sprite IDs, like Gen 2 has
* Trainer sprites can be stored in any Rombank
* Town Map is no longer RLE encoded, uses the more flexible Gen 2 format (a standard tilemap)
* Removed this weird unnecessary duplicate check causing some trainer class names to be listed twice
* Fixed an oversight causing things that weren't Items to accidentally show up with a TM/HM name
* More
