# CLEAN REF-416@ — 本阶段双提交收口

- 正式基线REF-415 HEAD：`b64d06a3430954a5e247f47c44dc778a87673ff1`；当前输入为完整REF-416U工作区ZIP及其相对该HEAD的`current_worktree.patch`。
- 01为REF-416U工作区→完整REF-416清理态；02为完整REF-416→仅运行功能；03为正式415 HEAD→完整REF-416。01与03互斥，不能叠加。
- 先应用01或03，再应用02提交第一笔游戏功能；随后执行`git apply -R 02_CLEAN_REF-416_TOOL_REVERSE.patch`恢复工具、测试、审计及维护文档，提交第二笔。
- 第一笔保留运行ASM、运行资源、构建依赖及正式版号；第二笔包含tools、tests、离线资料、docs及根目录维护文档。用户自行构建、生成MAP、Commit/Push；助手不代编译或提交。
- 应用前核对真实HEAD、`git status --short`及`git apply --check`，保护导出之外的本地修改。详见`docs/CLEAN_REF416_FINAL_ACCEPTANCE.md`。

---

# CLEAN REF-415@ — 本阶段双提交收口

- 正式414 HEAD `69e94a6296aa9eea686a0a325af1f7ed1bccf082`；用户416L实际导出补丁为清理增量基线，目标正式415。
- 普通红/蓝正式ROM编译依赖链中的ASM文件名必须使用稳定功能名，不得带REF/开发版本编号；生成器、测试、离线数据和补丁可保留版本编号。仅TEST专用及未启用候选ASM不因本规则强制改名。正式ROM产物名固定为 `rppred.gbc`、`rppblue.gbc`，TEST产物名固定为 `rppredtest.gbc`、`rppbluetest.gbc`。
- 模式A：01清理增量与03 HEAD全量互斥；应用所选补丁后应用02工具反向隔离，用户提交功能，再 `git apply -R` 02恢复工具/审计/文档并提交第二笔。
- 第一笔保留全部运行ASM、PNG、游戏scripts及版号；第二笔为tools、测试、根目录维护文档和阶段归档。禁止AI代编译、链接、生成MAP、Commit或Push。
- 当前阶段验收见 `docs/CLEAN_REF415_FINAL_ACCEPTANCE.md`。下一轮须核验实际新HEAD、完整源码、资源、补丁及匹配MAP，不能将候选版号当作已提交基线。历史415A–416L标签仅作档案，不作为下一阶段版本门禁。

---

# CLEAN REF-414@ — 阶段收口与双提交规范

正式413 HEAD `847fefdc5f547a647fbffcfc8e020fe13b9dbf43`；当前输入为完整414S Worktree ZIP及相符Red MAP。正式目标REF-414@，仅收口基础阶段，不开放高页。模式A：01当前414S→完整414；02完整414→仅运行功能（反向隔离）；03正式413→完整414；01/03互斥。应用所选01/03、应用02、用户提交功能、`git apply -R`恢复02、用户提交工具。检查HEAD、工作区及`git apply --check`，保护本地额外改动。

- 功能提交保留全部运行ASM、PNG源、运行脚本及版号；工具提交包含tools、离线合同、测试、维护及专项文档。
- 完整源码强制前置：无法读取当前完整工作区ZIP、资源缺失、版本/补丁/MAP无法核验时停止修改；禁止以局部累计补丁提取代替完整源码。
- 001–251严格沿用金银全国图鉴；252–273为项目额外号。内部身份、旧档索引、地区形态不因显示排序而重排。图鉴交互冻结。
- AI不编译、链接、生成MAP、Commit或Push；正式提交由用户执行，后续凭实际新HEAD核验。详见 `docs/CLEAN_REF414_FINAL_ACCEPTANCE.md`。

---

# CLEAN REF-413@ — 正式交付规则与双提交顺序

正式基线：REF-412，HEAD `83424a4809df4abe119f29916f5d22e69443f466`；当前输入：用户导出的 REF-413G 工作区补丁。正式目标：`REF-413@`。

本轮累计差异同时包含运行代码/资源与离线工具/审计/文档，按项目模式 A 双提交：

1. `01_REF-413G_to_CLEAN_REF-413_INCREMENTAL.patch`：当前已安装 REF-413G 工作区→正式 REF-413。**或者**
2. `03_REF-412_to_CLEAN_REF-413_FULL.patch`：正式 REF-412 HEAD→完整正式 REF-413。01 与 03 互斥，绝不能叠加。
3. `02_CLEAN_REF-413_TOOL_REVERSE.patch`：完整正式 REF-413→仅保留第一笔游戏功能。先应用所选 01/03，再应用 02，提交功能；随后执行 `git apply -R 02_CLEAN_REF-413_TOOL_REVERSE.patch` 恢复工具、审计、离线参考及维护文档，再提交第二笔工具/文档。

第一笔功能包含运行 ASM、Makefile 构建规则、版本号、地图/碰撞/Warp/调色板/PNG 源及运行时数据。第二笔包含 `tools/`、测试、离线合同/参考素材、`docs/` 和根目录维护文档。PNG 运行源不可隔离；`.2bpp` 生成产物不得提交。

使用前必须核对真实 HEAD、`git status --short` 和 `git apply --check`；保护导出以外的本地修改。用户自行编译、生成 MAP、Commit/Push；助手不代编译 ROM、不代提交。
# REF-413G@ — 阿露福遗迹隐藏房独立名牌

- 用户实测413F古代文字房不弹牌：道具房和文字房共用 `Ruins Of Alph` 指针。四组道具房共用新名 `Alph Item Room`，四组文字房共用 `Alph Word Room`；保留六个原有房间名、室外名及所有其他地点规则。两种新名字各14字符（含空格，不含终止符），符合18列限制。
- 八个隐藏房加入精确单向室外回程白名单；静态登记无新增直接室外Warp。返回拼图房/大厅仍显示对应名字。Town Map/Save地点仍为 `Ruins Of Alph`，不修改地图、图形、碰撞、Warp、存档结构。候选版号等长；浮动名牌ROMX段增加58字节，ROM0无新增。
- 全局1966项切换模型仅8条道具房→文字房登记路线由静默变为显示，其余1958项完全一致；1177项地点牌检查通过；相关pytest 105通过、1跳过、12子测试通过；2053 ASM文件及54 PNG审计通过。四组错误合并名牌和缺失回程关系的注入测试均拦截。7条旧别名未证明可达仍保留。
- 未运行RGBDS构建或设备测试。用户重新编译后仅抽查遗迹拼图房→道具房→文字房→大厅→室外，确认独立名牌和单向静默回程，再按计划收口正式413/R2；不扩大范围。

详见 docs/REF413G_ALPH_HIDDEN_SIGNS.md。以下为历史记录。

---

# REF-413F@ — 遗迹独立名牌恢复、单向静默回程

- 用户明确413E把进入独立遗迹房间的名牌也消掉，范围过大。恢复413D的六个原名（研究所、四拼图房、中央大厅）及八个Crystal隐藏房的原 `Ruins Of Alph` 名字映射，不增设新名称。只给六个独立房间→遗迹室外增加精确单向静默关系；11条登记回程静默，再入房间必须显示。保留原隐藏房间之间的名字变化行为及跨区提示，不把遗迹所有地图合并。
- 1966条全局静态模型：相对413E恢复22条遗迹内部提示；其他1944条结果不变。相对413D只将47条原提示改为静默，其中11条为遗迹室外回程，其余是413E的关都/城都建筑回程。7个未证明可达的旧别名记录保留。地图、碰撞、传送、资源、Town Map/Save/Continue与存档结构不改。
- 1175项地点牌源码检查通过；相关93项pytest通过、1项跳过，另12项子测试通过。仍须用户重新编译并看新MAP，尤其原名牌浮动ROMX段所在$06旧余量1B；恢复名称使该段增大，保持原浮动分配，不增ROM0字节、不强行固定旧BANK。无ROM编译、实机、Commit/Push。通过后正式413及R2地图范围收口。

详见 docs/REF413F_ALPH_DIRECTIONAL_SIGNS.md。以下为历史记录（413E遗迹合并方案已被本轮替代）。

---

# REF-413E@ — 全局地点牌切换修正候选

- 用户实测发现阿露福遗迹室内外重复弹牌；统一15张遗迹地图为同一 `Ruins Of Alph` 指针和无楼层标签，保留跨区域提示；不修改地图、传送、碰撞、存档地名或图形。
- 原408精确室内→父区域静默返回扩大到7个遗漏的城都室内来源；关都7个本地独立建筑返回也使用同一有向机制及双区域保护。独立洞穴、真正的新区域、导航楼层、住宅首次/重新进入的独立名称及门房中立策略保留。
- 新增地图切换源码审计：244张城都、835静态Warp、58连接、12家共享中心回程；241个非零尺寸旧地图ID（含别名）、872旧Warp记录、78连接；展开动态中心和可推导的旧室外锚点得到1966项切换案例，7条旧别名动态返回无可证明的静态来源，单独保留。与413D模型相比69项由显示改静默，其余不变。源模型不等于实际可达或设备测试。
- 普通/TEST共享名称规则，原有门禁不动；本轮不增加ROM0指令、WRAM/SRAM字段或地图ID。最新提供的413D Red MAP ROM0余69B，名牌所在浮动ROMX段在$06，去除旧六份名称/处理器后预计缩小，实际以新MAP为准。
- 下一步只需本机编译并抽查遗迹同区域内切换、跨连接洞穴、塔楼返回及一个保留楼层提示的场景；无需逐图重跑。通过后正式413与R2收口，其余待办按已定R3/R4计划。

详见 docs/REF413E_MAP_NAME_SIGN_TRANSITIONS.md。以下为历史记录。

---

# REF-413D@ — 固定96槽图形源统一回归PNG（R2收口前资源修复候选）

- 用户反馈413C二楼及三个通信房能正常进出；最新导出以正式REF-412 `83424a4809df4abe119f29916f5d22e69443f466` 为HEAD，工作区413C未提交，附当前红版413C MAP。仍需白银山/联盟、存读档、普通版封门及其他构建验收。
- 移除53份历史图形转换 `.bin`（37份汇编引用、16份离线副本），保留34份已有精确PNG、新增20份PNG（含Gold通信室原图）；共54份PNG、55个历史字节合同键、38个运行图集。413A共用中心图形审计直接复用联盟中心PNG；图形转换字节逐一与原始合同一致。地图布局、metatiles、碰撞、palette、Warp、移动代码、存档结构均不变；候选版号C→D等长、无新增ROM0字节。`constants/tilesets.asm` 末尾补换行。
- ASM依赖由历史图形bin改为同名PNG对应的生成2bpp，Makefile显式禁止这38个固定图集裁剪；Git保持忽略2bpp。历史合同中的bin键只代表原转换字节的哈希，由显式白名单从PNG重算，不再要求磁盘存在生成物。不删除地图/碰撞等真正的数据bin。以后新增图形必须提交PNG而非转换产物，固定槽宽须独立检查。
- 已运行：77/77现行源码检查（含Gold/Crystal原版）、相关333项pytest、38项Makefile dry-run生成依赖核对；未运行RGBGFX/ROM构建或设备测试。导出排除了pic PNG，不能当成全量构建输入；手机需清理生成图形后重新构建Red/Blue/TEST及MAP。
- 计划：不扩大R2地图范围（244图、835静态Warp+1动态、58连接、51地标），保留已验收Gold布局及Crystal新增区域；413D验收后正式413并冻结R2新增地图，后续仅修复有实际依据的阻断问题，再进入R3公共服务与R4剧情/内容。禁止提前Commit/Push，开发交付增量/全量二选一。

详见[413D资源审计](docs/REF413D_PNG_SOURCE.md)。以下为历史记录。

---

# REF-413C@ — 原版爬梯行为修正候选

基线仍为正式412 `83424a4809df4abe119f29916f5d22e69443f466`；当前候选413B→413C增量与412→413C全量互斥，保护其他本地修改。仅源码修正与审计；无ROM编译、Commit/Push，手机验证后再收口。

---

# REF-413B@ — 完整二楼候选一次交付

基线正式412 `83424a4809df4abe119f29916f5d22e69443f466`；用户要求不再把资源与运行接线分批交付。全量412→413B和增量413A→413B互斥，按当前工作区仅应用其一。正式收口仍待本机构建、实机及新MAP，未执行用户Git提交/Push。参考包和ROM不随补丁重复打包。

---

# REF-413A@ — 宝可梦中心二楼资源预审候选

基线正式412 `83424a4809df4abe119f29916f5d22e69443f466`，当前干净HEAD。用户指定中心2F，Gold布局优先；Crystal补真正新增探索内容，纯图块、配色、布局及谜题顺序差异不再重做。4图离线资源及12来源合同，不链接地图或提前做通信事件。开发包仅两份等效互斥PATCH（同基线），不编译、不Commit/Push。下一阶段安全动态回程及运行接线后再验收。详见[专项记录](docs/REF413A_POKECENTER_2F_PREFLIGHT.md)。

---

# CLEAN REF-412@ — 阿露福遗迹 Crystal 物理地图收口

基线：正式 REF-411，分支“常规功能备份”，导出 HEAD `c317cc855961989424def28ce3dc5ada09829993`。用户上传412C工作区及原版Gold/Crystal参考包，并提供2分17秒实机录像，明确要求收口、不提前实现遗迹事件。保留412C运行逻辑及资源，正式版仅去掉版本字母。累计240活动图、814方向Warp（含4条TEST专用入口）、58连接、51地标；稳定ID232–239新增8图。四种拼图室状态资源独立，普通Red/Blue闭墙，TEST开墙。保留24条物理路线（4墙入口、8向下出口、12落穴）、8个只到达的FLOOR记录、安全回程、Dig/Rope及旧存档结构。开墙条件、拼图小游戏、16件奖励、未知图腾、研究所剧情统一留至R3/R4。后续R2优先评估湛蓝市等Crystal完整布局差异。

模式A双提交：01当前412C→412；02完整412→仅功能；03正式411→完整412。01与03互斥，先 `git apply --check`。应用01或03后用02隔离工具，提交功能后 `git apply -R` 恢复工具再提交。用户自行编译及Commit/Push；本轮实机未逐项验收，详见[收口与验收记录](docs/CLEAN_REF412_FINAL_ACCEPTANCE.md)。

---

以下为历史记录。

# REF-412C@ — 遗迹物理路线候选

增量以前一批412B为前置；全量以正式411 HEAD c317cc855961989424def28ce3dc5ada09829993 为前置。只交两份互斥补丁ZIP。源码静态审核不等于RGBDS编译、链接或手机验收；不执行ROM编译、Git Commit/Push。

---

# REF-412B@ — 遗迹运行登记候选

基线正式411及412A预审。增量补丁基于412A，全量补丁基于正式411，互斥使用。仅源码登记及静态审计；不编译、不Commit/Push，不把旧MAP或碰撞模拟视为实机证据。8房无进入路径，下一批必须成对落实可达及安全回程。详见[412B专项记录](docs/REF412B_ALPH_CRYSTAL_RUNTIME.md)。

---

# REF-412A@ — 遗迹接入预审候选

基线正式411 `c317cc855961989424def28ce3dc5ada09829993`。补齐四态拼图室候选资源、原版事件触发分类、候选ID与ROMX预算；除版号外不改运行路径。开发阶段只交付同基线互斥的增量/全量两份PATCH，未要求收口，不编译、不Commit/Push。详见[412A专项记录](docs/REF412A_ALPH_CRYSTAL_PREFLIGHT.md)。

---

# CLEAN REF-411@ — 对战塔室内物理地图与引导正式收口

基线：正式 REF-410，分支“常规功能备份”，导出 HEAD `651768aa3facaec6fa6ada76f3ff605d0e6a8763`。以用户上传的411C实际工作区、411D和411E增量重建当前候选，另以410→411E全量补丁重放，得到完全一致的源码树（含二进制及Git模式）。未取得手机端411E完整工作区导出，不能排除其余本地差异。用户确认411E录像中的自动引导自然、未见明显问题，并明确要求三件套收口；不推定所有设备场景均通过。正式版只删除版本号字母，保留已验收的运行逻辑，不提前接入挑战剧情或宝可梦队伍。

累计新增电梯、走廊、对战房（稳定ID229–231），活动地图232、方向Warp790、连接58、地标51；Gold固定登记222/222。室内图集87/96槽（保留大厅原62槽）；Crystal专用资源、原版人物点位、五条等级路线、通用同步移动、跨地图NPC像素初始化、双向地毯横移、门房ID226骑车许可一并保留。三字节使用原有预留WRAM，不扩大WRAM/SRAM或存档结构。暂用替代接待员图形、等级组选项及物理回程；挑战登记条件、战斗、退出、奖励、存档恢复后置。原版电梯音乐差异及室外塔身简化仍保留待评估。

模式A双提交：01当前411E→正式411，02完整411→仅功能，03正式410→完整411。01与03互斥；先核对HEAD及工作区并执行 `git apply --check`。应用01或03后应用02，提交功能；再 `git apply -R` 恢复02并提交工具。运行时INCLUDE/INCBIN及版本号归功能，tools、离线manifest、审计合同及维护文档归工具。用户自行编译、核对新MAP、Commit/Push；保护导出之外的本地修改。

详见 [正式收口记录](docs/CLEAN_REF411_FINAL_ACCEPTANCE.md)。

---

以下为历史记录。

# CLEAN REF-410@ — 对战塔物理地图第一阶段收口

用户反馈410E画面比410C/D明显正常，未报告新的明显问题，要求复核后清理；不视为所有通行、存读档及设备场景逐项通过。以正式409（410D导出HEAD `532ca236410e72aa9e061423dbc7366c5f09b225`）为记录基线，保留410E运行行为，仅去掉版本字母；模式A功能、工具分两笔。当前未能取回完整源码及原版参考包，已核对累计410D及410E增量补丁可读内容、完整二进制与既存原版SHA256、补丁变更范围；不宣称全工程门禁或重新编译通过。实际工作区需按交付指引再核对。

新增对战塔门房、室外、大厅三张物理图（ID226–228），活动地图229、方向Warp779。40号道路采用Crystal完整布局（34/180块差异，430水格），复用Gold普通素材和配色；碎岩(7,11)、(6,9)、(7,8)及路牌(14,10)遵循Crystal位置。对战塔独立室外图集在VBlank分发中跳过不兼容的旧动画；不影响普通道路动画。保持96图块窗口，塔身仍简化而非完整Crystal还原；大厅专用色板、剩余三张室内图待独立物理地图专项，NPC、道具及对战事件不开发。不新增WRAM/SRAM和存档结构。

后续移植遵循：选定区域先采用完整Crystal布局及物件坐标；同类图形/配色优先Gold，Crystal独有图形及专用配色优先保留Crystal；独立复核metatile、碰撞、Warp、图块动画、VRAM占用、菜单恢复及旧档坐标。不得把静态图集渲染等同于设备验证。

详见 [正式收口记录](docs/CLEAN_REF410_FINAL_ACCEPTANCE.md)。

---

# CLEAN REF-409@ — 水晶补充地图及资源准备正式收口

实际选定工作区导出 `REF-409E.patch`，分支“常规功能备份”，HEAD `587fc4b87556fb09de7dc7add4f12fe720fb27cb`，154项累计差异（82新增、72修改）新旧Blob均匹配正式408和重建409E，并与已交付409E累计补丁一致。按实际累计差异及项目模式A拆两笔，上一轮408单提交例外不沿用。01清理增量409E→409，02工具反向隔离409完整→仅功能，03正式408→完整409。01和03互斥；应用01或03后应用02、提交功能，再git apply -R恢复02并提交工具。先git apply --check；保护导出之外的本地修改。

金版同类图形及配色优先规则继续有效；运行INCLUDE/INCBIN资源归功能，未接入的遗迹候选及原始资料、仅用于审计的预览和合同归工具。用户已确认409B楼梯修正、409C占卜屋实机无问题；409E与409C运行状态一致（开发版号除外）。正式409仅去掉版本字母，不再修改已验收运行指令及资源。未取得正式409新MAP或完整设备测试，不代编译、Commit、Push。

详见 [正式收口记录](docs/CLEAN_REF409_FINAL_ACCEPTANCE.md)。

---

# 长期资源规范：Gold 优先、Crystal 独有补充（REF-409C 起）

用户确认：金银版为视觉主体；相同用途或外观的素材如楼梯、门、墙、地板等，即使两版图形或配色不同，也优先复用Gold的图形及配色。Crystal独有而Gold无对应素材时，才引入Crystal资源。不要按相同数字tile ID假定语义相同；必须核对原版图集像素、palette标签/RGB颜色、metatile组合、碰撞、地图块与Warp，优先隔离新增资源，避免改变已有共享图集。明确区分布局移植与素材来源，记录独立对照和例外；验收时比较相邻旧图与新图。涉及旧存档站立格、门序号、共享图集或容量的差异必须单独列为风险，未确认不得默认为低风险。

---

# CLEAN REF-408@ — 城都地点牌显示策略正式收口

本次实际导出 `REF-408D.patch`，分支“常规功能备份”，基线正式407 HEAD `0e7820a8696811a6e40f5473d4c05cafd9258d9a`。8个文件的旧/新Git Blob全部核验一致。用户明确要求功能、工具及维护文档合并单笔提交，沿用382单提交例外，仅限本轮，不改变长期模式A/B判定。交付01清理增量408D→408、02基线全量407→408及一份中文提交日志；01/02互斥，先 `git apply --check`，再应用其中一份；保护选定导出之外的本地修改。不制作工具反向隔离补丁，不代编译、Commit或Push。

详见 [正式收口记录](docs/CLEAN_REF408_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-407@ — 城都剩余固定地图登记及歌舞厅正式收口

实际导出分支“常规功能备份”，HEAD `8c4a9e15ec9c5cfa79d5dfbbc60f655da17a2695`（正式401）。140项累计差异双向Blob验证通过，历史两笔提交的131项最新目标Blob与重建基线一致。用户要求收口，沿用401等多候选累计收口先例，去除407C字母后缀，正式REF-407@。模式A：01当前407C→正式407；02最终→仅功能（撤回工具、离线合同及文档）；03正式401→完整407。01/03互斥；先检查后应用01或03，再应用02并由用户提交功能，`git apply -R` 恢复02、核对执行位并提交工具。自动导出目录、MAP和参考包均不进入补丁。AI不编译、不Commit/Push；实际仓库有额外修改须自行保护。

详见 [正式收口记录](docs/CLEAN_REF407_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-401@ — 吉花、桔梗、桧皮、满金及34号道路正式收口

实际用户选定工作区导出 REF-401A.patch（130文件），基线正式397 HEAD `8e172f1d7630151b6e11314e2166c4eaf5d88fdc`；基线由397A源码和正式397清理准确重建，上传补丁全部130个文件的内容哈希匹配。正式目标REF-401@，模式A。01清理增量401A→401；02工具反向隔离401→仅功能；03全量正式397→401。01与03互斥，先 `git apply --check`；应用01/02后提交功能，`git apply -R` 恢复02后提交工具。选定导出不保证包含未选文件，勿强制覆盖。用户自行编译、MAP、实机、Commit及Push。

累计收口398A–401A：吉花市及30号道路5图、桔梗市4图、桧皮镇3图、满金市及34号道路9图，共21图、2096角色格、67条新增方向Warp；200活动地图、693方向Warp、58连接、51地标，Gold固定登记198/222（89.19%），24张待登记。保留既有入口序号、原版碰撞、RGB5配色、音乐与地点牌；培育屋正门和两格侧门接通，磁浮列车站跨区出口阻挡。自行车店隔离旧联盟初始化，宝可梦爷爷家使用室内色表。新增车站及游戏城图集，4896B旧配色分配表迁至$67，图集头加载器及同段表迁至$44，沿用原跨BANK接口；不改存档结构、跨区交通及剧情。

详见 [正式收口记录](docs/CLEAN_REF401_FINAL_ACCEPTANCE.md)。

---

# CLEAN REF-397@ — 城都道馆及若叶镇正式收口

实际基线正式395 HEAD `0feb3186f44dac524403001df4b0728f835fa1b1`，分支“常规功能备份”；当前为用户实际397A工作区，附对应红版MAP（ROM0余69B）。用户明确要求累计清理，目标REF-397@，模式A双提交；不推定逐项实机通过。

01清理增量：397A→正式397；02工具反向隔离：正式397→仅功能；03基线全量：正式395→正式397。01与03互斥，先 `git apply --check`。应用01及02后按第一份日志提交功能，`git apply -R` 恢复02后按第二份日志提交工具。由用户自行编译、核对新MAP及Commit/Push。

地点牌统一待办（用户要求）：烟墨道馆1F/2F统一只显示“Blackthorn Gym”，同一建筑内部或频繁往返地图集中评估是否抑制重复弹牌；保留实际地图ID、楼层及Warp。此次不修改烟墨地点牌，主角家上下层已经共用名称。

详见 [正式收口记录](docs/CLEAN_REF397_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-395@ — 累计双提交

按实际393 HEAD到395B工作区差异累计收口，第一笔全部功能（含运行资源和维护文档），第二笔全部脚本、测试、离线资源。运行INCLUDE/INCBIN依赖不得隔离。01清理增量、02工具反向隔离、03基线全量互按说明使用；先检查可应用。

用户确认394A编译成功，并要求395B累计收口；未提供395B完整编译/MAP及逐项实机记录。正式395以本次实际工作区导出为依据，保留既有运行逻辑，版本号由REF-395B@改为REF-395@。下一阶段396城都八座道馆九图；跨地区交通、航班、船票和二世代剧情由用户后续确定。

---

# CLEAN REF-393@ — 四组地图及楼梯、配色、地点牌正式收口

用户反馈393C看过、无太大问题，并明确要求累计正式收口为两笔提交，不逐版本提交。当前基线为用户上传393A.patch（BASE `b36277e49a0b651101ba37b0aa67f13b13e9bdb6`）加已交付393C累计修正；由388A导出与388/389清理重建正式389源码。未取得手机端Git对象、393C最新完整工作区导出或新MAP；不推定逐项实机测试均通过。

- `01_REF-393C_to_CLEAN_REF-393_INCREMENTAL.patch`：当前393C工作区→完整正式393。
- `02_CLEAN_REF-393_TOOL_REVERSE.patch`：完整393→仅功能；第一笔功能提交后 `git apply -R 02_CLEAN_REF-393_TOOL_REVERSE.patch` 恢复脚本、测试、离线资料及维护文档，再执行 `chmod +x tools/johto_radio_392a.py`（Git反向恢复新建可执行脚本可能丢失权限），进行第二笔脚本提交。两笔版号均为REF-393@。
- `03_HEAD_b36277e4_RECONSTRUCTED_to_CLEAN_REF-393_FULL.patch`：重建正式389→完整393；01/03互斥，不能叠加。先核对实际HEAD、工作区及 `git apply --check`；保护未导出的本地修改。
- 用户自行构建、核对新MAP（ROM0≥64B）及Commit/Push；不使用旧MAP证明新链接余量。

详见 [正式收口记录](docs/CLEAN_REF393_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

以下开发候选及更早记录为历史。

---

# REF-393C@ — 全活动地图地点牌补漏

01_REF-393B_to_REF-393C_INCREMENTAL.patch用于已应用393B工作区；02_REF-393A_to_REF-393C_FULL_FIX.patch用于仍为393A的工作区（包含393B配色与楼梯修正），二选一，先git apply --check。源自用户393A导出及已交付393B补丁重建，未持有手机端Git对象，不提前清理。

---

# REF-393A@ — 连续开发交付

01_REF-392A_to_REF-393A_INCREMENTAL.patch用于已应用392A的工作区；02_REF-389_RECONSTRUCTED_to_REF-393A_FULL.patch用于正式389工作区（包含390A–393A）。两份互斥，先git apply --check。逐批应用验收，不提前清理。最新手机端HEAD及MAP未取得，用户自行编译和验收。详见docs/REF393A_UNDERGROUND.md。

---

# REF-392A@ — 连续开发交付

390A/391A/392A共同验收，不提前清理。01_REF-391A_to_REF-392A_INCREMENTAL.patch用于已应用391A的工作区；02_REF-389_RECONSTRUCTED_to_REF-392A_FULL.patch用于正式389工作区（包含390A+391A+392A）。两份互斥，先git apply --check。未取得手机端最新HEAD/MAP，用户自行编译和验收。详见docs/REF392A_RADIO.md。

---

# REF-391A@ — 连续开发交付

390A与391A共同验收，不提前清理。01_REF-390A_to_REF-391A_INCREMENTAL.patch用于已应用390A的工作区；02_REF-389_RECONSTRUCTED_to_REF-391A_FULL.patch用于重建正式389的工作区（包含390A+391A）。二选一，先git apply --check。未取得手机端最新HEAD及MAP；不冒用重建仓库提交号，用户自行编译和验收。详见docs/REF391A_ROCKET.md。

---

# CLEAN REF-389@ — 浅葱灯塔六层正式收口

用户确认已提交REF-388；使用原388A导出及388清理增量重建正式388源码，未获得实际新HEAD哈希/MAP或389A手机端导出。清理前置为已交付389A源码，用户反馈没问题。模式A双提交。先核对实际HEAD、工作区及 `git apply --check`，保护本地额外差异。

- `01_REF-389A_to_CLEAN_REF-389_INCREMENTAL.patch`：389A→完整389。
- `03_REF-388_RECONSTRUCTED_to_CLEAN_REF-389_FULL.patch`：重建388源码→完整389。01/03互斥；03未核实手机端实际HEAD，使用前须确认基线一致。
- `02_CLEAN_REF-389_TOOL_REVERSE.patch`：完整389→仅功能；第一笔功能提交后 `git apply -R 02_CLEAN_REF-389_TOOL_REVERSE.patch` 恢复离线工具及维护文档，再提交第二笔。
- 用户自行构建、核对新MAP（ROM0≥64B）及Commit/Push；不将旧MAP当作389链接证据。

详见 [正式收口记录](docs/CLEAN_REF389_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-388@ — 铃铛塔12图正式收口

正式基线 REF-387，HEAD `20cb6c32d1018c39e718ad108dd5c81a19cf4e63`，分支 `常规功能备份`；清理前置为用户实际导出的 REF-388A Worktree（121文件累计差异）。正式目标 REF-388@，模式A双提交。

- `01_REF-388A_to_CLEAN_REF-388_INCREMENTAL.patch`：当前388A→完整388；`03_HEAD_20cb6c32_to_CLEAN_REF-388_FULL.patch`：干净387 HEAD→同一完整388。01与03互斥。
- `02_CLEAN_REF-388_TOOL_REVERSE.patch`：完整388→仅功能；按第一份日志提交后，`git apply -R 02_CLEAN_REF-388_TOOL_REVERSE.patch` 恢复工具、离线参考及维护文档，按第二份日志提交。
- 用户自行核对HEAD及工作区、构建/MAP（ROM0≥64B）、必要设备复测和Commit/Push。候选MAP余69B，正式MAP未生成。

详见 [正式收口记录](docs/CLEAN_REF388_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

以下为历史记录。

---

# CLEAN REF-387@ — 当前正式清理交付

正式基线：用户上传干净REF-386.zip，分支 `常规功能备份`，HEAD `e8d320ad656ed2f359dc33b4278a8ccc5363a8a4`，含386 MAP。清理增量使用用户实际选定导出 `REF-387B.patch`（110文件），保留用户本地Route31门分派JP修正。正式目标REF-387@，模式A（3 PATCH + 2 TXT）。

- `01_REF-387B_to_CLEAN_REF-387_INCREMENTAL.patch`：当前387B→完整387；`03_HEAD_e8d320ad_to_CLEAN_REF-387_FULL.patch`：干净386 HEAD→同一完整387。两份互斥，不能叠加。
- `02_CLEAN_REF-387_TOOL_REVERSE.patch`：完整387→仅功能，保留全部运行资源和正式版号；功能Commit后 `git apply -R 02_CLEAN_REF-387_TOOL_REVERSE.patch` 恢复工具，进行第二笔工具Commit。
- 先核对HEAD、`git status --short`及 `git apply --check`；保护选定导出之外的本地差异。用户自行构建、链接、新MAP、设备验收和Commit/Push；新MAP须确认ROM0≥64B。

详见 `docs/CLEAN_REF387_FINAL_ACCEPTANCE.md`。

以下为历史记录。

---

# CLEAN REF-386@ — 当前正式清理交付

正式基线：用户已完成385两笔提交，分支 `常规功能备份`，HEAD `15f7a28b5c9952ec859a13b07b260925b770e72a`。以原384及实际385提交对应补丁重建树，使用最新用户选定导出 `REF-385(2).patch`（60文件）作为增量起点。恢复原始用户385F运行内容，不将撤销01恢复的旧维护说明作为现行规范。正式386，模式A。

- `01_REF-385_WORKTREE_to_CLEAN_REF-386_INCREMENTAL.patch`：当前60文件工作区→完整386；`03_HEAD_15f7a28b_to_CLEAN_REF-386_FULL.patch`：干净385 HEAD→同一状态。两者互斥。
- `02_CLEAN_REF-386_TOOL_REVERSE.patch`：完整386→仅洞内功能；应用后第一笔功能Commit，再 `git apply -R 02_CLEAN_REF-386_TOOL_REVERSE.patch` 恢复工具，第二笔工具Commit。均为REF-386@。已提交的385外围不重复提交。
- 核对HEAD、`git status --short`及 `git apply --check`。用户自行构建、链接、新MAP（ROM0≥64B）、设备复测、Commit/Push。选定导出无法证明没有未选中的本地差异。

详见 `docs/CLEAN_REF386_FINAL_ACCEPTANCE.md`。

以下为历史记录。

---

# CLEAN REF-385@ — 当前正式清理交付

本次仅完成已经开始的模式A第二笔工具提交，不重做第一笔功能。实际第一笔功能提交 HEAD `fbe6e992e39947d534fa2375c3e4db91f093f07f`，分支 `常规功能备份`，版号保持REF-385@；当前未提交基线为用户选择导出的 `REF-385.patch`。第一阶段仅外围四图；洞内专属原版参考、运行和工具归入后续386两笔提交。

- `01_REF-385_TOOL_SCOPE_INCREMENTAL.patch`：当前130文件工具工作区→仅外围85文件工具工作区。当前用户直接使用01；不重新应用旧清理三件套。
- `02_HEAD_fbe6e992_to_REF-385_TOOL_SCOPE_FULL.patch`：已核实第一笔功能HEAD干净状态→同一外围工具工作区。两份互斥，不能叠加；先确认HEAD、`git status --short`及 `git apply --check`，保护未导出的本地差异。
- 第一笔已提交，仅剩工具和文档，依项目纯工具特殊情况交付2 PATCH + 1 TXT。用户自己提交第二笔，完成后导出新正式385 HEAD，386以该HEAD为新基线。未编译、链接、生成MAP、Commit/Push；本机核对ROM0≥64B。

详见 `docs/CLEAN_REF385_FINAL_ACCEPTANCE.md`。

保留原始385F导出和此前拆分包，386须以用户确认的新正式385 HEAD为全量基线。模式A两笔均保留REF-385@。

以下为历史记录。

---

# CLEAN REF-384@ — 当前正式清理交付

正式基线为用户上传的干净 REF-383.zip，分支 `常规功能备份`，HEAD `2b4dce31a30ea29b2c96472bd6ca6a6aff3bfbf7`。增量基线由全量与B–H逐次增量两种方式重建并核对192个累计文件字节/权限；未取得手机最新384H工作区导出，不假定无其它本地变更。用户确认一树的关闭出口符合预期并要求正式收口，后续房间未能实机进入。模式A（3 PATCH + 2 TXT），不代编译/链接/生成MAP/Commit/Push。

- `01_REF-384H_to_CLEAN_REF-384_INCREMENTAL.patch`：已应用384H且无冲突的工作区→正式清理。
- `03_HEAD_2b4dce31_to_CLEAN_REF-384_FULL.patch`：干净383 HEAD→同一清理态。01/03互斥，先 `git apply --check`。
- `02_CLEAN_REF-384_TOOL_REVERSE.patch`：清理态→仅功能。应用后按功能日志提交，再 `git apply -R 02_CLEAN_REF-384_TOOL_REVERSE.patch` 恢复离线工具、参考合同和维护文档，按工具日志提交；两笔均保留REF-384@。
- 用户自行核对HEAD、工作区和新ROM/MAP（ROM0≥64B），执行Commit/Push。

详见 `docs/CLEAN_REF384_FINAL_ACCEPTANCE.md`。以下为历史规则。

---

# CLEAN REF-383@ — 当前正式清理交付

实际用户 REF-383M.patch，分支 `常规功能备份`，正式 HEAD REF-382 `a192fdbd90ef7cd3a68c8672f21783f87a3bea7b`；88 个文件目标 blob 与已交付383M一致。正式目标 REF-383@；模式 A（3 PATCH + 2 TXT），不代编译、链接、Commit/Push。

- `01_REF-383M_to_CLEAN_REF-383_INCREMENTAL.patch`：已应用383M的实际工作区→完整清理。
- `03_HEAD_a192fdbd_to_CLEAN_REF-383_FULL.patch`：干净382 HEAD→同一完整清理。01/03互斥，先 `git apply --check` 再应用其一。
- `02_CLEAN_REF-383_TOOL_REVERSE.patch`：完整清理→仅功能，暂撤离线审计、测试、参考资料与维护文档；按功能日志提交，再 `git apply -R 02_CLEAN_REF-383_TOOL_REVERSE.patch` 恢复工具，按工具日志提交。两笔均保留 REF-383@。
- 用户自行核对 `git rev-parse HEAD`、`git status --short`、新 ROM/MAP、ROM0≥64B 和设备回归。

详见 `docs/CLEAN_REF383_FINAL_ACCEPTANCE.md`。以下均为历史规则。

---

# CLEAN REF-382@ — 当前正式清理交付

正式 Git 基线：分支 `常规功能备份`，HEAD `f0e46be893eb3c54dab8ee9dd3809a09dea99418`（REF-381）。本轮上传的是该 HEAD 上的 REF-382A 实际 Worktree，累计未提交修改包括 `color/vblank.asm`、`data/game_version.asm`、`tools/tests/test_ref382a_menu_palette_priority.py`、`tools/validate_current_project.py` 与 `TODO.md`。正式版本按项目要求从 REF-382A 去候选字母，收口为 REF-382@。

用户本轮明确要求将功能、专项测试和配套文档**放在一起单笔提交**，因此按本轮明确指令采用单笔提交例外：交付清理增量、HEAD 全量和一份中文提交日志；不制作工具反向隔离补丁、不拆第二笔提交。该例外只适用于本轮，不改变项目长期按累计差异判定模式 A/B 的规则。用户自行 Git Commit/Push，AI 不编译/链接 ROM。

白屏回归范围：用户对照反馈 REF-375 正常、REF-376 开始出现；最早关联提交 `1110cc2a` 加入金版漩涡列岛及海水/漩涡/瀑布动画。REF-382A 在 VBlank 中优先处理 Window 期间待提交的 BG/OBJ 调色板事务，并在预 VBlank 调色板转换前释放海水暂存所有权。用户已确认白屏解决；REF-376 是高度可信的引入版本，VBlank 竞争是静态根因候选，未有 PPU trace/bisect 证明唯一根因。

Flash 重复询问录像判断已撤回：原 MP4 内嵌 `GBPK-INPUT-LOG`，视频 17.261s 暂停，暂停期间 120 条按键事件，34.326s 后恢复；不能把恢复画面中的询问归因于菜单刚返回。本轮不改 Flash 逻辑。Party OAM `$CC5B-$CCBA` 与 `$CC95/$CC96` 的静态地址/复制范围重叠作为独立生命周期风险保留；未应用 REF-382B 候选补丁，不把它标记为已修复。

审计：现行源码门禁 28/28 通过；REF-382 专项测试 11 通过；Flash 相关测试 90 通过。完整 70 文件 pytest 运行在本环境未能正常结束，不报告全套通过。随包 MAP 是 REF-382A，ROM0 显示 69 B 余量，但无正式构建指纹/版本说明，不作为 REF-382@ 新鲜 MAP；正式构建与 MAP 由用户本机完成。详见 `docs/CLEAN_REF382_FINAL_ACCEPTANCE.md`。以下 REF-381 及更早条目为历史记录。

---

# REF-381F@ — 开发候选交付（当前）

基线正式380 `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，分支常规功能备份；增量以已交付381E全量精确重放，不推定用户已经安装。仅两份互斥补丁的单ZIP；修正ROMX跳转与独立Gold边界审计，保持全部物理地图功能。真实MAP/设备验收未完成，不编译、不Commit/Push、不提前制作正式清理材料。预计正式收口模式A。

---

# REF-381E@ — 开发候选交付（历史）

正式基线仍为干净380 `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，分支常规功能备份；增量以已交付381D精确状态为基线，不推定用户已经应用。单ZIP只包含两份互斥补丁。本次直接交付完整物理地图源码验收候选，不拆分中间候选。真实MAP与实机验收仍由用户完成；不编译、不Commit/Push，未要求正式清理不提前制作模式A三件套。

---

# REF-381D@ — 开发候选交付（历史）

正式基线仍为干净380 `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，分支常规功能备份；增量从已交付381C全量重放，不推定用户工作区状态。单ZIP只包含两份互斥补丁。真实连接Header、稳定ID及候选登记数据不表示已激活；未完成真实公共接线及设备验收，不进入正式清理。不编译、不Commit/Push；累计功能及工具差异如保留，正式清理预计模式A，须用户明确要求。

---

# REF-381C@ — 开发候选交付（历史）

正式基线 REF-380 `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，分支常规功能备份；增量从原380重放381B全量得到，未确认手机已应用。单ZIP两份互斥正向补丁，不清理、不编译、不Commit/Push。当前只新增ROMX $55私有profile候选移动与Warp策略，不提前开放地图；后续实际注册和共享技能仍须审查。累计游戏+工具改动预计正式采用模式A，须用户明确要求后执行。

---

# REF-381B@ — 开发候选交付（历史）

同一正式干净 REF-380 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`；增量从上传380加381A精确重放，全量从原始380。未确认用户是否应用381A。只交付两份互斥PATCH单ZIP；运行格式资源准备，地图注册、连接与共享技能接入后置。尚未验收，不准备正式日志、隔离补丁或提交；禁止AI编译、链接、Commit、Push。后续若累计游戏及工具差异保留，则正式清理采用模式A，须等用户明确要求。

---

# REF-381A@ — 开发候选交付（历史）

干净REF-380 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，分支 `常规功能备份`。原版资源预检，不改运行地图，只增加离线合同、审计、测试、文档及真实版号。开发期只交付两份互斥正向补丁的一个ZIP，实际基线相同故内容相同。不准备正式日志或隔离补丁；不编译、Commit或Push。后续运行激活必须按实际合同变化更新相关门禁。历史规则见下文。

---

# CLEAN REF-380@ — 当前正式清理交付

- 最高优先级为 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt`。正式 REF-379 HEAD `10c94a0ceac865eb4664439f5dc4c1e02fcc9f4a`；分支 `常规功能备份`。增量以最后实际导出 REF-380F.zip 加已交付的380G增量重放的源码树为基线；用户本次明确要求正式清理，但没有另行上传380G完整工作区或MAP。 模式A，三份PATCH及两份中文提交日志，一个ZIP；01/03互斥，02只撤回离线工具、冻结审计JSON及配套文档，游戏运行ASM/地图/图形和版号始终保留。详见 INSTALL.md。
- 不改变玩法，不伪造用户验收、正式MAP或构建指纹；旧MAP只能作为历史参考。保留用户本地修改与所有仍使用的原版参考资源；历史阶段的测试和标签不机械重命名。真实Commit/Push由用户完成。
- 以下为历史规则及交接记录。

---

# CLEAN REF-379@ — 当前正式清理交付

- 最高优先级为 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt`；当前由已应用 REF-379C 收口为 REF-379@，干净基线为 REF-378 HEAD `e58d714f0c85872b814d96f0162ba94cef271d48`。本轮累计含玩法与离线工具，执行模式 A：一个 ZIP、三份 PATCH、两份中文提交日志。01 增量和03 全量二选一，02 仅反向隔离工具/测试/冻结审计 JSON 及维护文档，第一笔功能提交后 `git apply -R 02` 恢复再提交第二笔。详见 INSTALL.md。
- 不改变用户已验收的运行逻辑，不为清理增加 Bank0 占用；保留必要的 Gold/Crystal 原始对照资产及历史里程碑标签。REF-379C 用户实际红版 MAP 摘要 ROM0 67 B、$42 2 B，不冒充正式 REF-379 链接结果；后续扩容按实际需求处理。真实构建和 Git Commit/Push 由用户执行。
- 下文旧版本交付说明为历史记录，通用长期规则仍生效。

---

# REF-378：开发补丁升版与专项治理收口（现行）

- 每轮有实际源码、工具、测试或文档开发修改的交付均更新 `data/game_version.asm` 的 canonical 和真实 DB；开发版按 A/B/C 递进，正式收口去字母。纯下载重打包不升版。本次正式收口 REF-378B@ → REF-378@；相对正式 HEAD 为 REF-377@ → REF-378@。仅工具治理及必要版号更新，无独立玩法改动。
- 增量以最新实际工作区为基线，全量以已核实真实 HEAD 为基线；选定文件导出可能不完整，必须提示未导出路径风险，先 `git apply --check`，禁止强行覆盖或擅自 reset。开发期仅两份互斥 PATCH，不提前隔离/提交。
- 版本文件只允许非条件汇编的唯一 DB、实际工程必须含固定 SECTION 与 GameVersionText 标签（历史最小夹具可省略），ASCII 无前导零的 REF 数字及大写单字母候选；现行入口强制 canonical 精确一致。故障注入使用 `replace_active_db`，正常升版使用 `update_version`，不能替换历史注释。
- 独立项目工具不得以 Python 可被 -O 删除的 assert 执行验收；现行总入口拒绝优化模式，必需回归文件缺失必须失败。严格 MAP 新鲜度必须有用户构建后采集的指纹记录，禁止补写旧 MAP 冒充新构建。
- 本轮按最高优先级项目要求的纯工具特殊情况单笔提交：01 当前 REF-378B Worktree → REF-378；02 已确认干净 HEAD `e4e67edc` → REF-378；同包仅两份互斥 PATCH 与一份中文提交日志。不再拆空功能提交。真实 Commit/Push、构建由用户执行。
- 新增现行测试须同步登记至 `validate_current_project.py`；历史冻结阶段保留原适用合同，不以全历史 PASS 或测试数量为治理目标。地图新增时再扩展相关必要合同；只修复影响现行门禁的真实缺陷，不为预想场景重写全套工具。
- 下文 REF-377 与更早版本的清理步骤均为历史记录，不是本轮操作说明。

---

# REF-377 起：版本门禁长期维护规则（离线工具）

- 新增或维护现行功能审计时，禁止通过追加当前 REF 版本白名单来使测试通过；只判断功能实际引入的最低里程碑，统一使用 `tools/rpp_version.py` 的 `version_at_least`。若检查与版本无关，直接检查功能合同。不得以版本号跳过应执行的现行功能检查。
- 故障注入和运行日志动态读取实际唯一 `db`（`active_db_literal` / `active_label`），不得从注释或旧标签猜当前版本。数字、开发字母、正式收口及 REF-375A..M→REF-374 的历史例外集中维护。单纯升版只改 `data/game_version.asm`（含 canonical 注释）；不修改历史功能测试脚本。
- 精确源码／ROM／MAP／构建指纹一致性与真正的历史冻结快照不能使用最低版本代替；历史审计保持独立入口，不将其通过视为当前版本验收。修改地图数量、Warp、碰撞等实际合同才更新相应功能检查。现行验证保留负向注入并自动模拟未来版号，不能降低验证标准。
- REF-377 不额外进行临时测试场景清理或游戏功能重写；正式提交材料仍按最高优先级项目要求的模式 A：一个 ZIP、3 份 PATCH、2 份中文日志。01 当前 REF-377B→最终与 03 已确认 REF-376 HEAD `6b00dd5f4feec98bb1631e158120df098cde2904`→最终互斥；02 最终→仅功能（2 个运行逻辑文件 + 版本定义），第一笔提交后反向恢复 02 再提交离线工具/文档。真实仓库 Commit 由用户执行。详见 `docs/REF377_VERSION_GATE_MAINTENANCE.md`。

---

# CLEAN REF-376@｜当前正式清理交付（最高优先级）

- 当前目标正式版号：`REF-376@`；正式基线：分支 `常规功能备份`，HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`（REF-375）。
- 当前累计差异同时包含游戏功能与 `tools/` 审计/测试，必须使用模式 A：一个 ZIP 固定三份 PATCH、两份中文提交日志；01 当前 REF-376P 工作区→CLEAN 与 03 HEAD→CLEAN 互斥，02 CLEAN→仅游戏功能用于两笔提交隔离。
- 01/03 只能二选一；得到 CLEAN 后先应用 02 提交游戏，再 `git apply -R 02` 恢复工具/文档并提交工具。AI 不编译 ROM、不执行 Commit/Push。
- 本轮不增加游戏功能；沿用用户此前已验收的 376L/M/N/O 游戏实现。战斗返回待战斗系统接入，按 B 加速冲浪 `SURF-SPEED-01` 保留 TODO。事件/NPC/道具/训练师/遇敌不移植。
- Gold 1.01 八张 Whirl Islands 物理地图与 34 方向 Warp 对照通过；其他洞穴现行审计通过。REF-376O MAP 是最近真实链接证据（ROM0 110 B），不是新 REF-376@ 链接证据。RPP ZIP 未附三份源 `.map` 资源，完整构建仍须在真实手机工程中进行。
- 当前导出工作区 `data/evos_moves.asm` 有一项未进入 RPP Worktree patch 的既有差异；按前次交接承诺保留，并纳入 03 全量补丁。详情见 `docs/CLEAN_REF376_FINAL_ACCEPTANCE.md`。

---

# CLEAN REF-375｜当前正式清理交付

最高优先级为 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt`。当前 `REF-375S@` → `REF-375@`；正式基线为导出 `常规功能备份` HEAD `011370c65f458ffd6481bc0caa3702926f29388d`（REF-374@）。累计工具与运行代码差异执行模式 A：单 ZIP 三份 PATCH、两份 TXT，01 增量与 03 全量互斥，02 只暂撤工具及相关维护文档；第一笔功能 Commit 后 `git apply -R 02` 再提交工具。无 375T 夹具、未编译或 Commit/Push。静态审查与设备边界见 `docs/CLEAN_REF375_AUTO_FLASH_FINAL_REVIEW.md`。

---

## 历史正式清理记录（以下旧规则不作为本轮操作指令）

# CLEAN REF-374｜当前正式清理交付说明

项目最高优先级以 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 为准；当前由 REF-375M@ 收口为 REF-374@，分支 `常规功能备份`，最近正式 HEAD 以用户导出记录 `c05a4fc9714195983a3c0575c961081e80487ad2` 为基线。累计包含游戏运行代码和 tools 审计，执行模式 A（3 份 PATCH + 2 份 TXT、一 ZIP、两笔用户自主 Git Commit），禁止把两份正向补丁叠加。详见 `docs/CLEAN_REF374_MT_MORTAR_FINAL_ACCEPTANCE.md`。

---

## 历史正式清理记录（以下旧规则不作为本轮操作指令）

# CLEAN REF-373｜当前正式清理交付（以自动导出项目要求为准）

实际用户工作区：`REF-373O.patch`（未提交），确认分支 `常规功能备份`，导出 HEAD `d6ddd32ecf2d44e8476ea7a6afaa55ee00678523`（REF-372）。正式目标 `REF-373@`。涉及 `tools/` 专项审计，因此模式 A 三补丁两日志，两笔提交；01 当前O→CLEAN 与03 HEAD→CLEAN互斥，02 仅隔离工具/文档。ROM编译、MAP和用户Git Commit/Push仍需用户执行。旧版审核失败和可视验收范围见 `docs/CLEAN_REF373_ROCK_SMASH_FINAL_ACCEPTANCE.md`。

---

# CLEAN REF-372｜当前正式提交准备（以自动导出项目要求为准）

最新有效正式基线为导出记录的 REF-371@／`58d15635e269d0e5d51365894decc22935002aec`；目标游戏版本 `REF-372@`。累计未提交差异同时包括游戏功能与工具审计，遵照 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 的模式 A：**3份补丁、2份日志、分两笔提交**。该文件以下的历史版本规则不作为本轮提交指令。完整核验和验收边界见 `docs/CLEAN_REF372_TMHM_FINAL_ACCEPTANCE.md`。

---

# 历史 REF-371｜当时单笔合并提交例外（不适用于当前 REF-372）

- 当前基线：`常规功能备份`，`93f5bb93ac4cd0ace27f70bdb31d164332f3528f`（REF-370 游戏功能提交已保留）；用户撤销其后一笔 `130a87ed`（REF-370 工具／审计）。
- 本轮仅将撤销后处于工作区的 REF-370 工具／审计／文档，与联合洞穴 B1F Gold 怪力石头 `(7,10)` 合成 **一笔 REF-371 提交**。这是用户对通常工具/功能分拆规则的本轮明确例外，不改变长期交付规范。
- `REF-371@` 为正式版号。REF-370 Surf/Fly 游戏运行代码已经在基线中，不应重复提交；碎岩招式和动画尚未修改，暂候用户决策。
- 本轮交付：1 ZIP，含互斥的当前 Worktree→CLEAN 增量补丁与 `93f5bb93`→CLEAN 全量补丁、一份合并提交日志；用户在有 `.git` 的真实仓库自行 Commit/Push。
- 工具测试与 ROM 构建属于不同验收层次；没有 AI 编译、Git Commit 或 Push。详见 `docs/CLEAN_REF371_UNION_COMBINED_ACCEPTANCE.md`。

---

## 历史 REF-370 CLEAN 说明（不作为本轮提交指令）

# CLEAN REF-370｜以当前最高优先级项目要求为准

- 本轮基线：`常规功能备份`，正式 HEAD `7a05ed8accf2aab1d3134ed01f176798841ac067`（REF-369）；已安装 `REF-370D@` 工作区，正式版号 `REF-370@`。
- 净变化：关东 Surf 前方地形寄存器恢复、关东特殊 Fly ROM-1.46 顺序和跨轴锚点、城都 Fly Gold 上下顺序和 START 索引、愤怒之湖两行标题；本次 CLEAN 只更新版号与维护资料，不引入新地图玩法。
- 累计工具/测试与游戏源码均有改动，按模式 A：一个 ZIP 包含 3 份 PATCH、2 份 TXT；01 增量／03 全量互斥，02 暂撤工具与文档用于功能提交，第一笔提交后反向恢复 02，再提交工具与文档。
- 源码 ZIP 不含 `.git`，实际 Git Commit/Push 必须在用户仓库进行；未收到新的 ROM/MAP，不能证明最终 ROM0 容量或全设备验收。
- 用户明确指定冰之通路 B2F 落石显示时机保持现状；左右 Fly 轴仍在 TODO。详见 `docs/CLEAN_REF370_SURF_FLY_ACCEPTANCE.md`。

---

## CLEAN REF-369｜双提交交付登记（不替代最高优先级项目要求）

- 当前来自 `REF-369V.patch`，用户导出声称分支 `常规功能备份`、正式 HEAD `935b3fa738dce42f22768e94c92c920bb5b86d89`（REF-368）；所有 99 个变更文件的旧 Git Blob 与重建基线一致。最终游戏版号 `REF-369@`，未擅自执行 Commit/Push。
- 累计运行代码、地图/资源与 `tools/` 审计/测试同时修改，按最高优先级要求 **模式 A**：一个 ZIP 恰好三份 `.patch` + 两份 `.txt` 提交日志。01：实际 REF-369V Worktree → CLEAN；03：已重建 REF-368 正式基线 → CLEAN；01/03 二选一。02：CLEAN → 仅保留功能提交（暂撤工具/文档）；功能提交后 `git apply -R 02` 恢复工具/文档再提交。
- 用户已接受 REF-369V 当前游戏效果；B2F 石头首帧、双子岛上岸、旧 REF-369A SAV、完整四版 ROM/MAP 和部分历史审计未完成，均作为遗留记录，不作为已验证的修复。详情见 `docs/CLEAN_REF369_ICE_PATH_STRENGTH_PIT_ACCEPTANCE.md`。

## REF-369V@｜玩家踩洞取消门声音效，撤销无效 B2F 预刷新（源码待验收）

- 已实现 Burned Tower 与 Ice Path 玩家 PIT 复用原黑色换层但绕过 GO_INSIDE/GO_OUTSIDE 门声；保留 Gold skyfall KINESIS/STRENGTH。
- 已实现 已确认 REF-369U B2F 提前 `UpdateSprites` 在手机上无效，撤回；保留原存档石头状态同步与洞穴灰紫调色板、黑屏过渡。
- 待验收 B2F 已落石头仍晚于玩家落地显示，需要另行定位加载生命周期；Seafoam 独立 HideObject/ShowObject，不推断其首次显示正确。
- 待验收 新版本 ROM/手机、门声与落洞音轨以及 B2F 状态验收；当前保持 REF-369V@ 未提交。

## REF-369Q@｜本轮开发态与验收边界

城都怪力烟尘现在记录推动开始时的石头编号及方向，在动画存续期间依据同一石头的实际屏幕坐标更新；石头进入洞口隐藏后定格最后位置，不再采样玩家方向键，也不提前锁在目标洞口。保留关东去闪白、文字提示、震动、存档与碰撞。源码实现待ROM/手机与Gold视频复测。

## REF-369P@｜开发补丁交付及验收边界

针对 REF-369O 手机反馈：文字提示未显而 START 叠出残留、临时烟尘菜单残留。城都冰之通路 B1F 用第五条地图文字指针接入 DisplayTextID 的完整生命周期，START 清理临时烟尘计时，城都烟尘位置从推动开始独立缓存。关东路径不改，Save、事件位、震动不动；本轮一个 ZIP 两份互斥正向补丁，ROM/MAP/手机仍待验收，不 Commit/Push。

## REF-369L@｜城都 Gold 临时烟尘、关东推石去闪白（开发态）
以 REF-369K 工作区为增量起点，正式 REF-368 HEAD 935b3fa7... 为全量基线。城都所有 Strength 推石不再阻塞播放旧烟尘，而是用 Gold 两帧素材、独立 32 帧 OAM 生命周期；关东仍用旧 OAM 流程但关闭 rOBP1 循环闪白。TODO 的代码实施可标记完成，ROM/MAP/Gold 视频逐帧/手机未验收。一个 ZIP 内两份互斥正向补丁；不编 ROM、不 Commit/Push。详见 docs/REF369L_JOHTO_GOLD_STRENGTH_KANTO_QUIET_DEV.md。

## REF-369H@｜冰之通路 B1F 推石撞固定岩石（开发态）
用户手机截图确认 REF-369G 可推动石头能与固定岩石/墙体重叠。根因是 stock `GetTileTwoStepsInFrontOfPlayer` 的 D/E 只代表前方一格（当前石头位置），旧 Ice Path 包装误当二格目标，导致所有源石头 FLOOR 格被误判为合法推动。现在根据 `$ffdb` 朝向再推进地图坐标一格，才查 Gold WALL/FLOOR/ICE/PIT；保留 sprite 碰撞、已满坑禁止、存档位、落洞演出，玩家 PIT 仍关闭。新增 20×36 四方向逐格参考检查、墙/边界/坑专项与负向故障注入；详见 `docs/REF369H_ICE_PATH_PUSH_TARGET_COLLISION_DEV.md`。待新版 ROM 手机验收。

## REF-369G@｜冰之通路四块怪力石头落洞反馈（开发态）
以 Gold `IcePathB1F.asm` 原版石头落洞演出为依据，补上四块石头落入未填 PIT 后的 30 帧停顿、Strength 音效、80 步地震和文字提示，继续保留独立 PIT/石头事件位、源图隐藏与下层静态落石显示。REF-369E 保存花屏修复和 REF-369F 边界修复不变；玩家踩洞仍封闭，四块石头完整实机碰撞和落洞流程仍需测试。详见 `docs/REF369G_ICE_PATH_BOULDER_FALL_FEEDBACK_DEV.md`。

## REF-369F@｜修复冰之通路外围岩石边界（开发态）
按 Gold 地图属性核对，B1F 与 B2F Mahogany 地图对象边界块应为 `$19` 岩石，却被早期 REF-367K/368A 误设成 `$09` 地面。只修正两处 Border Block，保留 REF-369E 隐藏精灵修复、不动 `.blk`、Save、事件位、碰撞及 BANK0；新增五层及负向审计。详见 `docs/REF369F_ICE_PATH_GOLD_BORDER_CORRECTION_DEV.md`。用户已确认 REF-369E B2F 保存后不再花屏；本轮地图边界仍需手机验收。

## REF-369E@｜冰洞 B2F 保存返回隐藏落石精灵 ID 修复（开发态）
撤销 REF-369D 无实机效果的 Save 返回图块重载；修复 B2F 四块未落石头（及 B1F 已掉落石头）将 Sprite ID 写 0 的逻辑。由于 HOME CloseTextDisplay 后的 InitMapSprites 会读取全部对象图片 ID 并减一，零 ID 下溢到 $FF 越出 SpriteSheetPointerTable。仅用非地图坐标 $FF/$FF 隐藏，保留合法 SPRITE_BOULDER 图片 ID 与分配槽，事件位及碰撞策略不变。尚须手机复测，不能宣称花屏已修，详见 docs/REF369E_ICE_PATH_HIDDEN_SPRITE_RELOAD_DEV.md。

## REF-369D@｜Save 真实入口修复（开发态，等待设备验收）

REF-369C 手机复测 Save 后仍花屏，已确认其重载代码放在 Save 不经过的 `StartMenuPrepareClose`。本版把冰洞 atlas 重载改到 `StartMenu_SaveReset` 的实际执行链，移除无效的菜单关闭分支，复用 HOME loader，不修改 BANK0/保存位，采用 1 个 ZIP/2 份互斥 `.patch`：01 当前 REF-369C→D，02 正式 REF-368 HEAD `935b3fa7...`→D。没有 ROM/MAP 或手机验收证明花屏已修；不 Commit/Push、不自行编译 ROM。见 `docs/REF369D_ICE_PATH_SAVE_LIVE_RETURN_DEV.md`。

## REF-369C@｜Ice Path 保存退出花屏局部修复候选（开发态）

用户手机视频与补充复测：Ice Path B2F 按 Save 后返回地图立刻花屏；重新启动读档与经楼梯换层均恢复。REF-369C 在 ROMX `StartMenuPrepareClose` 的原 full-restore 分支，仅对 `JOHTO_ICE_PATH` 且 START 上次所选为 Save 的两种图鉴菜单索引调用已有 `ReloadTilesetTilePatterns`，重传 96-tile atlas；其余路径及 `SaveSAV`、SRAM/事件位、BANK0 不变。当前为**待实测的显示恢复假设修复**，非已证实根因。门禁和负向测试见 `docs/REF369C_ICE_PATH_SAVE_SCREEN_RESTORE_DEV.md`。正式 HEAD 仍 935b3fa7；开发交付一个 ZIP、两份互斥 `.patch`，不 Commit/Push、不编 ROM。

## REF-369B@｜第一阶段：存档事件位清查与隔离（开发态）

本轮只收口 D852–D855 事件位归属和 REF-369A 一次性状态迁移；四块石头、推石碰撞、石头 PIT 与 B2F 显示代码保留为 WIP，玩家 PIT 仍关闭。开发交付仍按最高优先级规范：一个 ZIP、两份互斥补丁；不写正式提交日志、不 Commit/Push、不编译 ROM。详细事件映射和旧存档限制见 `docs/REF369B_SAVE_FLAG_ISOLATION_STAGE1.md`。

## REF-369A｜Strength 石头与石块落洞开发交付（不替代最高优先级规范）

以正式 REF-368 HEAD `935b3fa738dce42f22768e94c92c920bb5b86d89` 为本轮两条补丁路径的起点，版本 `REF-369A@`。一个 ZIP 内严格只有两份互斥 `.patch`，选择一种，不得叠加；不提供正式提交日志，不代替 Git Commit/Push，不编译 ROM。当前仅石头 PIT 落下实现，玩家坠落流程仍封闭；测试范围和剩余事项详见 `docs/REF369A_ICE_PATH_STRENGTH_BOULDER_PIT_DEV.md`。

# CLEAN REF-368｜冰之通路五层及冰面滑行动画正式收口（Git 双提交材料）

- 基线：`常规功能备份`／`cd88452a05e9399b469f12fe2c6c89dd532dfcfb`（正式 REF-367）；最新用户上传 `REF-368G.patch` 工作区，目标正式游戏版本 **REF-368@**。
- 五层 Gold 冰之通路、70 张活动图、188 条方向 Warp；保留楼梯、跳崖、洞穴逃离、合法地面自行车、自动滑行以及步行滑行固定脚步帧。额外保留用户手机工作区五处 `jr`→`jp` 跳转修正，绝不回退到上轮 AI 版本。
- **骑车边界明确保留**：ICE 上不能新上车；已骑车从 FLOOR 进入 ICE 仍保持骑行，不会自动下车（当前自定义策略，不等于 Gold 原版严格 DUNGEON 下车规则）。用户观察到骑车动画并表示可接受；如需强制下车应另起运行代码开发与手机复测。
- **尚未完成**：Strength 推四石头、PIT 四落洞、碎岩、道具、NPC 等；无本轮四版本 ROM/MAP 和 ROM0 空间证据，不宣称冰洞所有玩法或全量历史审计已经完成。
- 累计未提交变更既有游戏功能又有 `tools/` 审计/测试，按最新规范 **模式 A**：单一 ZIP 内三份补丁、两份日志；01（已安装用户 REF-368G → CLEAN）与 03（干净 REF-367 HEAD → CLEAN）互斥；再用 02 暂时撤回工具/文档进行功能提交，反向恢复 02 后提交工具/文档。Git Commit/Push 由用户自己执行。
- 详细基线、测试命令、历史失败、实测边界与交付步骤见 `docs/CLEAN_REF368_ICE_PATH_SLIDE_FINAL_ACCEPTANCE.md`。

## REF-368G｜冰面滑行固定脚步动画（开发补丁）
本轮从 REF-368F 实际工作区继续，版本 `REF-368G@`。修正 `UpdatePlayerSprite`：当 `wIcePathSlideHeading != 0` 且步行状态时，将 walking frame delay/index 清零并直接重算朝向图像，保持人物脚部姿势不交替；移动仍由原 `AdvancePlayerSprite` 正常推进。骑车状态优先走原动画，不冻结自行车帧。重新核实五层 Bike 公共入口与 Gold role：1F 818、B1F 251、B2F Mahogany 44、B2F Blackthorn 36、B3F 75 个 FLOOR 可新上车格；673 个 ICE 格不能直接上车。新增固定姿势/保留朝向/骑车动画保护的静态审计和错误注入。冰之通路相关测试及全量旧审计的边界见 `docs/REF368G_ICE_PATH_SLIDE_FIXED_POSE_DEV.md`。仍无新 ROM/MAP 或手机录像；Strength/PIT 继续未完成。开发交付仅一个 ZIP 两份互斥 `.patch`，不 Commit/Push。

## REF-368F｜冰之通路自动滑行开发补丁（不替代上位交付规范）
本轮已有真实 ASM 改动，显示开发版本 `REF-368F@`；仍 70 张地图、188 方向 Warp。以已应用 368C/368D/368E 01 的 `REF-368E` 工作区为增量前置，以已确认 REF-367 Git HEAD `cd88452a...` 为全量累计源；开发阶段仅交一个 ZIP 内恰好两份**互斥** `.patch`，不可叠加，无正式日志/Commit/Push/ROM。冰面自动滑行完成代码接线但尚未设备验收，Strength/PIT 未完成，迁移审计既有 35 项失败仍需区分。`RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 最高优先，详见 `docs/REF368F_ICE_PATH_LIVE_AUTO_SLIDE_DEV.md`。

## REF-368D｜本轮开发补丁交付（不替代正式项目要求）
当前是 REF-368D@ 开发态，基于用户已应用的 REF-368C 工作区。一个 ZIP 仅两份互斥 `.patch`：01 REF-368C→REF-368D 增量；02 正式 REF-367 HEAD `cd88452a05e9399b469f12fe2c6c89dd532dfcfb`→REF-368D 全量。**严禁叠加**；不制作正式提交日志、ROM、MAP，不执行 Git Commit/Push。源码测试与旧迁移失败、验收缺口见 `docs/REF368D_ICE_PATH_STAIR_HOPS_FIELD_FIX.md`。

## REF-368C｜最后一块地图 B2F Blackthorn 开发测试交付
70 张活动地图/188 方向 Warp。单 ZIP 严格两份互斥 `.patch`：01 由用户本次上传的 `REF-368B.zip` 工作区应用；02 从已确认 `REF-367` Git HEAD `cd88452a05e9399b469f12fe2c6c89dd532dfcfb` 全量应用，含 368A/368B/368C 和本次上传的 B 内额外修正。不得叠加；没有 ROM/MAP/手机验收或 Commit/Push；详见 `docs/REF368C_ICE_PATH_B2F_BLACKTHORN_FINAL_MAP_DEV.md`。

## REF-368B｜第四层 B3F 开发测试交付
沿用项目最新版强制规则：仅一个 ZIP／其中两份互斥 `.patch`；增量以用户 REF-368A 当前未提交 Worktree 为前置状态，全量以已核实 REF-367 Git HEAD `cd88452a...` 为基线并包含 REF-368A 和本轮 REF-368B。仍开发、无正式 Commit/Push 或提交日志，不能把静态检查当设备验收。详见 `docs/REF368B_ICE_PATH_B3F_FOURTH_FLOOR_DEV.md`。

## REF-368A｜冰之通路 B2F Mahogany 单区开发候选
本轮只开放 ID96 Mahogany B2F 与 B1F 的原版 #2/#1 双向楼梯；继续保证滑冰/Strength/PIT/B3F/Blackthorn B2F 关闭。开发版 REF-368A@，增量与正式 HEAD 两条互斥补丁均以用户新传 REF-367.zip 为验证基线，AI 不编 ROM／Commit／Push，工具静态 PASS 不是手机验收。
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

## REF-367L：B1F 四块临时不可推动石头已显示
- REF-367K 在 Gold B1F 四个固定石头坐标 (11,7)/(7,8)/(8,9)/(17,7) 提前实施硬阻挡，未生成对应可见对象，导致手机上看到无遮挡地面却撞墙。
- REF-367L 仅新增四个原版 SPRITE_BOULDER 静止对象，保持原版坐标及已有硬阻挡；未启用 Strength 推动/落洞和滑冰。专项审计增加对象数、坐标与阻挡一致性反向测试。
- ROM 编译、MAP ROM0≥64 B、手机显示与楼梯返回仍必须由用户验收。

## REF-367K｜B1F 当前施工边界
- Ice Path ID95 B1F（10×18 block／20×36 8x8 格）开放 Gold 资源、独立碰撞、Ice Path B1F 地点牌，1F ↔ B1F 两组 Gold LADDER 双向传送（1F #3/#4；B1F #1/#7），保持 Gold ordinal。
- B1F 四个 PIT、两处 B2F 楼梯保持封闭；四处 Gold Strength 石头坐标作为固定阻挡，暂不生成可推动对象。ICE 仍普通行走。ROCK SMASH、剧情、NPC、野怪未启用。
- 待用户 RGBDS 0.5.2 四版本编译、MAP ROM0≥64 B 与手机双方向楼梯/阻挡验收，不 Commit/Push。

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

## REF-367E 开发阶段 1F 分层合同（优先遵守用户最新范围）
- 用户要求冰之通路按层施工，REF-367E **只做 IcePath1F** 的 Gold 图像与 1F 运行 Header／Warp 预备；B1F/B2F/B3F 均保持 inactive。1F 两个楼梯目的地 B1F 尚未开放，不能提前安装活动的实际 Warp。
- 保留原版 #1/#2 的两个室外 DOWN 地毯及 #3/#4 的两个内部 STEP_IN 楼梯编号，源点 `(4,19)/(36,27)/(37,5)/(37,13)`，不得把 B1F 冰洞绕过后直接连通两边出口；完整 Route44↔Blackthorn 需要其他楼层。
- 运行时滑行、独立 tileset/COLL、地图载入和两端可退出性未真实接线前，不改游戏版本、不加活动地图或注册 Warp；Gold 数据和离线测试 PASS 不是 ROM/手机验收。开发期仍仅一个含两份互斥正向 PATCH 的 ZIP。Rock Smash 延后。

## REF-367D Ice Path 状态控制阶段边界
- 此轮为未启用 Ice Path 的开发中间版本，新增原生滑冰方向状态函数，但不把它误称为实时玩家滑冰；不得在未有安全存储、Strength/PIT、图形与 Warp 前 INCLUDE 或激活地图。`wUnusedD71F` 已被现有道具代码写入，不可作为滑冰状态槽。
- 保持 REF-366@/65活动图/172 Warp，按当前最高优先级 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 交 01/02 两份互斥 `.patch` 的单 ZIP，不做 CLEAN 或提交。

## REF-367C｜Ice Path Gold 原生 ASM 地形移动探针（仍属开发前置）
- 在 REF-367B 已暂存的 Gold 五图与原生角色读取器基础上，增加 **尚未链接** 的 LR35902 前进一步/冰上继续方向判定，及覆盖 3,060 格 × 四方向的分支执行审计。真正的玩家逐帧移动、四块 Strength、掉洞/图块/22 Warp 尚未集成，地图仍应封闭，游戏标签依然 REF-366@／65图／172 Warp；本轮不能宣称已可进入。
- 仍遵守 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt`：开发期只交一个 ZIP、两份互斥正向补丁；01 从已安装 REF-367B 的状态到本批，02 从干净正式 HEAD `a95ac8d1ddaf47575bc4f08935033d014bfa58cf` 到本批累计。用户是否已经安装 B 不得推定，先 `git apply --check`。Rock Smash 继续延期但 Strength 不延期。详情 `docs/REF367C_ICE_PATH_NATIVE_STEP_DEV.md`。

## REF-367B｜Ice Path 第二批运行机制前置（优先于历史项）
- 本批保留 REF-367A Gold 源资源，增加真实 Gold `.runtime.blk`、离线冰面/落洞/Strength 机制执行合同及独立未链接的 ASM 角色读取候选。不修改游戏 `main.asm`/版本、活动地图/注册 Warp，故只能称为机制前置开发阶段，不宣称可游玩。禁止单独开放 Warp 而留下未实现冰面。
- 开发期交付单 ZIP／两份互斥正向补丁：01 为已安装 REF-367A 的工作区增量，02 为干净 `REF-366@` HEAD `a95ac8d1ddaf47575bc4f08935033d014bfa58cf`→本批全量。用户是否安装 367A 尚未确认，应用前必须 `git apply --check`，不能叠加。用户自己执行 ROM 构建与 Commit；本批不执行。
- 本期 **Rock Smash** 不做；Ice Path 真实 **Strength** 石头+PIT/冰面仍属激活前必须功能。`RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 为上位交付规则。

## REF-367A Ice Path 资源前置阶段（遵守自动导出最新规范）
- 本批在干净 `REF-366@`、HEAD `a95ac8d1ddaf47575bc4f08935033d014bfa58cf` 之上只加入 Gold 资源暂存、审计工具和施工文档；**没有改游戏运行代码或游戏内版本**，不得声称可进入 Ice Path。开发阶段一个 ZIP 两份互斥正向 `.patch`，当前干净工作区增量与已核实 Git 基线全量在本批内容相同；不另附源码包/日志，不提前生成 CLEAN 或 Commit/Push。
- Gold 原图确有 PIT、ICE 到达点、Strength 石头，必须分不同机制实施；B3F Rock Smash 延期。资源审计只能证明静态数据来源正确，激活前必须重新核对 ROM0、Bank、完整游戏入口路径与手机实际行为。`RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 仍为最高优先级。

## CLEAN REF-366 交付基线与模式 A（2026-11-10；按项目自动导出要求）
- 本轮上次正式 HEAD：`62a851e72ca00db23d4e7ac95aec83ee4d046804`，版本 REF-365@，分支 `常规功能备份`。开发前置状态按此前交付的 REF-366A 双补丁在该干净 HEAD 上应用重建；**尚未收到用户最新手机 Worktree 导出**，若当前工作区另有修改，必须先 `git apply --check` 并核对差异。
- 游戏标签 `REF-366A@` → `REF-366@`，保持两对联洞与遗迹口、自动迈步、65 地图与 172 Warp。累计有游戏 ASM 与 `tools/` 离线审计改动，因此执行 **模式 A：3 PATCH + 2 TXT**；01 为 REF-366A 开发态→CLEAN，02 为 CLEAN→只保留游戏功能的工具反向隔离，03 为 REF-365 干净 HEAD→CLEAN 完整累计。01/03 是替代起点，不能叠加；使用 02 隔离功能提交，再 `git apply -R 02` 恢复工具提交。
- 原始自动导出要求 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 优先，不直接修改。禁止 AI 代用户编译 ROM 或 Git Commit/Push；用户已反馈洞口能够进入，但尚无全部 ROM/MAP/双口往返证据。详情见 `docs/CLEAN_REF366_UNION_CAVE_RUINS_FINAL_ACCEPTANCE.md`。

## REF-366A 联合洞穴 B1F ↔ 阿露福遗迹双侧洞口开发期约束（优先于历史例子）
- 本轮从已核实 CLEAN `REF-365@`、HEAD `62a851e72ca00db23d4e7ac95aec83ee4d046804` 开工；仍未收到新未提交工作区补丁。应以 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 为最高优先级，开发阶段只交一个 ZIP（恰好两份**互斥**正向 `.patch`），不做 CLEAN 三件套、提交日志、Commit 或 Push。
- 游戏候选 `REF-366A@`，只开已有 ID114 与 ID20 的两对 Gold 真实侧口；保持 65 活动图、增加 Warp 168→172，确保室外朝上踏入、B1F 朝下退出、室外到达后自动下迈一步；按 `docs/REF366_UNION_CAVE_RUINS_PORTALS_DEV.md` 进行逐端验收。
- 现有联合洞穴楼梯、Surf/Bike、黑暗洞穴 Field Moves 保持；Rock Smash 等未授权内容不做。不要复用上一轮 `REF-365C` 或旧 `REF-364` 的已弃用补丁基线。ROM 编译与四版 MAP、用户手机实测尚待确认。

## CLEAN REF-365@ 最新交付决议（2026-11-10，严格遵守自动导出要求）
- 以 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 为最高规范：从 REF-364 正式基线到 REF-365 累计变更同时包含游戏运行与 `tools/` 审计/测试，因此使用模式 A，两笔独立提交，单 ZIP 内 **3 份 patch + 2 份 TXT**。禁止把开发期双补丁交付规则覆盖正式 CLEAN；禁止替用户 Commit/Push。
- 清理 `01` 仅适用于已安装 REF-365C 游戏修复、未安装随后的 Warp/Field Moves 门禁的工作区；`02` 从全部清理后状态撤下工具+文档（游戏保留），`git apply -R 02` 恢复工具+文档；`03` 从已核实的 REF-364 Git HEAD 到全部清理状态，**01 和 03 不叠加**。
- `docs/CLEAN_REF365_DARK_CAVE_FINAL_ACCEPTANCE.md` 写明真实检查结果、历史失败、验收边界与使用命令；旧的 REF-365A／365C 开发交付条款均为历史记录。
## REF-365C 后续新地图验收新增约束（2026-11-10；不改变导出项目要求）
- 每次激活新地图、开通新 Warp，运行 `python tools/johto_warp_field_entry_gate.py --root .`。必须同步审查源/目标对象 Warp ordinal、源/目标坐标、实际到达分支、自动迈步、下一格地形、错误方向和相邻格，并核对 Bike/Surf/Flash/Dig 等实际公共入口是否分派到该地图。
- 本工具冻结 REF-365C 65 图/168 Warp 历史库存并深入检查黑暗洞穴 8 方向；**历史其余路线未因此获得完整实机认证**。新增非 Dark Cave 地图不能仅填 JSON 不扩充相应语义审计，详情 `docs/REF365C_WARP_FIELD_ENTRY_GUARD_DEV.md`。本轮无 ASM 修改、版本不升、仍按自动导出的 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 开发期两份互斥补丁交付。

## REF-365A 开发补丁工作区基线纠正（2026-11-10）
- 以用户上传 `REF-364.patch`（基线 `9b3609c5345248d09a6849a393019edbf7869a5e`）应用后的工作区为本轮 `01` 的前置状态。这个 patch 只含项目需求文档修改，**未安装 REF-365 游戏功能**；原交付 01 错误地以 REF-365 旧候选为前置状态，现已弃用。
- `02` 从同一已核验干净 Git HEAD 到本轮 REF-365A 完整结果。开发包只含 01/02 两份互斥正向 `.patch`，不提供源码 ZIP、日志或正式清理包。Rock Smash 技能、碎岩石头及事件全部延后。
- 不自行编译 ROM、Commit/Push；本轮只验证补丁应用及离线可执行审计，不把静态测试视为实机验收。`RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 优先于此处历史交付示例。

# REF-365 黑暗洞穴开发候选交付规则（2026-11-09；覆盖下方 REF-364 规划条款）
- **开发阶段、不是正式 CLEAN**：遵循当前分支导出的 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt`（优先于本文件历史条款）。本轮显示开发版号 `REF-365A@`，从已确认 REF-364 Git HEAD 到本候选的累计补丁基线固定为 `9b3609c5345248d09a6849a393019edbf7869a5e`。仅交一个 ZIP，**里面严格只有两份互斥补丁**：01 为此前交付的 REF-365@ 开发候选→REF-365A@ 的候选纠正增量（只有用户实际已安装该候选时才适用），02 为上传的原始 REF-364 干净 HEAD 源码→REF-365A@ 的累计全量。二选一、不叠加；不附完整工程、附加报告、提交日志，不 Commit/Push。无实际手机 Worktree 证据时，不得声称 01 是用户当前已应用状态。
- 完成本期 Gold Dark Cave **双区域同层**（Violet ID190 ↔ Blackthorn ID99）和 Route45 双向门口，Surf、Flash、Bike、跳崖、方向墙，以及 Dig／Escape Rope 的三户外入口锚点回程。活动 65 图、168 条 Warp。零 NPC／遭遇／剧情／道具事件。**用户本轮明确暂缓 Rock Smash：不放四块可碎石头、不实现技能或碎岩逻辑、不拿 Strength 替代。**原版 Rock Smash 坐标仅保留为未来参考，不纳入本期通过条件。
- 源码测试只保证静态合同与有限 ASM 分支解释，不等于 RGBDS 链接或实机验收。真实 Termux 工作区先 `git status`、`git apply --check`，用户自己构建 Red/Blue/TEST Red/TEST Blue 并核对新 MAP 的 ROM0≥64B、ROMX 空间、手机往返与旧存档；验收后才能考虑正式 CLEAN 与提交。细节见 `docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md`。

## REF-364 后续专项需求｜Dark Cave 单层双区域 Warp 与 Field Moves（2026-11-09，仅规划）
- 以 `docs/JOHTO_DARK_CAVE_TOPOLOGY_AND_FIELD_MOVES_REF364.md` 及 `docs/JOHTO_DARK_CAVE_TOPOLOGY_REF364.json` 为本洞后续施工及验收合同；已核 Gold `.asm/.blk/cave_collision.asm`：**桔梗侧 ID190 和烟墨侧 ID99 属同一层两个区域，不是 B1F/B2F**。要完成洞内 ID190 `(17,1)` `CAVE` 踩格 → ID99 `(3,25)`，以及返程 ID99 `(3,25)` `WARP_CARPET_DOWN` 朝下 → ID190 `(17,1)`，两端触发方式不对称，不许自动循环。
- REF-364 实际只开 ID190 ↔ Route31/46 的四条方向路由（活动 64 地图、164 Warp）；内部 Gold ordinal1 未登记且碰撞封闭、ID99 未活动。未来 Route45 ↔ ID99 和 ID99 ↔ ID190 两对路线共新增四方向记录，完成前**不提前修改现行计数**，始终严格 Gold 1 基 / RPP 0 基 ordinal 对照。
- 用户本阶段明确只做地形/进出洞口/Field Moves：Flash、Surf、跳崖、UP_WALL、Bike、Gold 原始四块 Rock Smash、Dig/离洞绳保存入洞来源与原路返回；Gold 无 Strength 推石对象，不得虚构。野怪/钓鱼/碎岩遇敌、NPC/训练师、剧情、道具球/隐藏物品不做。
- 以后实施需要独立 ID99 30×36 碰撞、水格、洞内同层入口到达守卫、防弹回、Flash/Surf状态与存读档；Gold 原版逐格、Warp 双向、错误方向和回程负向审计，以及新 Red/Blue/TEST ROM/MAP、ROM0≥64B 和用户手机验收。此次只是文档和需求合同，不改运行代码、不升级 `REF-364@`、不自代 Commit/Push；已存在的 REF349 Stage1 静态资源的历史 `INACTIVE` 字段不代表当下 Route46 状态。

## CLEAN REF-364 TOOL-CLEANUP｜两轮工具审计一次提交（2026-11-09）
- 最新输入是用户从 Termux `常规功能备份` 工作区导出的 `REF-364.patch`，声明 Git 基线 `d4e06edc1cd8d7c76b030c87fd34bc47a5237d24`。以该累计差异为本次单提交范围；不将历史已应用的第一轮/第二轮补丁重复叠加。
- 本次正式清理三件套只有 01（已应用 `REF-364.patch` 的工作区→CLEAN 的文档增量）、02（该导出基线→CLEAN 的累计补丁）、03（完整中文单次 Commit 日志）；01/02 **互斥**，不制作工具反向隔离补丁。
- 累计差异仅含离线 Python 工具、测试、JSON 审计合同和文档。没有游戏 ASM、地图/图块数据、ROM 构建配置、存档或游戏版本变化，继续 `REF-364@`；这次工具清理不要求 ROM 编译、MAP 或设备验收。
- 全量 pytest `939 passed / 3 failed / 189 skipped / 106 subtests passed`；3 项 #054 失败来自此源码快照缺少野外遭遇 include 数据，不属于工具清理的新增失败，也不宣称全绿。外部 Gold 逐格碰撞对照未执行，Collision-340 保留。
- 用户自行在 Termux 先检查 `git status` 与 `git apply --check`，按 01/02 其中一种路线合并为一次提交；助手不代 Commit/Push。
## CLEAN REF-364 TOOL-CLEANUP-2｜现行地图/Warp 合同与测试收口（2026-11-09）
- 基准为本轮重新上传的 `REF-364.zip`；第一轮去重和 B1F-339 历史审计归档已在基线中。活跃 Python 文件仍为 233，本轮没有新增脚本或继续删除 Collision-340。
- B2F 审计改为验证活动地图/source count、描述符 ASSERT、5-byte Warp 记录结构，不再固定 REF-343、60 maps、142 warps；Union Cave 测试更新为 1F/B1F/B2F 三层现行路由。
- RPP active Gold/header registry 更新为 64 张地图；Warp 合同更新为 164 条。主迁移审计仍逐条验证完整 164 条路由，室内注册工具验证其合同路由有序子集及全表行数。
- Surf、Town Map、Browse Index、音乐、Map Name Sign、Map Script Bank、Burned Tower 和相关故障注入测试均同步到 64 地图/当前源码结构。
- Collision-340 保留：它提供主迁移审计没有覆盖的逐格 Gold collision 与四方向陆地/Surf 移动检查。因外部 Gold 源码目录缺失，本轮没有运行 Gold 对照。
- 验证：Union Cave 17 passed/16 subtests；受影响测试集合 128 passed/31 skipped/36 subtests；B2F 审计 23/23；`validate_current_project.py --skip-pytest` 的 1,538/1,538 主迁移审计通过。
- 全仓库 pytest：939 passed、3 failed、189 skipped、106 subtests。3 项图鉴地点测试因上传 ZIP 缺少 `data/wildPokemon/` 下 60 个 include 文件而失败；不创建占位文件、不跳过、不宣称通过。
- 不改 ASM、地图/图块、`REF-364@`、构建配置或存档；不编译/链接 ROM、不生成 MAP、不做设备验收、不执行 Git Commit/Push。详见 `docs/CLEAN_REF364_TOOL_CLEANUP_2.md`。
- 本轮是当前计划中的第二轮、也是最后一轮工具清理；后续只补齐缺失数据并做最终 ROM/MAP/设备验收，不再自动开启第三轮。

## CLEAN REF-364 TOOL-CLEANUP-1｜第一批离线工具清理（2026-11-09）
- 基准是本轮用户上传的 `REF-364.zip` 完整源码快照。ZIP 不含 `.git`；本轮没有手机 Termux 实时 HEAD 或新的用户工作区补丁，**不得虚构 HEAD 累计补丁**。
- 本批仅改 Python 工具、测试、文件索引和维护文档；不改 ASM、地图/资源、构建配置、存档结构或游戏版本 `REF-364@`。独立交付为针对该上传快照的清理增量及清理后完整工程 ZIP，不声称重建 CLEAN REF-364 原始模式 A 三件套。
- 根目录 `johto_table_assert_preflight.py` 与 `tools/` 文件 SHA-256 相同（175 行），删除根目录副本；唯一命令是 `python tools/johto_table_assert_preflight.py --root .`，同步测试锁定唯一导入路径。
- 删除 6 行 `johto_gatehouse_npc_pilot_304.py` 转发 shim，保留 REF-305 正式实现；将整类无条件 skip 的 DEV-312 测试原样移至 `tools/archive/historical_tests/*.py.disabled`，但保留仍由 `johto_pilot_migration_audit.py` 调用的 `johto_gatehouse_onboarding_312.py`。
- B1F-339、Collision-340 两个独立审计暂时保留，完成当前覆盖矩阵对照后再决定。
- 定向 pytest `15 passed, 5 skipped, 10 subtests passed`；`validate_current_project.py --skip-pytest` 的 ASM 1851 文件、表长 3 项、主迁移审计 1538/1538 均通过。未运行完整 pytest、未编译/链接 ROM、未生成新 MAP、未设备验收；助手不操作用户 Git Commit/Push。
- 用户在实际仓库应用前先 `git apply --check`，并自行核对 `git status`；本批不升游戏版本。

## CLEAN REF-364｜#054 图鉴地点去重和地区形态 AREA 调查（2026-11-08）
- 用户导出 `REF-363(2).zip` 提供分支 `常规功能备份`、干净 HEAD `bf682c5ca1e7b67c2d0d21a949b86a72b6a08378`、版本 `REF-363@`；未读取 Termux 实际新 Git HEAD。以本次 `REF-363A` 候选复建清理状态，正式提升 `REF-364@`，不更改候选已验收的算法。
- #054 每张地图、每个陆地／水面组只记录一次 MapID；用户提供 Tentacool、Dugtrio、Slowpoke 三张 AREA 正常截图，其他设备/形态尚未实测。另确认地区形态 AREA 仍按 Species 而非槽位过滤，列为后续独立项目，不改运行路径。
- 累计改动包括 ASM 和 tools 审计／测试，因此执行**模式 A**：ZIP 内 01 REF-363A候选→CLEAN、02 最终→仅功能反向隔离、03 HEAD→CLEAN 累计，以及两份中文日志。01／03 互斥；02 隔离后功能 Commit，反向恢复02后工具 Commit。助手不替用户编译 ROM、Commit 或 Push。
- 旧 REF-363 MAP 不等于 REF-364 的空间证据；新版本 Red MAP、必要的 Blue/TEST 均由用户核验。详细 `docs/CLEAN_REF364_POKEDEX_HABITAT_ACCEPTANCE.md`。

## CLEAN REF-363｜双方训练师退场一次合并提交（2026-11-08）
- **真实用户补丁**：上传 `REF-363.patch` 明确声明分支 `常规功能备份`，基线 `ab52a4620d5b262ede727d1a663995cf41192677`，工作区路径 `/data/data/com.termux/files/home/rpp-backup`。用户说明 REF-362 原独立提交已撤回，本轮自该基线一次合并 REF-361、REF-362、REF-363，不把中间开发版本当作历史 Git Commit。
- **精确回放**：从 CLEAN REF-360 源码复原基线，用户补丁涉及 18 个文件；旧文件的 Git Blob 与基线全部匹配，上传补丁正向应用后的 18 个新文件 Git Blob 全部一致。这个核验验证所提供的补丁与源码快照，不冒充在用户手机上执行了 `git rev-parse`。
- **功能和版本**：`REF-360@` → `REF-363@`。玩家 A=9 向左退场（9 步）和对方 A=8 向右退场（8 步）均使用 7 行单次 VBlank tile-only `$87`，保持每步 2 帧；保存、关闭、恢复原 AutoBG。玩家源 row 5～11、对方源 row 0～6。保留 REF 原 CGB 屏幕坐标属性图，`home/vcopy.asm` 增加跨 VRAM 页进位；不改其他游戏运行路径。
- **色彩回归教训**：REF-361 初版误用 `WindowTransferBgRowsAndColors`，按 Tile ID 读取本应按屏幕坐标解释的 `W2_TilesetPaletteMap`，意外重写 BG 属性，造成玩家与对方 Pokémon 局部颜色异常。REF-362 改为 bit7 tile-only；REF-363 对双方退场统一使用这条保护路径。永久记录在 `RPP_DEVELOPMENT_PITFALLS.md`；不移植中文项目不同的 Palette ID／缓存／loader。
- **用户录像**：用户 `363.mp4` 包含三次对方训练师向右退场，逐帧可见约每 33 毫秒右移 8 像素，没有发现明显分行撕裂或局部绿色/粉红跳色；此前 `362.mp4` 的男女玩家退场颜色验收保留。仅认定录像实际覆盖场景，不能外推所有战斗组合。
- **测试和构建边界**：上传工作区源码的完整 pytest `908 passed, 35 failed, 196 skipped, 98 subtests passed`；35 项历史失败仍未解决。未获得四种新 ROM/MAP 供独立核验，Red/Blue/TEST Red/TEST Blue、ROM0≥64B、Bank `$0F` 与浮动 ROMX 空间由维护者归档；静态测试与视频都不代替该检查。
- **三件套和一次 Commit**：01 `REF-363` 用户上传工作区→CLEAN 的文档整理补丁；02 用户补丁声明的 `ab52a4620d5b262ede727d1a663995cf41192677`（CLEAN REF-360）→CLEAN REF-363 的累计补丁；03 `commit-message.txt`。01/02 互斥二选一。提交日志只写 REF-360→363 可从运行代码验证的变更，不写文档、测试数量、录像、承诺或无法从代码证明的事项。
- **操作**：用户在真实 Termux 工作区选择适合基线的唯一补丁执行 `git apply --check`，再应用并核对 `git status` 后自己 Commit/可选 Push。助手不修改用户实时工作区、不执行 Git Commit/Push、不制作额外隔离补丁。

## REF-363 开发期历史记录（已纳入 CLEAN REF-363）｜双方训练师退场原子刷新（2026-11-08）
- **当时的开发基线记录**：开发候选曾基于 CLEAN REF-362 源码快照；用户随后明确撤回 REF-362 独立提交，改为 REF-360→REF-363 合并提交。当前唯一正式补丁基线以用户提供的 `REF-363.patch` 为准，不再照此前开发候选的基线说明操作。
- **修改目标**：REF-362 只把玩家 A=9 向左退场改为 7 行单 VBlank tile-only；A=8 对方训练师向右退场仍保留旧 AutoBG 分批刷新。本版将敌方路径也纳入相同的 `$87` tile-only 7 行复制。敌方源行 `coord(0,0)` / 目标偏移 0；玩家源行 `coord(0,5)` / 目标偏移 `5 * BG_MAP_WIDTH`。
- **必须保持**：玩家左移 9 步、敌方右移 8 步、每步 2 帧、原 `SlideTrainerPicOffScreen` A/HL 跨 Bank ABI、浮动 ROMX 放置；双方都只更新 Tile ID，不触碰 VBK 1 属性。两方向在整个滑动期间保存并关闭 `H_AUTOBGTRANSFERENABLED`，返回时恢复原值（不可硬设为 1）。
- **边界**：不改训练师移动方向/步数、入场动画、`LoadPlayerBackPic` OAM 属性、战斗 HUD、RGB555 palette loader、HP tile-only 调用或其他菜单；不新增 HRAM/WRAM、不改 VBlank 服务。
- **验证**：双方退场专项静态测试 `10 passed`；退场测试 + 3 个门口版本回归测试 `30 passed`。完整 pytest `908 passed, 35 failed, 196 skipped, 98 subtests passed`；失败测试标识集合与 REF-362 基线相同，没有新增失败。静态 PASS 不代表 RGBDS 链接、MAP 空间或设备逐帧验收；Red/Blue/TEST Red/TEST Blue 及实机验证待用户执行。
- **交付边界**：开发阶段只交增量补丁、完整工程 ZIP、中文说明；不制作 CLEAN 三件套，不代编译/链接 ROM，不 Commit/Push。待用户实机验收后再按一次 Commit 清理。

## REF-362 阶段性清理历史（独立提交已撤回，现并入 CLEAN REF-363）
- **版本与代码范围**：游戏版本 `REF-362@`。玩家左退场 7 行 VBlank 复制使用 bit7 tile-only，仅更新 BG Tile ID、保留战斗 CGB 属性图；`home/vcopy.asm` 为 32-byte VRAM 行步进补目标高字节跨页进位。玩家每步 2 帧与敌方右退场原路径保持。
- **本次回归原因（必须留在开发陷阱文档）**：REF-361 为实现 7 行同帧提交，选用了普通 `WindowTransferBgRowsAndColors` 属性复制路径；但战斗 `SetPal_Battle_Common` 建立的是 `W2_TileBasedPalettes=0` 屏幕坐标 palette map，普通 helper 却按 Tile ID 查 `W2_TilesetPaletteMap`，导致错误 palette index 写入 VBK 1。CLEAN REF-362 改用 tile-only 保留属性图。不得移植中文工程的另一套 Palette ID/缓存/loader。
- **用户实机验收**：用户提供 `362.mp4` 并确认男、女主角均已测试；录像未观察到此前玩家局部绿色/粉红跳色或对方 Pokémon 属性异常，退场流畅度保持。验收边界见 `docs/CLEAN_REF362_BATTLE_TRAINER_EXIT_ACCEPTANCE.md`。
- **自动化验证**：定向静态测试 `40 passed, 1 skipped`；完整 pytest `908 passed, 35 failed, 196 skipped, 98 subtests passed`。保留 35 项既有失败，不能称全仓库全绿。
- **尚未归档的构建证据**：未获得 Red/Blue/TEST Red/TEST Blue 最新 ROM/MAP；ROM0≥64B、Bank `$0F` 与浮动 ROMX 空间仍由维护者在真实工作区归档。本轮未由助手编译/链接 ROM，也未执行 Git Commit/Push。
- **清理三件套**：01 `REF-362` 当前候选源码快照→CLEAN 的文档清理增量；02 已知干净 REF-356 HEAD `e8da25d149f2afdf8df0f550668d16807fcb171c`→CLEAN REF-362 的累计补丁；另附中文 Commit 日志。01/02 互斥二选一。01 基于本轮可复查的 REF-362 完整源码快照，不代表已读取用户手机实时 `git status`；应用前必须 `git apply --check`。02 从上述 REF-356 HEAD 起重建 REF-357～REF-362 全部内容。
- **补丁选择**：用户已说明 REF-360 已提交，因此若当前真实 HEAD 位于 REF-360 提交之后，应使用 01；02 仅适用于 `git rev-parse HEAD` 恰好为上述 REF-356 哈希的仓库。用户未提供 REF-360 提交后的 HEAD 哈希，本轮不虚构该基线，也不把 02 标成用户当前仓库可直接应用。
- **Commit 日志范围**：只写 REF-361→REF-362 可从源码确认的运行代码变更，不将测试结果、用户录像、文档、工具或未由代码体现的事项写入 Commit message。功能、测试和维护文档仍按项目单次 Commit 规则一起提交。
- **用户操作边界**：用户自行应用其中一份补丁并核对后 Commit/可选 Push；助手不代 Commit/Push。两份补丁不可叠加。

## REF-362 开发候选｜玩家训练师左退场 CGB 属性保护（2026-11-08）
- 输入基线：本轮可复查的完整工程是 `REF-361_完整工程_开发候选.zip`；用户上传 `361女性.mp4` 作为颜色异常证据。未获得用户提交后的新 Git HEAD，也无法从连接的 Windows 工作区读取实时 `git status`，因此不虚构 HEAD/hash。交付补丁仅针对该 REF-361 完整工程快照；用户真实 Termux 工作区先执行 `git apply --check`，如有额外改动必须重新核对。
- **用户明确约束**：中文历史 #012 只作为问题拆分/设计参考；其调色板表、Palette ID、硬件缓存同步及 loader 属另一套颜色架构，禁止直接移植。本次保留 REF 自己的 RGB555、`W2_BgPaletteData`、`W2_SprPaletteData`、`W2_TilesetPaletteMap` 与 VBlank palette pipeline。
- 根因：战斗 `SetPal_Battle_Common` 将 `W2_TileBasedPalettes=0`，此时 `W2_TilesetPaletteMap` 是屏幕坐标 map；`WindowTransferBgRowsAndColors` 却将源 Tile ID 当索引读取该表。REF-361 用普通 VBlank 全行复制时因此可能把错误 palette 属性写进 VBK 1，导致玩家与对方 Pokémon 局部跳色。
- 最小修复：玩家左退场 7 行复制改为 `H_VBCOPYBGNUMROWS=$87` 的 bit7 tile-only 模式，只写 VBK 0，保留已经正确建立的 VBK 1 属性；扩展 `home/vcopy.asm` 的 tile-only 行步进，在 32-byte VRAM row stride 跨 `$xxFF->$xx00` 时给目标高字节进位。现有 HP tile-only 调用不跨页，行为保持不变。未改 `LoadPlayerBackPic` OAM 属性、入战白闪、Battle Window、RGB555 palette loader、敌人右移或其他菜单。
- 游戏 ASM 改动必须升版 `REF-361@` → `REF-362@`；运行源码、专项测试、FEATURES/TODO/开发陷阱与验收文档同一候选补丁。**开发期仅交增量补丁、完整工程 ZIP、中文说明；不制作正式 CLEAN 三件套，不编译/链接 ROM，不 Commit/Push。**
- 静态测试只证明复制模式和跨页进位合同，不证明实机颜色。用户必须分别测试男/女主角，并构建 Red/Blue/TEST Red/TEST Blue、检查最新 MAP 的 ROM0≥64B 与 ROMX 空间。详见 `docs/REF362_PLAYER_TRAINER_EXIT_PALETTE_DEV.md`。

## REF-361 开发候选历史记录｜玩家训练师左退场 7 行 VBlank 原子刷新（2026-11-08；颜色复制路径已由 REF-362 修正）
- 输入基线：用户已经确认提交 REF-360，但本轮**尚未上传提交后的新 HEAD**；以经 CLEAN 回放验证的 `REF-360` 源码快照作为可复查工作区基线，不虚构 Git 哈希。补丁只供这个状态，先 `git apply --check`，用户端如果有额外差异需重新核对。
- **唯一运行修复目标**：对照中文 #012 `c6685bf5`，只处理玩家训练师向左滑出屏幕时 7 行图块的分帧撕裂；保持敌方右移、两帧节奏、已有入战黑色调色板修复、战斗 Window / OAM 头部属性及其他菜单完全不动。
- Bank `$0F` 在旧 MAP 中只有约3B余量，禁止就地扩大 `SlideTrainerPicOffScreen`。现有标签用 `hSlideAmount`＋`DE` 安全转发 A/HL 到**浮动 ROMX**，不能直接裸 `jpab` 破坏入参。REF-361 初版复用 `VBlankCopyBgMap` 普通 7 行属性复制；该属性路径在 REF-362 被证明不适用于战斗 screen-coordinate palette map，现已改为 bit7 tile-only 并补跨页进位。玩家保存/恢复 `H_AUTOBGTRANSFERENABLED`，不新增 HRAM/WRAM/全局中断逻辑。
- 实际 ASM 改动，开发阶段立即将游戏版本 `REF-360@` 升为 `REF-361@`；源码、专项测试、文档同一候选补丁；等用户实机验收再按一次 Commit 制作正式 CLEAN 三件套。**本轮不代编译 ROM，不代 Commit/Push**；静态测试与旧 MAP 不证明 RGBDS Red/Blue/TEST Red/TEST Blue 正常链接或手机无撕裂。详见 `docs/REF361_PLAYER_TRAINER_LEFT_EXIT_DEV.md`。

## CLEAN REF-360｜Player PC 主菜单人物遮挡修复与 PC 菜单累计收口（2026-11-08）
- **正式基线**：用户本轮上传的 `REF-360.patch` 标明分支 `常规功能备份`、基线 `e8da25d149f2afdf8df0f550668d16807fcb171c`（历史提交 #514，`REF-356`）。不把 REF-360 未提交工作区冒充新 HEAD。
- **补丁核验**：当前工作区补丁涉及 25 个文件（843 additions / 56 deletions）。以 REF-360 完整源码快照正向应用、反向重建后，25 个变更文件的旧/新 Git blob ID 均与补丁索引吻合；补丁正向 `git apply --check` 与反向 `git apply --reverse --check` 均通过。打包时保留 `scripts/OaksLab.asm`、`text/maps/OaksLab.asm`、`engine/menu/players_pc.asm` 的可执行权限。
- **运行源码冻结**：游戏版本保持 `REF-360@`。本次 CLEAN 不修改运行 ASM、测试逻辑或游戏版本；仅更新功能索引、待办、开发陷阱和验收文档。Player PC 的唯一一次 `UpdateSprites` 已在 REF-360 候选中移到完整父菜单提示框之后，不增加调用次数。
- **用户实机反馈**：用户明确确认 `360.mp4` 是 REF-360 ROM 的实测录像。录像及用户补充反馈覆盖 Player PC 父菜单人物不再压框，以及 Withdraw/Deposit/Toss、数量确认、返回和退出地图等已测路径。不得将该证据扩大为所有存档、所有输入组合或四种 ROM 构建均通过。
- **专项测试**：REF-354～REF-360 相关定向测试 `128 passed`。完整 pytest 基线（反向重建 REF-356）为 `837 passed, 61 failed, 196 skipped, 98 subtests passed`；REF-360 为 `873 passed, 60 failed, 196 skipped, 98 subtests passed`。失败项集合未新增失败，修正一项历史 REF-354 固定版本断言；完整测试仍非全绿，不能写成全仓库通过。
- **未完成的独立证据**：本轮未由助手执行 RGBDS 构建、未生成 Red/Blue/TEST Red/TEST Blue 新 MAP，也未核验 ROM0/ROMX 余量；用户的 REF-360 视频确认不替代四种构建/MAP 归档。助手不执行 Git Commit/Push。
- **清理三件套（一次 Commit）**：01 `REF-360` 当前工作区→CLEAN 的文档增量补丁；02 干净 `e8da25d149f2afdf8df0f550668d16807fcb171c`（REF-356）→CLEAN 的累计补丁；另附一份中文 `commit-message.txt`。01/02 **互斥二选一，不可叠加**。功能、版本、测试、工具与文档一次 Git Commit，不制作工具反向隔离补丁，不拆第二笔提交。用户在真实 Termux 仓库自行 `git apply --check`、应用并 Commit/可选 Push。

## REF-360 开发期历史记录｜玩家道具 PC 父菜单精灵遮挡（已由上方 CLEAN REF-360 收口）
- **唯一可验证基线**：本轮上传的 `REF-359.zip`。用户实测只有 Player PC 四选项父菜单（含固定底部提示框）会露出人物；道具 Withdraw/Deposit/Toss、数量确认及 Bill's PC 宝可梦主/二级菜单均正常，不扩大修改范围。
- `engine/menu/players_pc.asm` 只将父菜单已有的**一次** `UpdateSprites` 从上方菜单框后移至下方 `TextBoxBorder`/`PlaceString` 后、BG 传输开启前，保证裁剪读取完整 `wTileMap`；保留 REF-358 即时显示/B 松键门控和 REF-359 旧问句注释，不改宝可梦、道具列表及公共精灵函数。
- ASM 已改，开发候选也必须升版 `REF-359@` → `REF-360@`（等长）；功能源码、专项回归测试、FEATURES/TODO/开发文档配套交付，正式验收后仍要求**同一个 Commit**，不拆功能/工具提交。这里不代 Commit/Push、不执行 ROM 编译。
- 开发交付的 `01_REF359_to_REF360.patch` 以**本次 REF-359 ZIP 精确内容**为基线；若另外提供完整源码 ZIP，它与补丁二选一，不可叠加。并未获得可核验的原始 REF-357 当前工作区，**不伪造** REF-357→REF-360 的累计补丁，也不将历史提交导出当作当前工作区。
- Python 静态测试和补丁正反回放不能替代 RGBDS：需用户在实际仓库构建 Red/Blue/TEST Red/TEST Blue 并检查新 MAP/ROM0/ROMX，实机确认人物不再压框、退出地图主角可见、B 松开/返回速度无回归。用户确认前不做正式清理三件套。 本条为开发候选阶段的历史限制；用户已确认 REF-360 实测录像，当前正式收口状态以本文档上方 CLEAN REF-360 记录为准。

## REF-359 开发期｜停用玩家道具 PC 重复提问（2026-11-08）
- 本轮修改执行中的游戏 ASM；按规范 `REF-358@` → `REF-359@`，不等正式清理。旧问句调用、FAR 包装器、英文正文逐行注释保留，不删除历史。
- 只交开发候选：01 针对已应用 REF-358 返回提速补丁的工作区；02 针对用户此前上传的原始 REF-357 ZIP 状态，累计到最终 REF-359；互斥二选一，用户实测后再正式清理三件套。
- 功能、测试、文档仍要求日后在同一个 Commit 提交，当前不编译 ROM、不代提交。

## REF-358 开发阶段｜游戏 ASM 改动必须升版本（2026-11-08）
- 纠正此前 REF-357 热修后未升版的错误：本轮优化玩家 PC 返回显示的实际运行 ASM，开发阶段也统一升级为 `REF-358@`，不等正式清理才升版。
- 本次只制作开发测试补丁：01 以前次 REF-357 两次 PC 修复均已应用的状态为基线；02 以用户上传的实际 `REF-357.zip` 工作区为基线。互斥，不叠加。相关代码、测试、维护文档一同交付，用户实测后再安排一次提交三件套。
- 已从 MP4 尾部 `GBPK-INPUT-LOG` 恢复 B 的视频时间戳；此录像中宝可梦返回约0.20秒、道具返回约0.57～0.60秒（包含录制缓冲）。专项源码测试不代表 RGBDS 已链接，需用户新构建及设备确认。

## CLEAN REF-356｜正式收口、单次提交与验证边界（2026-11-08）
- **本版本功能 ASM、数值计算、补丁中已有的回归测试和游戏版号 `REF-356@` 均保持最终候选状态**；本次清理只更新功能/测试文档及正式收口记录，不重新调整长按输入逻辑。
- 功能、专项测试、工具、文档必须与 REF-356 版本号一起**合并为一次 Git Commit**；不得拆第二笔或制作工具隔离提交。用户自行在 Termux `git apply --check`、`git apply`、Commit/Push；这里不操作用户仓库。
- 清理三件套严格两份互斥补丁加一份中文提交日志：01 已针对用户本轮上传的 `REF-356.patch` 工作区（完成长按松开重按回卷、尚未包含左右同频补充）逐文件复现，**同时补入**左右同频的源码注释/专项测试及正式清理文档；02 针对干净 REF-355 HEAD `2e04b40a23859a7e3d8719451af2e849d92a229c`。两条路线的文件内容与权限已核对一致；此验证基于工作区导出，不代表能访问手机实时状态。
- 用户已明确反馈最新输入行为测试正常；本地 141 项相关定向测试和正反向打补丁核验不能证明全部 ROM 编译、MAP 空间、设备/存档组合。REF-355 的 SELL 旧调用/包装/正文仍逐行注释保留，Flash / PC/SELL 描述不做重构。验收细节见 `docs/REF356_QUANTITY_REPEAT_DEV.md`。

# CLEAN REF-354｜Spark / 扩展动画修复：单次提交规则（2026-11-07）
- 本轮遵照用户明确要求：**游戏功能、测试场景、专项测试工具、文档一笔 Git Commit，不得做二次提交或隔离补丁**；不修改长期项目其他版本的提交规则。
- 基线：此前正式清理后 REF-353 源码；用户已确认提交过 REF-353，但**未提供新的 Git HEAD 哈希或当下的 REF-354 工作区补丁**。本三件套的01严格针对上一轮 `REF354_复核修正版_可见伤害及动画测试候选.zip` 的最终内容，02针对本项目记录的干净 REF-353 源码状态，不能伪称已经验证用户手机上的新 HEAD。两份互斥，不叠加；先 `git apply --check`。
- 正式显示 `REF-354@`；CLEAN 只补项目文档、待办与验收事实，运行 ASM、测试场景、测试逻辑保持修正版原样。遗留条目按“现存已修、未来架构、规则待定、设计选择、证据未全”分开记于 `TODO.md` 与 `docs/REF354_BATTLE_FOLLOWUP_BACKLOG.md`。
- 录像只覆盖用户录制的22/23/24/26/27（均表现符合预期）；25、烧伤/平局、派生招式、其他扩展 ordinal 和四种新 ROM/MAP 未全面验收。REF-354 中已有 Red MAP 只能提供部分符号/空间线索，不能代表四种构建通过。本助手不代执行 Commit/Push，也不把静态检查冒充真机构建。
- 本次“清理三件套”是**01 候选增量、02 基线累计、commit-message.txt**三个文件；不制作隔离补丁、不混入审查日志原文充当自动验收，详细说明见 `docs/CLEAN_REF354_BATTLE_FINAL_ACCEPTANCE.md`。

# REF-354 复核记录：测试夹具纠错（开发候选）
- 用户要求场景可直观看出修复区别，故补全22–27的 Snorlax 开场接线；Spark 四项固定120 HP / 100目标防御，补逐项操作和预期手册。战斗正式算法及 REF-352/353 转场不变。仅交测试修正候选，未真实编译/提交。

# REF-354 开发候选｜Spark 伤害 ABI / EXT 动画身份修复（2026-11-07）

- 用户已将 REF-353 山洞统一房门转场提交为干净工作区；本轮以此前正式清理后的 **REF-353 源码状态**作为开发基线。**当前真实 Git HEAD 新哈希未随本轮附件上传，因此不虚构 HEAD 值**。未应用旧 REF-351A 审查快照或旧 REF-353 补丁。
- `engine/battle/physical_special_split.asm` 的 Dynamic Spark 计算在所有出口保存/恢复 DE，防止 `GetDamageVarsForPlayerAttack` / `GetDamageVarsForEnemyAttack` 输入的威力 D 被特殊能力地址覆盖；原 Attack≥Special 为 Physical、否则 Special、烧伤分类与伤害分离规则不变；为 255 条普通分类补上长度 ASSERT。
- `data/extended_move_animations.asm` 在 EXT02 独立嬉闹动画特判后，对其他当前有效扩展 ordinal 直接使用 MoveNum 的**兼容动画字节**，不以 ordinal 进入普通招式动画覆盖表，避免 EXT13→Spark 等8项碰撞。普通 Spark 的 Gold 专用动画保持不变。
- `BATTLE_TEST_BUILD` 现有 Pokey→SELECT TEST→TRANSFORM TEST 扩为9页27项，新增22–27：双方 Spark 的物理/特殊分支与 EXT13/EXT04 动画。原21项不删，且测试夹具只在 TEST ROM 编入，正式 Red/Blue 不包含。详情及实测步骤见 `docs/REF354_SPARK_EXT_ANIMATION_DEV.md`。
- 项目长期限制继续有效：AI 不编译 ROM、不 Commit/Push；本轮无 Red/Blue/TEST Red/TEST Blue 新 MAP。静态检查不替代实机 HP 数值及动画验证。验收前仅交开发候选，不制作正式清理三件套；功能、测试、文档将遵守用户此前明确的**一次提交**要求。

## CLEAN REF-353｜山洞进出统一房门转场（2026-11-07，用户特批单提交）
- 当前最新提交基线：`常规功能备份` / `d5c2bba00ad769b8fbab0cc749578f1826601446`（干净 `REF-352.zip`）。`REF-353.patch` 为当前未提交工作树，已包含暗洞淡出 `+11` 热修。正式显示 `REF-353@`；本轮清理仅修改文档，不重写经过录像确认的运行 ASM。
- 本次用户确认 `353修复.mp4` 的 Rock Tunnel 正常进出，无 Flash/有 Flash 出洞未见白闪、角色或地图残留；不把此录像扩大为 Johto Dark Cave/音频/所有四种构建验证。新 ROM/MAP 尚待本机 RGBDS 0.5.2 构建与 ROM0≥64B 检查。
- **明确延续用户在 REF-352 的要求：功能、工具、测试和文档一次 Git Commit**。本次 ZIP 固定 `01`（已打用户 REF-353.patch → 清理后的文档增量）、`02`（上述干净 HEAD → 最终完整状态）、`commit-message.txt`；01/02 互斥，不含反向隔离。Commit/Push 由用户在真实仓库自行完成。详见 `docs/CLEAN_REF353_CAVE_SHARED_DOORWAY_ACCEPTANCE.md`。

## 历史记录：REF-353 开发候选阶段要求（已由上方 CLEAN REF-353 取代）
- 用户要求进出山洞与普通房门一致，不再因 Flash/暗洞调色板进入 LCD-off 白闪路径。本轮以用户 `REF-352.zip` 为唯一工作区基线，游戏版号开发候选 `REF-353@`。保留原 REF-352 作为回退基底。
- 仅正常 Warp 统一黑渐暗+LCD-on 安全加载；已暗洞穴逐阶段只变暗不变亮，暗洞出门延迟恢复调色板直到地图及主角图形已装载。仍保留非普通门、战斗、Warp Pad 的旧路径。
- 本轮开发只交 REF-352→REF-353 的候选补丁，不做正式清理三件套；工具/测试与运行代码同包交付，最终用户验收后再决定 Git 提交。
- 未运行 RGBDS 0.5.2 实际编译、未生成新 Red/Blue/TEST MAP、未手机测试、未 Commit/Push。静态预检不能证明无白闪。详见 `docs/REF353_CAVE_SHARED_DOORWAY_DEV.md`。

## CLEAN REF-352｜普通房门提速清理（2026-11-07；本轮用户特批单提交）
- **基线**：`REF-351B.zip` 导出记录为分支 `常规功能备份`、干净 HEAD `2d3942cfddfb22e7568e842bc29d800b5c4ac8b3`；原 ZIP 不含 `.git`。已提交 REF-351B 不再重复套旧补丁。
- **本次最终指示优先**：用户明确表示要把功能和工具“一起提交”，并反对再操作工具／文档隔离；因此本轮作为特批**只准备一次 Git Commit**。运行 ASM、版本号、3 个 `tools/tests` 专项脚本与 7 个清理文档全部同一笔；不采用常规模 A 的两笔隔离流程，不更改其他项目的长期规范。
- **版本与行为**：开发候选 `REF-351C@` 正式升到 `REF-352@`；房门 LCD-on 安全双字节图形复制和 guard 延后释放保持录像验收版原行为。其他 VBlank、HDMA、RGB555、地图、音频及旧档格式不变。
- **本轮单提交三件套**：01 已打 REF-351C 候选→REF-352 清理的增量补丁；02 已确认干净 HEAD→REF-352 完整全量补丁；`commit-message.txt` 单份中文提交日志。01/02 互斥二选一，应用后直接核对变更并一次提交；**没有隔离补丁，不要使用旧 REF-352 三补丁版本**。
- **验证边界**：已执行静态检查与补丁回放不等于新 ROM 编译或设备全面验收；旧 REF-351B Red MAP ROM0 252B 是历史证据。REF-352 四种目标的新 ROM/MAP 仍须用户本机构建。

## CLEAN REF-349｜版本修订后的正式清理三件套（取代下方上一轮清理说明）
- 本轮在已上传的 `REF-348.patch` Worktree基础上重做：游戏内 `data/game_version.asm` 等长升级 `REF-348@` → `REF-349@`；除此之外不改变运行功能、地图或ROM布局。正式 HEAD 仍是 `3a53f2d3`，64张地图/164 Warp不变。
- 版本检查工具与相关旧测试夹具同步升级到 `REF-349@`；对应测试运行详情及剩余失败只写在 `docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md`，**两份 Git 提交日志只列代码、资源、工具及文档的修改内容，不写测试数字或验收结论**。
- 01用户原始 Worktree→新版清理；02新版清理→仅功能（含版本号）的隔离；03干净HEAD→新版清理全量。01与03互斥。先暂用02提交功能，之后 `git apply -R 02` 恢复工具/文档提交第二笔。不得将旧版三件套叠加到新版。AI不编ROM、不Commit/Push。
- 用户新 MAP 仍是升级前的 REF-348 Red/Blue，ROM0 386B、Bank1 4B、Bank4 23B只是历史预算参考；REF-349 Red/Blue/TEST MAP 和设备最终验收待用户新构建。

## CLEAN REF-349｜Dark Cave 正式清理三件套（2026-11-06，准备双提交）
- **真实前置**：用户 `REF-348.patch` 为当前 Worktree，分支 `常规功能备份`、已提交 HEAD 仍为 `3a53f2d3a38e9b0c1ae89d5f4f722a00369d0ad4`；不能用任何 REF-348/349 中间开发补丁当成新 HEAD。经 `REF-348(2).zip` 原工作区补丁反向重建确认，同一干净 HEAD 能正向应用用户最新补丁。
- **源码冻结**：本轮不修改游戏ASM/资源、版本 `REF-348`，64图/164Warp，ID190的31/46号道路双出口、Surf/26 HOP/Flash/Gold颜色/骑车均按用户当前源码保留。用户明确确认Surf与跳崖正常，不等于46号道路、自行车及所有旧档回归完整实测。
- **最新空间**：用户 `MAP_20261106_192350.zip` 仅Red/Blue同版 `REF-348` MAP，ROM0各386B（≥64B）、ROMX Bank`$01`各4B、Bank`$04`各23B、`$2A`各15,001B。TEST MAP、ROM二进制与设备全场景验收仍缺，禁止声明三版通过。
- **模式A两笔**：01 已应用用户工作区→清理的工具/文档增量；02 完整最终→暂时仅功能的隔离补丁；03 干净 HEAD→清理累计全量。01/03互斥；先在最终状态打02并提交功能，再 `git apply -R 02` 恢复工具/文档提交第二笔。ZIP同时附中文 `commit-message.txt`、`commit-message-tool.txt`。AI不自行编ROM、不Git Commit/Push。完整界限见 `docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md`。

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

## REF-349｜Dark Cave Gold 跳崖实机修复（2026-11-06，验收前）
- 前置：最新 `REF349_DARK_CAVE_SURF_HOP_GOLD_HOTFIX_DEV.zip` 修复候选（已含冲浪及前两轮视觉修复），正式 Git HEAD 仍为 `3a53f2d3`，不能把工作区候选当成已提交 HEAD。
- **本次根因**：`CollisionCheckOnLand` 先调用 `JohtoPilotIsClosedOutdoorEdge`，旧 Dark Cave 分派直接借用 `JohtoDarkCaveLandDecision`，在角色站在 Gold HOP 地格、面前为 WALL 时提前阻挡，后面的 `HandleLedges` 根本没有机会触发。烧焦塔/联合洞穴的前置检查只做边界，因此行为不同。
- **修复**：Dark Cave 前置守卫只阻止 40×36 地图四边越界；内部 HOP/WALL/UP_WALL/WATER 统一继续由 `JohtoOverworldSouthLandDecision` 先 `HandleLedges` 再执行 Gold 角色碰撞。26个 Gold HOP 源坐标、两步执行、冲浪、Flash、调色、出洞迈步和其他地图运行代码均不变。
- **交付**：开发阶段单 ZIP 中两份互斥正向补丁：01 上一轮 Surf/HOP 修复候选→本轮修复，02 正式 HEAD `3a53f2d3`→累计本轮。不能叠加；不编 ROM、不 Commit/Push、不做清理三件套。专项测试/静态审计无法代替用户 Red/Blue/TEST 编译 MAP 与设备实测，需检验 ROM0≥64B、ROMX `$41` 余量、26处跳崖与水边上岸。

## REF-349｜Surf／跳崖 Gold 运行行为修复（2026-11-06，设备验收前）
- 新输入为上一轮 `REF349_DARK_CAVE_VIDEO_FLASH_HOTFIX_DEV.zip` 的最终候选，正式 Git HEAD 仍为 `3a53f2d3`。修改了 Dark Cave 冲浪状态保留（含队伍摘要 LCD-off）、Surfboard 定向上岸、Fog/Soul 临时徽章兼容，以及26个 Gold HOP 原格起跳与落点合同；其余地图/Warp/黑暗视觉不变，游戏显示 REF-348。
- 当前开发期只交一个ZIP内**两份互斥正向补丁**：01 上轮视频热修候选→本轮候选，02 正式 HEAD `3a53f2d3`→本轮累计。二选一，不叠加；不编 ROM、不Commit/Push、不提前做正式清理三件套。
- 旧 MAP 和源级回归不构成本轮编译和手机验收；特别关注 ROM0≥64B、Bank `$04` 几字节余量、坐骑精灵、上下岸、26个跳崖、旧档与关都回归。详见 `docs/REF349_DARK_CAVE_VIOLET_STAGE2.md` 顶部。

## REF-349｜用户 Gold/RPP 视频二次视觉修复（2026-11-06，开发候选）
- 输入基线：`REF-348(2).zip` 当前 Worktree + `REF349_DARK_CAVE_VIOLET_HOTFIX_DEV.zip` 前一轮修复候选；正式 HEAD 仍以用户最新 RPP 导出 `3a53f2d3a38e9b0c1ae89d5f4f722a00369d0ad4` 为准，未获更新 Git 提交证据。
- 只改变 Dark Cave 的暗背景/玩家可见性和进出洞调色时序。Gold 进洞的白色淡出是正确效果，RPP 的全亮紫洞暴露是错误；保留已修复的31号道路自动DOWN一步、Flash/Surf和未开放出口。
- 开发期只交 ZIP 内两份互斥正向补丁：01 从上一轮 `REF349_DARK_CAVE_VIOLET_HOTFIX_DEV` 结果到新候选，02 从确认 HEAD 到相同最终状态。二选一，不能叠加。暂不提交清理三件套或日志。
- HOME 新增约21B属未编译估算；旧附 MAP 余420B 不代表本轮新 MAP。Red/Blue/TEST构建空间与实机白色淡出、主角可见、出洞不紫闪均待用户验证，助手不编 ROM、不Commit/Push；详见 `docs/REF349_DARK_CAVE_VIOLET_STAGE2.md`。

## REF-349｜Dark Cave 桔梗侧资源第一批（2026-11-06）
- 当前前置：用户已应用 REF-348 主审计修复。只新增未激活的 Gold 候选资源/离线审计和文档；63图/160Warp/版本REF-348、运行ASM和ROM0均不动。
- 第一批禁止开放Route31、Route46和烟墨侧洞口；必须先完成 Flash-aware `PALETTE_DARK`、Surf 与方向墙/跳崖专项机制及审计。Gold DARK 不能替换成固定 NITE。
- 开发期01/02为**两条互斥的正向补丁**：01针对已经安装主审计修复的工程，02针对已提交 REF-348 的既有源码快照且包含主审计修复；不可叠加。提交后的正式 Git HEAD 未获上传确认，02不能声称以某具体 HEAD 为基线。
- 本轮不构建 ROM、不 Commit/Push。见 `docs/REF349_DARK_CAVE_VIOLET_STAGE1.md`。

## REF-348 静态主审计适配（2026-11-06）
- 上一轮REF-348用户已自行提交；本轮只更改工具、回归测试、文档。游戏ASM、版本、地图与ROM0布局不变。
- 63图／160 Warp最新合同、Gold参考及烧焦塔专项纳入统一主审计；**1709检查全过**。全量Python回归仍27项历史失败，不能写成全量全绿；TEST和本轮构建无新证据。
- 交付增量应以已清理 REF-348 源码为基础，不再叠加之前 CLEAN三件套；助手不执行ROM构建、Git Commit/Push。

## CLEAN REF-348 ROM0｜最新清理状态（2026-11-06，适用于当前工作区）
- 最新输入 `REF-348(1).zip` 是包含未提交修改的真实 Worktree；分支 `常规功能备份`、正式 HEAD `239ff32653c9087da8786532e36c189366ff209e`。仅以此 HEAD 制作累计补丁，不能回退到旧 REF-344 或 REF-337 基线。
- 当前版本 `REF-348` 不变。本次游戏 ASM 不再改动；源功能包括跳崖/阴影保护，以及 REF-349 五组 ROM0 和 REF-350 精灵复位迁移。用户反馈这些路径的指定手机实测通过。
- 最新用户 Red/Blue MAP 的 ROM0 均余 421B；最新 ZIP 自带 Red MAP 证实 421B；Bank `$2A` 余 15,020B，Bank `$01` 余 4B。不能把历史 67B/393B 或预计421B冒充当前状态。TEST 本轮尚无对应验收。
- CLEAN 只同步维护文档与现有离线审计，按模式 A 双提交：运行 ASM 为第一笔；工具/测试/README/TODO/验收文档为第二笔。游戏版号保持 `REF-348`。详细提交范围与未验证边界见 `docs/CLEAN_REF348_ROM0_FINAL_ACCEPTANCE.md`。
- 尚不代表全量 Gold/主迁移综合审计全绿；旧地图数/Warp数断言与部分依赖完整参考根目录的测试仍需后续处理。助手不编译、链接 ROM，也不执行 Git Commit/Push。

## ROM0-RELIEF-350｜REF-348 定版候选（在已验收 REF-349 上的安全增量）
- 用户实机验收 REF-349 的骑车、Fly/Teleport、队伍菜单、TM/HM、训练师音乐、旧档重复操作六项已通过；新上传报告显示 Red ROM0 393B。Blue MAP 据用户反馈与 Red 相同，不重复比对；TEST 未验收。
- 本次仅迁移 `ResetPlayerSpriteData`（含私有清零 helper）到 ROMX `$2A`，HOME 保留 `callab` 入口并恢复原 A=1；Bank `$01` 两个原调用保持原样，因为该 Bank 仅有约4B余量。ROM0 静态预计再省28B，**新 MAP 尚未生成，不得将预计余量421B写成实测**。
- `LoadStartupMusicOption` 会切 SRAM banking mode；`GetItemPrice` 和 `GetTrainerInformation` 会在执行中切 ROM Bank，因此不迁移，避免 ROMX 自切换/Bank 返回隐患。
- 游戏显示版本继续 REF-348；未构建 ROM、未 Commit/Push。只有用户新 MAP、ROM 和实机通过后才能宣称定版。

## ROM0-RELIEF-349｜HOME helper 迁移（REF-348 同版开发候选）
- 基线：用户提供的完整 `REF-348` 源码包（此前跳崖专项修复版）＋ `MAP_20261105_202506.zip`；Red/Blue ROM0 各余67B，ROMX Bank `$2A` 余 `$3c40`（15,424B）。不把10月历史提交包当当前源码。
- 迁移到 Bank `$2A`：`CheckIfInOutsideMap`、`IsBikeRidingAllowed`＋`BikeRidingTilesets`、`PartyMenuInitState`、`GetMachineName`＋TM/HM前缀、`PlayTrainerMusic`＋训练师分类表。函数指令主体与 REF-348 基线逐条比较一致，仅改变 section/bank 与调用入口。
- 依据最新 MAP：迁出原始代码/数据共367B；跨Bank调用点增量与寄存器保护开销约53B；预计净释放314B，ROM0 余量约381B；Bank `$2A` 新增约367B，仍有约15,057B空间。该数字是静态预算，**必须由用户新构建 Red/Blue/TEST MAP 复核**。
- ABI：`Bankswitch` 保留返回标志与 DE，但覆盖 A/BC/HL；`GetMachineName` 调用点显式保存 AF/BC/HL；骑车判断的 Carry 与室外判断的 Z 标志继续作为返回合同；骑车表、TM/HM前缀和训练师表与读取代码同 Bank，并有 `ASSERT BANK(...)`。
- 新增 ROM0 迁移回归测试；同步更新骑车/门房旧审计的源码定位。全量测试修改前后失败/错误名称集合完全相同（基线774项、修改后779项），新增5项均通过。静态测试不等于 RGBDS 汇编/链接或实机验收。**遵守项目规则：助手不编译/链接 ROM、不 Commit/Push**；用户需新构建 Red/Blue/TEST，确认 ROM0≥64B、Bank `$2A` 余量及菜单/骑车/训练师音乐回归。

## CLEAN-REF348｜烧焦塔正式清理三件套（不改跳崖）
- 本次真实输入为用户 `REF-348.patch`，基线干净 HEAD `02a65db8343abb34cae9edbb2d23fe73d9da9578`（`REF-344.zip`）；此 REF-348 工作区还未成为 Git 提交。明确**未应用**最后的“B键跳崖”及“黑影计时”候选补丁。
- 用户要求两项跳崖问题后续单独处理：偶发黑影滞留，以及 B 快跑跳崖后立即按 UP 可回走。本清理仅修过时测试/Gold Surf manifest及交接文档，不触动跳崖或落洞运行指令、游戏版本 `REF-348`、63活动图/160 Warp。
- Gold资源与烧焦塔专项静态检查通过，31个相关测试通过；主 Gold 迁移审计仍包含旧版57/134等过时断言，不能声称全绿。独立审查引用的 Red/Blue 最新 REF-348 MAP 显示 ROM0 只剩59B，低于64B；TEST未验证，禁止把旧MAP当最新空间证据。
- 模式 A：01从**用户当前 REF-348.patch 已打的工作区**到清理状态；02清理最终状态到**仅功能**的工具审计反向隔离；03从干净 REF-344 HEAD 到清理累计全量。01/03互斥；先打02暂隔离提交功能，再 `git apply -R 02_工具审计反向隔离.patch` 恢复工具提交第二笔。附2份中文提交日志；AI不代编ROM、不Commit/Push。
- 细节与未验收边界见 `docs/CLEAN_REF348_BURNED_TOWER_AUDIT.md`。

## REF-348 Gold/RPP 视频节奏修复（不升版）
- 用用户 Gold版.mp4 和 348RPP.mp4 的接近60fps录屏逐帧核对：Gold下落可见每个纵向位移维持2帧，RPP原版约1帧；Gold震动在纵向每2帧换向，RPP原版每帧换向。**方向均为上下**，不是横向；背景往返差约2像素。
- Gold源码 `StepFunction_Skyfall` + `StepFunction_ScreenShake`：落洞16步正弦位移、场景 `earthquake 16` (16个震动对象步) + `step_sleep 16`。本次只用现有 `DelayFrames` 将每个落下/震动步保持2录屏帧，并将后续静止等候映射为32显示帧；不新增震动引擎、不变地图、音效、怪力或版本。
- 这是录屏帧节奏匹配，仍须用户 Red/Blue/TEST ROM/MAP、手机实测与旧存档确认。仅交01音效热修后增量、02干净REF344累计两个互斥补丁；不代编 ROM、不Commit/Push。

## REF-348 Gold 视频音效热修（不升版）
- 基于已打 REF348 编译热修的工作区做增量；提供可选的 REF344干净HEAD累计补丁。两份互斥，不可叠加。
- 只将 PIT 入口/落地的两段 RBY 近似音效换成已存在的 GSC `Sfx_Kinesis`/`Sfx_Strength` 指针，不改 Gold落点、影子、地震或 16+16 帧计时。
- 静态审计/补丁回放不等于 ROM 及手机动态验收。用户本机构建 Red/Blue/TEST + MAP；助手不编译、不 Commit/Push。

## REF-348 编译热修（不升版本）
- 修复新增slot62后漏同步的 Town Map 地标表、浏览索引表及 GSC 音乐表；B1F 裁去31个空白尾图块，GFX断言为65×16。
- 两份互斥正向补丁：01针对已经应用REF-348的工作区，02针对干净REF-344 HEAD `02a65db8`；不能叠加。此热修不改地图/传送/动画机制。
- 用户自行重新构建 Red/Blue/TEST 并提供MAP；不由助手编译/链接ROM、提交或Push。

## REF-348 烧焦塔 B1F 开发期交付规则
- 01增量前置：已应用 REF-347「视频三问题修复」的工作区；02累计从已核实干净 REF-344 HEAD `02a65db8` 出发。两份正向补丁互斥，不叠加。
- 功能：B1F 原版地图、11 PIT→5个仅接收落点、双向楼梯、方向跳崖、怪力石头；复用 RPP 已有电梯 SCY、Strength、Warp 框架。剧情/NPC/道具/遭遇不开放。
- 游戏显示 REF-348。开发阶段仅交两份互斥正向补丁（单ZIP）；不执行 ROM 编译/链接、Commit 或 Push。静态检查不等于用户手机测试。

## REF-347 视频反馈热修｜烧焦塔 1F 门口、地点牌、岩石动画
- 以已应用REF-347汇编热修的用户状态为01增量前置；02累计从干净REF-344 HEAD `02a65db8` 出发。二选一，严禁叠加。游戏版本继续REF-347，不打开B1F/PIT。
- 外部门口 (5,5) 从塔内返回时复用原 `PlayerStepOutFromDoor`，仅对该坐标返回 `D_DOWN`；圆朱西门毯和其他城镇门口不改。入口仍按 Gold (5,6) 朝上进入。
- `map_name_sign.asm` 为稳定ID177补 Burned Tower 独立地名，Town Map/存档资料已存在，不应显示默认 Johto。
- Gold TOWER静态室内贴图错误按CAVE类型，造成RPP `UpdateMovingBgTiles` 定期旋转VRAM tile `$14`；tower tileset 类型改 INDOOR，禁止移动地面岩石，不触动联合洞穴Surf/动画。
- 视频证实三个缺陷，源码已纠正；静态审计和补丁回放不等于新ROM/手机实测。Red/Blue/TEST+MAP、旧档由用户验证；AI不编译/链接ROM、不Commit/Push。

## REF-347｜烧焦塔先开放1F（B1F与落洞仍关闭）
- 基线 REF-346 双补丁已应用工作区，或用户干净 REF-344 HEAD `02a65db8`；两种正向补丁互斥。REF-345/346开发候选不要与累计补丁叠加。
- 仅登记 Gold 烧焦塔 1F ID177/slot61，活动62图/147Warp；城市第五号之后追加门口ordinal5，并注册1F 0/1两个出口。B1F ID178仍无槽，无任何PIT/LADDER source registration；1F原版11 PIT与1 LADDER全部暂时碰撞阻挡。
- 复用原室内精确 BeforeStep/AfterStep/Down-only Carpet 机制，独立Gold TOWER/DAY tileset与360格Gold精确角色；不带NPC、道具、剧情。Red/Blue/TEST+MAP、手机往返/旧档必须用户验证；不由AI编译ROM、Commit或Push。

## REF-346｜烧焦塔两层运行资源候选（仍不可进入）
- 基线干净 Git HEAD `02a65db8`（用户 `REF-344.zip`）。REF-345 为已制作但尚未获用户应用证明的资源阶段；开发期两份正向补丁须分别基于 REF-345 与 REF-344 HEAD，不能叠加。
- 完成： Gold 两张地图专用 96 tile DAY 色板与 runtime Header/Objects、14+6 原版 Warp 槽位、11个 PIT → 5个 B1F 落点、B1F Gold(17,4)原有 Strength 物件全部生成并审计；`REF346_*_candidate.asm` 故意不被 main.asm include。
- 未完成： 下一批实现并实际接入 PIT 动画/即时换层、上下方向墙/跳崖、DAY Tileset/碰撞、圆朱市入口后才登记ID177/178。当前仍61图/144 Warp，游戏REF-344。
- 用户自行进行Red/Blue/TEST ROM/MAP和手机/旧存档验收；AI不编译ROM、不 Commit/Push。

## REF-345｜当前已核实新基线与烧焦塔开发阶段（覆盖历史 REF-344 HEAD 描述）
- 用户最新 `REF-344.zip` 的 `RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt` 证实分支 `常规功能备份` 干净 Git HEAD 为 `02a65db8343abb34cae9edbb2d23fe73d9da9578`，其前一笔功能提交 `4406313d`；旧 `0a676cb4` 是历史基线，不能用于 REF-345。
- 本阶段 Gold Burned Tower 1F/B1F 先冻结资源、PIT/HOP/UP_WALL 与 Warp 语义；**未证明独立 DAY 图块与落洞运行逻辑前不得登记入口/稳定ID/路由**。本批只准备候选素材和工具，维持 61 图 / 144 Warp / 游戏 `REF-344`，不触碰 ROM0。
- 开发阶段依照项目正文只交付一个 ZIP 内两份互斥补丁。由于用户的 ZIP 是干净 HEAD，当前增量与该 HEAD 累计补丁可以同字节，但仍须独立回放；不做清理三件套，不由 AI 编译 ROM / Commit / Push。

## CLEAN-REF344｜用户要求清理三件套，模式A，后续开发独立批次
- 当前可核实正式HEAD：`0a676cb4722728c990ff5340527c7762d66d245d`（`REF-338`，分支`常规功能备份`）；REF-339～344均为HEAD之后未提交功能与工具。清理增量的前置为**已应用REF-344开发候选工作区**，不可将其叫新HEAD。
- 用户确认**B1F怪力基本推石头手机通过**；其余B2F楼梯/Surf/方向墙/旧档、Red/Blue/TEST及新MAP未经确认，须保持待验证。清理不改运行指令、不改变`REF-344`游戏版本；仅修旧ROM0审计13→21字节与维护文档。旧版主综合审计固定57/134导致部分错误，不能宣称全绿。
- 按累计HEAD差异采用模式A：单ZIP固定01_当前REF344到CLEAN、02_最终到仅功能的工具反向隔离、03_HEAD_REF338到CLEAN累计三份patch＋功能与工具两份中文日志。01/03互斥；02仅提交隔离，第一笔后 `git apply -R` 恢复。用户自行Commit/Push，AI不编译链接ROM。
- 后续Burned Tower为**另一个开发批次**，必须与本轮清理补丁分包、按Gold逐层预检；未确认坑洞/PIT等语义前不能对外开放。

## CLEAN-REF338｜正式清理的本轮适用规则
- 本轮最近正式 Git HEAD：分支 `常规功能备份`，`3345afba3ff541e04a73bbf56c8d688786842910`（REF-337）。用户当前已应用 REF-338 烟墨市中心及六处 Gold 边框修复的工作区为清理增量前置状态，不能把当前工作区当作新 HEAD。
- 与正式 HEAD 相比同时存在游戏 ASM/地图资源和离线 `tools/` 审计改动，遵循项目正文模式A：单 ZIP 三份补丁（01 当前 REF-338→CLEAN、02 CLEAN→仅功能、03 REF-337 HEAD→CLEAN）和双中文日志。01/03互斥；02只用于双提交隔离，第一笔提交后用 `git apply -R` 还原。
- 第一笔为烟墨市中心及六处边框运行时变化，游戏版本 `REF-337 → REF-338`；第二笔为离线测试、审计、文档以及联合洞穴注释精确化。清理增量不改变游戏运行功能和 `REF-338` 标签。
- 实机、旧档、Red/Blue/TEST 的构建与 MAP 尚未形成本轮完整证据；ROM0≥64B仍须用户检查。本轮助手不编译/链接 ROM、不 Commit/Push。

## REF-338 同版海岸边框修复（本轮优先）
- 基线：已应用 REF-338 烟墨市中心的用户工作区；正式 HEAD 仍为 `3345afba3ff541e04a73bbf56c8d688786842910` REF-337。单 ZIP 只包含两份互斥正向补丁：①当前 REF-338 → 边框热修；②正式 HEAD REF-337 → 带边框热修的累计 REF-338。不可叠加。
- 只修 Gold 原版可证实的6处户外对象边框（5处海水、1处岩石）及工具/审计/文档；不改变游戏版本号 `REF-338`、地图数量57、Warp134、旧中心/Surf、ROM0 或原地图块。
- 不由 AI 编译或链接 ROM，不 Git Commit/Push；RGBDS Red/Blue/TEST MAP 容量和截图位置的手机动态显示需用户验收。

## REF-338｜烟墨市中心测试阶段交付（本条优先于以下历史清理记录）
- 基线为用户提交后的最新干净 HEAD `3345afba3ff541e04a73bbf56c8d688786842910`（REF-337），不是旧的 REF-332/337 未提交工程。开发 ZIP 严格只有两份互斥正向补丁：①该 HEAD / REF-337 → REF-338 增量；②同一正式 HEAD → REF-338 全量。由于用户工作区干净，两份补丁文本可以相同，但以分别独立回放核验为准；两者不可叠加。
- 仅新增 Blackthorn City Gold 中心 ID85：56→57活动地图、131→134 Warp、游戏标签 `REF-338`。不改原9家中心、Gold 室外路线和已有 Fly 列表。静态源审计、负向故障注入不能代替 Red/Blue/TEST 实际 ROM、MAP 与手机验收。
- 严守 ROM0≥64B；不由 AI 编译/链接 ROM，不进行 Git Commit/Push，用户未提出本轮正式清理，故不生成提交日志或工具反向隔离补丁。

## CLEAN-5.62.337｜用户当前 REF-337 工作区正式收口
- 本轮用户上传 `REF-337.patch`：分支 `常规功能备份`，明确 RPP-BASE `19c349b218ec51baf761796fa57b278c2923314e`。经独立回放及3200文件 SHA-256 比对，与交付的 REF-337 候选内容相同；不可把未提交 REF-337 冒充新的 Git HEAD。
- 项目当前56张活动地图、131条 Warp、九家中心，用户已确认圆朱市黑屏和卡吉镇右毯两项修复正常。清理只更新离线工具、测试及维护文档，游戏 ASM、地图资源、Warp/ID、治疗及版本 `REF-337` 均不变。
- HEAD→最终状态既有游戏运行变化又有独立工具／审计变化，执行**模式 A 双提交清理三件套**：01当前 REF-337→CLEAN 增量，02最终→仅功能的工具反向隔离，03正式 HEAD→CLEAN 累计全量，附中文功能／工具提交日志。01与03互斥；02只作双提交隔离并在第一笔后用 `git apply -R` 恢复。
- 本轮 Johto 全套 unittest 635 ran／112 skip／0 fail（运行正确模块路径时）；带 Gold 重型全套因时间限制未完成，主 Gold 迁移审计已通过。未由助手编译或 Commit／Push；三版新 MAP、ROM0≥64B 和旧档兼容仍待用户实证。具体详见 `docs/CLEAN_REF337_ACCEPTANCE_AND_HANDOFF.md`。

## REF-332 提交前等价死代码清理

- 用户原始 `REF-332(1).patch` 已验证与 DEV-339 完成源码逐字节一致，原 CLEAN 三件套的4处差异仅是最终文档。
- 旧 Kanto `AnimateHealingMachine` 中 `callab JohtoRecordSuccessfulCenterHeal335` 现属冗余，正常 Johto 成功写入发生在 `AnimateHealingMachineRegional337` 的 `.johto` 尾部。移除旧调用及无调用者函数；同步调整 334/335/337审计与负向测试，不扩大运行特性。删除工具 `if False` 分支。ROM与实机需因 ASM 变动重新验证。

## CLEAN-5.62.332｜Town Map / Fly / 首座 Gold Pokémon Center 收口（2026-11-03）

- 用户确认 `Pokémon → Fly` 的 START 定位最近治疗地点**已实机通过**；此前用户报告室内地毯及卡顿在 REF-330 已正常。此清理不重复修改已验收 ASM，`REF-332` 不升版。
- 当前已确认 Git 分支 `常规功能备份`，未提交工作树累计基线 HEAD `300e0a4c4afece275db40a09558b5810d7deb8f4`；活动地图 **48**、Warp **107**，稳定中心 ID123/slot47。Gold 主审计1518/1518；Python 五组727通过49跳过0失败，统一整批 pytest 超时不算成功。
- 正式收口为**模式 A**：①已应用 DEV-339 工作树→清理最终状态；②完整最终状态用于**反向隔离**第二笔工具/文档的补丁；③干净上述 HEAD→完整最终状态。①③互斥。两笔中文提交日志分别记录游戏功能与工具审计。用户自行 Commit/Push，本助手不在用户仓库提交或构建 ROM。
- 随包 Red REF-332 MAP 显示 ROM0 **97B**，但 Blue/TEST 同版本 MAP 未核验，不能写成三版通过。更多验收边界与下一阶段见 `docs/CLEAN_REF332_ACCEPTANCE_AND_HANDOFF.md`；以下历史条款保留供溯源。

## DEV-339｜REF-332 当前阶段工具登记修复

- 新增的 `CherrygrovePokecenter1F` 是第48张活动地图，稳定 ID123、活动槽47；总 Warp 107。工具/测试应与实际源码一致且保留顺序与故障注入，不得退回47图/104 Warp。
- 只修离线工具与测试，当前游戏版本保持 `REF-332`，既有 Fly/中心/门房运行时逻辑不改。Gold 参考静态审计1518/1518通过，五组Python回归727通过、49跳过、0失败；统一命令整批执行超时，独立分组证据见 `docs/DEV339_REF332_REGISTRY_REGRESSION.md`。
- 开发期两份互斥正向补丁，分别基于用户 REF-332 工作区及 HEAD `300e0a4c4afece275db40a09558b5810d7deb8f4`。ROM/实机仍需用户验收，AI不编译、不提交或Push。

## DEV-338｜用户 REF331.mp4 证实 Fly START 入口错位（REF-332）

- 视频使用的是 Pokémon→Fly 地图，不是普通道具 Town Map；旧 Fly START 根据 `wCurLocalMapID` 定位玩家当前城市，故在道路上无响应，飞去 Mahogany 则跳到 Mahogany。DEV-334～337 仅修改普通 Town Map START 与护士记录，没有移植 Kanto Fly START 的真实上次治疗语义。
- 本轮只修城都 Fly 的 `.startShortcut`：有效保存治疗点 CherrygrovePokecenter1F ID123 → Fly 表 Cherrygrove City；仍需活动/已到访双门禁；无有效治疗点、不可飞地点或映射异常时保持光标与左右轴不变。保留 Kanto Fly、普通 Town Map、护士、地毯与室内卡顿基线。视频未证明普通 Town Map 存在同一错误。
- 用户确认此前室内地毯和卡顿已在 REF-330 正常；DEV-337 三处室内早退只是无 profiler 证明的分派缩短，不得作为本轮已解决问题。
- 测试阶段两份互斥正向补丁：①已用 DEV-337/REF-331 的源码 → REF-332 增量；②干净 HEAD `300e0a4c4afece275db40a09558b5810d7deb8f4` → REF-332 累计。不能叠加。AI 不编译/链接 ROM、不 Commit/Push。Red/Blue/TEST 必须用户本机新 MAP 检查 ROM0≥64B 与 Fly ROMX Bank。

## DEV-337｜Gold 治疗机器、START 恢复点及室内移动分流（REF-331）

- 针对 REF-330 实机反馈的 Gold 机器精灵球错位：Gold 原版 `gfx/overworld/heal_machine.png`（8×16 / 两图块）和 Gold 的8个 OAM 坐标独立接入城都 `Cherrygrove City`（稳定 ID123）护士 Yes 路径；不修改 Bank $01 原 Kanto 三图块动画，新增入口放浮动 ROMX，ROM0 不加逻辑。
- 为了避免治疗完成后记录写入悄然跳过，Johto 成功治疗动画完成、恢复 sprite 状态后直接写 `wJohtoLastHealLocalID=123` 和 `wJohtoLastHealMagic=$A6`；入口先严格检查 Johto $FC + ID123。旧版 Kanto 恢复点及 Fly 地图的真实解锁条件不变。对其他地图继续调用 Kanto 原治疗动画。
- 室内每步卡顿为尚未动态确诊的性能问题。本轮以安全方式缩短 ID123 的户外门禁、角色碰撞及封闭边界分派路径，保留 10×8 墙界及 DOWN-only 双门毯。静态审计不能证明卡顿已经消失；若实机仍顿，下一步要做逐帧 profiler/VBlank 与区分步进路径，禁止继续猜测。
- DEV-337 测试期只交单 ZIP 两份**互斥**补丁：①已应用 DEV-336/REF-330→REF-331 增量；②已验证干净 HEAD `300e0a4c4afece275db40a09558b5810d7deb8f4`→REF-331 累计。严禁叠加；不编译、链接 ROM，也不 Git Commit/Push。Red/Blue/TEST MAP 的 ROM0≥64 B 和 ROMX bank 真正余量必须由用户新构建确认。

## DEV-336｜Cherrygrove Center 设备故障修复（REF-330）

- 用户确认 Gold 风格已显示，但护士隔柜台 A 无反应、室内移动卡顿、门毯可走出黑白地图并重启、左右换毯误触发出口。以实际运行链复核并处理：JOHTO_POKECENTER tileset 的 counter-tile 位置登记 $15；新增 WarpTileIDPointers 的 ID37 项且保持 $FF collision-only；正常出门只允许 (3/4,7) 朝 DOWN 撞边界，左右换毯不 Warp；封闭 10×8 玩家格的四边，禁止继续走到未知 tile array。
- Gold + Kanto 护士 sprite 均 (3,1)，不要误改站位。Gold 已验证图块/地图布局原样保留。重用已稳定的 JohtoGate 的方向/碰撞/有限室内机制，不改关东。
- 从室外进入 Gold 中心可能直接落在门毯上：复用 EnterMap 已有的 `UpdateSeafoamEntranceSource` ROMX 回调，仅 Johto Center 重新装备站立 Warp 位；不得消耗 ROM0 新入口，不破坏 Kanto Seafoam 记录。相应源码见 `docs/DEV336_CHERRYGROVE_GOLD_CENTER_DEVICE_FIX.md`。
- 本次静态检查不可当成 ROM 与实机正常。未自行编译/链接 ROM，不 Commit/Push；版本 REF-330。开发期单 ZIP 两份互斥正向补丁：①用户 REF-329（已用 DEV-335）→ REF-330 增量；②原 HEAD 300e0a4c... → REF-330 累计；严禁叠加。ROM0≥64 B 与 Red/Blue/TEST 最新 MAP 仍须用户本机验收。

## DEV-335｜Cherrygrove Pokémon Center Gold 外观与治疗后 START 修复（REF-329）

- 基于用户重新上传并核对的 REF-328.zip 和 REF-312 Gold/NPC-243 参考，回应实机报告的两项问题。保留48张地图、107条 Warp、稳定 ID123/活动槽47；采用 NPC-243 Gold 5×4 专用 tileset，且所有像素/碰撞角色通过重映射与参考等价，未修改 Kanto 原版中心模板。
- 护士 Yes 完成治疗机器动画后登记 Johto magic+stable ID；No 不登记；Kanto wLastBlackoutMap 与 Johto 记录隔离。Town Map START 用有效记录定位 Cherrygrove City，无记录返回当前地标；Teleport/战败依旧不开放。
- 游戏内版本 REF-329。开发期交付单 ZIP 两份互斥正向补丁：①已应用 REF-328 当前源码→REF-329 增量；②经 `current_worktree.patch` 反向重建的原 HEAD `300e0a4c...` → REF-329 全量。二选一，不能叠加；正式清理待用户确认。AI 不编译 ROM、不 Commit/Push，实机与Red/Blue/TEST新MAP待验收，ROM0≥64B。

## DEV-334｜首座 Pokémon Center 开发候选交付规则（REF-328）

- 用户批准先在 `Cherrygrove City` 示范，沿用门房共享地图Header/Warp/入口验证思路，不给每个中心单独重写引擎。原有47张地图及104条Warp登记按顺序保留，新中心仅末尾加槽47与3条Warp；仅开放护士治疗和普通Town Map的最近治疗地点，不开放Teleport/战败/PC存取或新增其它城镇中心。
- 测试阶段单ZIP两份互斥正向补丁：①已应用DEV-333/REF-327→DEV-334增量；②干净REF-325 HEAD `300e0a4c4afece275db40a09558b5810d7deb8f4`→DEV-334累计。二选一，严禁叠加；不生成反向隔离与正式Git日志。
- AI不编译/链接ROM，不执行Git Commit/Push。版本`REF-328`；最新ROM0≥64B、Red/Blue/TEST ROMX BANK实际余量和手机实机验证必须以用户新构建与反馈为准。仅源码审计通过不能宣称新中心已正常游戏。

## DEV-333｜Town Map游戏功能开发阶段规则（REF-327）

- 此轮从已应用DEV-332/REF-326出发，只移植已能用真实数据证明的Kanto Town Map快捷功能。Kanto现有操作、Johto Fly活动/到访双门禁、Nest Kanto-only（无Johto野生数据）为不可破坏边界。
- 游戏内版本文字改为等长`REF-327`；源码级审计和负向用例随功能修改。测试阶段单ZIP两份互斥正向补丁：①DEV-332已应用→DEV-333增量；②干净HEAD `300e0a4c4afece275db40a09558b5810d7deb8f4`→DEV-333累计。不可叠加。
- AI不编译/链接ROM，不做Git Commit/Push。实机验收只使用游戏实际的英文地名，不做汉化；用户提供的Blue REF-326 Bank `$17` 29B余量不能作为REF-327空间凭证，仍需Red/Blue/TEST的最新MAP且ROM0≥64B。

## CLEAN-5.62.325｜DEV-329 用户实机验收后的正式清理（2026-11-02）

- **状态**：用户确认门房问题已修复，明确要求复审工作区并执行清理三件套。当前基线为分支 `常规功能备份` 原已提交 HEAD `a167b2ad2bc8b12d3cb777c7120c008f7fdf8a5b`，完整未提交工作区为 DEV-329 / `REF-5.62.325` / 47 活动地图。本轮只是文档和 TODO 收尾，不修改 ASM、地图、Warp、配色或游戏版本。
- **复验**：带 Gold 来源的综合审计 1438/1438 通过；47图三表 ASSERT 均通过；专项 pytest 57通过。全仓库本轮复跑出现超时，**并非本轮全仓库全绿证据**；缺少 RGBDS、新 MAP，ROM0>=64B 尚待用户本机验证。复验及剩余证据见 `docs/CLEAN_REF325_VALIDATION.md`。
- **模式 A 清理三件套**：单 ZIP 附 `01_清理增量.patch`（已应用 DEV-329 的真实工作区→最终文档状态）、`02_工具审计反向隔离.patch`（完整最终状态→暂仅功能）、`03_HEAD累计全量.patch`（上述干净 HEAD→完整最终状态），另附2份中文提交日志。①③互斥，不可叠加；②仅在双提交时使用，第二笔前 `git apply -R` 恢复。第一笔游戏功能／版本，第二笔工具审计／维护文档／下阶段 TODO；AI 不替用户 Commit、Push 或编译 ROM。
- **下阶段**：仅调研城都 **Town Map 城镇地图菜单**（普通浏览/Fly/图鉴栖息地）与关都原有 Town Map 的功能差异，见 `docs/TODO_JOHTO_KANTO_MAP_FUNCTION_PARITY.md`；不因此提前开发城都野外剧情、NPC 或山洞内部。

## DEV-329｜29/46号道路门房入口与外部门毯横向换道修复（REF-5.62.325，测试阶段）

- **用户反馈范围**：DEV-328 南下通路的显示已能看到，但 Route46 两格外部门毯只能从上向下踩入，左右换位有空气墙；从 Route29 南侧入口朝上进入 ID74 门房也被空气墙挡住。两项均按 Gold 原版坐标与碰撞角色处理，不要求用户改变操作。
- **功能修正**：Route46 `(7,33)` 朝 RIGHT 与 `(8,33)` 朝 LEFT 的 BeforeStep 精确放行；AfterStep 对应目标格返回 `E=3`，仅表示两格换道，不得被 `CollisionExit` 当作 `E=1` 向下 Warp。Route29 `(27,2)` 朝 UP 进入 Gold `DOOR` `(27,1)`，AfterStep 返回 `E=2` 触发 STEP_ON；原有 Gate ID74 四个内部门口/门毯阈值与七条 Warp 目标不重排。
- **强制审计修正**：垂直门房审计必须核对具体 BeforeStep/AfterStep 表项和 `home/overworld.asm` 的真实调用链（CollisionCheckOnLand、CheckWarpsNoCollision、CheckWarpsCollision、ExtraWarpCheck、PlayerStepOutFromDoor），不能只检查 helper 存在。Gold 门房行为审计与 Warp 到达审计纳入主迁移审计；ID74 计入13座活动门房、38个登记门毯和104条总 Warp 路由。
- **跳崖核对**：Gold Field Moves 对 Route45 的83个 HOP 格生成88个安全方向，对 Route46 的19个 HOP 格生成20个安全方向；坐标表与 Gold 完全一致，并检查 `JohtoSouthHopLandingGuard` 分别分派 Route45/46 对应表。此为源码/Gold 静态覆盖，不冒充逐个实机跳崖验收。
- **范围**：活动地图仍47张；不新增地图、不修改 `.blk`、门房室内布局、冰之通路内部、剧情、NPC、训练师或道具。
- **交付**：测试阶段只交两份互斥正向补丁：DEV-328 已应用工作区→DEV-329 增量；已确认原始 HEAD→DEV-329 累计全量。不可叠加；不制作反向隔离、正式提交日志或三件套；AI 不编译/链接 ROM、不 Commit/Push。
- **设备验收**：用户需重新编译 Red/Blue/TEST 并检查最新 MAP 的 ROM0≥64B及相关 ROMX 余量；测试 Route46 两格外部门毯横移、Route29 向上进门、ID74 向上/向下出门。关闭穿墙金手指后测试真实碰撞。

## DEV-328｜烟墨市南下至29号道路门房：测试阶段接入（REF-5.62.324）

- **用户确认** DEV-327 修复画面在手机上正常。本轮接入 **Route45（ID72/slot44）、Route46（ID73/slot45）和29/46号道路门房（ID74/slot46）**；活动地图由44张提升至47张。
- **通路** 烟墨市 SOUTH ↔ Route45 NORTH、Route45 WEST ↔ Route46 EAST 为原版可走连接；Route46↔Route29 的南北邻接是 Gold 原版**画面预览**，实际通行必须通过 ID74 门房四格地毯和 Route29 的单个门口。保留两端实体越界阻挡。
- **防树墙** 29号道路 Header 补上 Route46 南侧预览条带，Route46 Header 补上 Route29 北部预览；采用参考工程和 Gold 原版 `.blk`，不通过修改 Gold 本来就有的树林边框来掩盖空白连接。
- **门房验收** 独立检查 Warp 双向顺序、两格入口、骑车许可、进入方向的音乐及 Gate 配色；ROM0 骑车判断压成等长 `$f4` 掩码，仅涵盖本阶段已审查的 ID64..67/72..74，强制 ID75 保持未激活，后续使用 ID75 前必须重新审查骑车逻辑。
- **范围排除** 冰之通路洞内和其入口、烟墨市内部房屋、城都剧情、训练家、道具暂不接入；不能把空缺剧情误判为未接入野外地图。
- **交付** 本轮仍是开发测试阶段；以已应用 DEV-327 的未提交工作区制作 **本轮正向增量**，或以干净 HEAD `a167b2ad2bc8b12d3cb777c7120c008f7fdf8a5b` 制作 **累计正向全量**；二选一，禁止叠加。不生成反向隔离或 Git 日志，AI 不替用户编译/Commit/Push。
- **静态验收** 本轮带 Gold 源码主审计 1430/1430 通过、2100 个 ASM 文件局部符号预检通过，47 张地图三表长度匹配；测试仓库 80 文件分6组全部运行完毕，498 passed、165 skipped、96 subtests passed、0 failed。跳过不是通过；这些结果不是链接 ROM 与手机行为证明。
- **必须在用户本机验收** 新编译 Red/Blue/TEST ROM 并核实最新 MAP：ROM0 至少64B且相关 ROMX Bank 有空间。重点走烟墨市→45路→46路门房→29路和反向；Route29 北侧不能有错误默认树墙，46路底部不能通过地图边缘直接越界进29路。建议测试时关闭穿墙金手指，以免掩盖碰撞错误。

## DEV-327｜设备发现地图视觉差异，仍为扩地图测试阶段

- 本轮只修 Route44/Mahogany 屋顶换图色变、Route44/Blackthorn Gold `$71` 非树木边框。游戏版本 REF-323，总活动地图 44；其它地图及剧情不接入。
- 将 Gold border ID 和跨地图 roof palette 分派接入无 Gold 也执行的统一强制审计，并保留 Gold 原始属性对比、负向故障注入。不得把地图 `.blk` 相同当成设备画面正确。
- 以 DEV-326 已应用工作区为增量基线；正式 Git HEAD a167b2ad 为累计基线，测试期只出两份互斥正向补丁，不做编译、Git Commit 或 Push。

## DEV-326｜仍为地图扩展测试阶段

- 新增仅 Blackthorn City 室外，不做冰道洞内、建筑、野外剧情，仍交两份互斥正向补丁。
- 上一版 DEV-325 工作区增量为本轮增量基线，HEAD 累计基线仍为 a167b2ad；不 AI 编译 ROM、Commit 或 Push。
- 防树墙历史视觉检查在 Gold 参考可用时纳入综合审计；无 Gold 时不应宣称原版逐字节视觉全覆盖。

## DEV-325｜Route44 显示预览修复，仍在扩地图测试期

- 已收到 Gold 正确岩壁与当前默认树墙的设备对照。新增下一张地图前，已活动地图的**封闭边缘也需要检查显示预览**，不能仅以 Gold .blk 相同、已登记连接双向、移动守卫封闭判断画面正确。
- 从 DEV-324 测试工作区出发只交正向增量与 Git HEAD 累计全量两份互斥补丁；不编译 ROM、不替用户 Commit/Push，不进行剧情开发。

## DEV-324｜仍处于扩地图测试阶段

- 用户明确当前只扩地图及通行；野外无剧情是设计范围，不应当误报为 TODO 剧情。
- 当前已有 REF-319 工作区补丁+DEV-323 双正向补丁的工作状态；本轮 DEV-324 只交增量与 HEAD 累计两种互斥正向补丁。不得生成反向隔离或正式 Git 提交日志。
- 仅游戏代码变化才把 REF-319 的游戏版本升级为 REF-320，开发编号仍是 DEV-324。
- 本轮不由 AI 编译 ROM、提交 Git、Push；最新 Red/Blue MAP、手机走图仍待用户。

## DEV-323｜当前用户工作区处于开发测试阶段（2026-11-02）

- 当前唯一确认的未提交工作区来源是用户新上传的 `REF-319.patch`，其 RPP-BASE 为 `a167b2ad2bc8b12d3cb777c7120c008f7fdf8a5b`。已与原 `REF-319.zip` 成功正向回放并反向校验；导出是 `REF-319`，**不是**先前助手另做的 REF-320 正式清理状态。
- 用户明确纠正：**现在仍是测试阶段**。本阶段只交一个 ZIP，含两份互斥的正向 `.patch`：①本轮真实 `REF-319.patch` 工作区 → DEV-323；②原始干净 HEAD `a167b2ad...` → DEV-323 累计全量。不可叠加，不附反向隔离补丁或 Git 提交日志，也不要求用户现在做正式双提交。
- DEV-323 本轮只改工具、测试与维护说明（删除误导性 ZIP 覆盖说明），不修改现有 ASM、地图资源、版本标签 `REF-319@`。先前 REF-320/模式 A 三补丁说明为当时的**误用交付方案**，不得盖过本条用户实际测试阶段意图。
- 如下一步功能通过设备验收、用户明确要求清理准备提交，才另按该阶段的规则生成正式清理补丁与中文日志；AI 不擅自编译 ROM、Commit、Push。

## CLEAN-5.62.319｜Route43—Lake of Rage 正式清理基线（2026-11-02）

- **准确 Git 基线**：用户 REF-317 导出记录确认分支 `常规功能备份`，最近正式 HEAD 为 `c4890820e06b5bb361ab663f40680117c59c2e70`，源码为包含未提交工作区的导出；已用导出的 `current_worktree.patch` 从该基线正向重建 REF-317，逐文件 SHA-256 与用户 Worktree 一致。REF-318/319 继续建立在该未提交链上，不能把文件名或游戏版本当作新 HEAD。
- **用户验收范围**：用户先确认 REF-317 ID66 门毯修复正常，随后查看 REF-319 愤怒之湖/跳崖并反馈“没什么问题”。该反馈覆盖本轮实际走到的门房、湖区和跳崖，不扩大为 Red/Blue 两版全部剧情、所有旧存档或最新 MAP 容量均已逐项验收。
- **最终游戏状态**：正式版本 `REF-5.62.319` / 游戏内 `REF-319`。活动地图 42 张；Route43/ID65/ID66/LakeOfRage 室外通行、Gold 连接预览、方向性门毯、Lake Surf/Cut/跳崖和 ID68 精确陆地 role-grid 正式保留。Lake 房屋、红色暴鲤龙、渡及剧情事件继续未实现，不以占位事件冒充完成。
- **本轮相关清理验证**：Lake 32/32、Route43 return 28/28、ID66 46/46、历史接缝 37/37、地点名 132、门房音乐/骑车 508、Field Moves 42 图/4732 WATER/16 Cut/190 HOP、Surf 42 图/20 水图且 Lake 300/300、活动表 ASSERT 3 项、本轮相关 ASM 10 文件；相关 pytest `137 passed, 5 subtests passed, 0 failed`。按用户明确要求未重跑与本次工作区无关的全项目老地图回归。
- **模式 A 双提交**：累计差异同时包含游戏运行代码/地图资源与独立工具审计/负向测试，因此正式 ZIP 固定为 3 份补丁 + 2 份中文日志。第一笔提交游戏功能、地图资源、版本；第二笔提交 `tools/`、测试、合同及维护文档。
- **三件套应用顺序**：①已应用 REF-319 开发候选的当前工作区只应用“清理增量”；②从上述 `c4890820...` 干净 HEAD 恢复时只应用“基线累计全量”，①②互斥；③完整最终状态应用“工具/审计反向隔离”后先提交功能，再 `git apply -R` 同一隔离补丁恢复工具/文档，按第二份日志提交工具审计。AI 不执行 Commit/Push。
- **容量边界**：REF-317 导出曾自动生成匹配 MAP，但本轮未收到 REF-319 最新 MAP；项目禁止 AI 自行编译/链接，因此不把静态“未新增 ROM0 运行指令”冒充最终 ROM0 容量结论。

- DEV-314 / REF-5.62.312：以用户上传 REF-311 为基线，完成 39 张活动地图测试合同、86 条 Warp 顺序合同与共享纵向门房 ASM。保留 ID65 南向双向门、Route43/ID66/LakeOfRage 关闭；不编译/链接/Commit/Push。
## REF-5.62.310 / DEV-312｜未来门房接入准备与版本规则

- 用户反馈：此前六座门房已全部完成；此前要求复测的门房也已实测，未发现问题。既有门房视为稳定基线，不再反复要求同一组测试。
- 新增 Gold Route43 两座未来门房候选 ID65/66 的可复用 profile/审计。它们共享 NorthSouthGate 5×4 几何和 JOHTO_GATE/Gate_Coll 通用碰撞路径；ID65 Officer 与 ID66 Rocket 事件链分开。
- 候选保持 fail-closed：ID65/66/67/69 活动槽仍无效，活动地图数仍 38；不打开 Route43、Route44 或新 Warp。
- DEV-311 没有改 ROM 版本是按工具-only 交付规则有意保留 REF-310，不是漏改。DEV-312 仍为 tools/tests/docs-only，包编号 DEV-312、游戏内版本 REF-310；首次修改并激活新门房运行代码时才升 REF-311。
- AI 不编译 ROM、不 Commit/Push；开发包增量以 DEV-311 为前置，累计全量以确认 HEAD c4890820e06b5bb361ab663f40680117c59c2e70 为基线，互斥不可叠加。

## REF-5.62.310 / DEV-310｜十座活动门房 Gold 配色核对与公园门房修正

- 已收到用户 REF-309 Red/Blue MAP；ROM0 均剩69B（>=64B），Bank `$4E` 均余162B；旧 REF-306 Red MAP Bank `$4E` 余143B，DEV-309 19B 节省已获 MAP 对照印证。REF-310 尚无新 MAP，不能将 REF-309 容量当作新构建验收。
- 用户实测圆朱东西、公园南东四座门房：地毯行走/换道正常、公园门房禁骑正常；公园柜台配色与普通门房不同。Gold 96 tiles 与 RGB 数据对照确认 `JOHTO_PARK_GATE` 的 GREEN/BROWN 当前错用通用 INDOOR 颜色；只更换两个 palette-set 索引，复用已存在 Gold 专用 RGB，保留十座门房布局、禁骑、碰撞、Warp、NPC、Kanto 不变。
- 版本 `REF-5.62.310`／游戏内 `REF-310`（普通/TEST 同一标签）；开发补丁增量基于已应用 DEV-309，累计全量基于原始 REF-306 HEAD `c4890820e06b5bb361ab663f40680117c59c2e70`，互斥不可叠加；本轮不生成提交记录、AI 不编译链接 ROM、不 Commit/Push。详细对照见 `docs/JOHTO_GATEHOUSE_PALETTE_310.md`。

## REF-5.62.309 / DEV-309｜当前开发补丁基线与边界

- 当前上传可核实的干净 Git 导出 HEAD 仍为 `c4890820e06b5bb361ab663f40680117c59c2e70` / REF-306；DEV-307、308 未有已提交证明。DEV-309 增量以已应用 DEV-308 为前置，累计全量从该原始 REF-306 HEAD 对应源码起，二者互斥；尚属开发阶段，不生成 Git 日志。
- 五张 10×8 Gold role-grid 分派共用尺寸尾段，公园南 8×8 保留，东门房实走专用 mature mask 保留。游戏内 `REF-309`；Bank `$4E` 静态指令长度省 19B，不代替 Red/Blue/TEST 新 MAP。AI 不编译 ROM，不执行 Commit/Push。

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

## FIX-5.62.295｜活动水地图必须核对下水／移动／上岸三个执行入口

- Gold水格角色表和Surf覆盖计数通过，不足以证明运行可用。综合审计必须枚举活动水地图，验证`IsSurfTile`、`IsNextTileShoreOrWater`、`JohtoOverworldSurfDecision`内的地图ID/图块集分派，以及水到陆地的安全岸边处理，故障注入缺一即FAIL；不得把静态通过称为设备验收。

## MAP-5.62.294｜新接入地图须先经运行入口与来源双层审计

- 在已检验的 MAP-293 Gold 资源基础上，接入 Route37 与 EcruteakCity 运行 Header、双向 NORTH/SOUTH 邻图镜像、稳定 ID/28 活动槽、ROMX $51 同 Bank 脚本、陆地空间角色、边界分派、音乐／Town Map／地点名。保留 Route38 和圆朱西门房为尚未开放的来源候选。
- 新增 `tools/johto_corridor_runtime_gate_294.py` 并挂入综合审计，针对连接源偏移、显示宽度、碰撞实际分派、同 Bank 脚本和封闭入口设负向检查，不以资料来源检查替代真实运行层验证。
- 项目版本 `MAP-5.62.294`、`TEST-231`。此处为待链接与设备确认的运行候选；缺少用户最新 MAP，不证明 ROM0 剩余 ≥64B 或新 Bank 实际可以链接，也不声称手机验收。

## MAP-5.62.293｜候选地图与正式激活分离（游戏版本仍 FIX-5.62.290）

- 地图阶段前缀使用`MAP`，仅修故障用`FIX`，纯工具用`TOOL`，正式清理用`CLEAN`。本批MAP-293是**原始源/碰撞对照预备**，尚未修改游戏代码，故游戏显示版本仍FIX-5.62.290；真实运行接入后再按项目规则升级显示版本。
- 四张Gold/NPC候选均附原图SHA-256、源身份及差异记录，不允许以`source-gate PASS`冒充运行Warp/Bank/碰撞/音乐/屏幕实测通过。必须先完成ID21/22共用基线，再接ID23/24西线。无所需参考立即向用户索取。

## FIX-5.62.290｜CLEAN 模式A交付与防回归准入（2026-10-31）

- **唯一准确输入**：用户最新 `FIX-5.62.290.patch`，分支 `常规功能备份`，导出标示 `.282` HEAD `2b171bcdcfa8a08570d19af136f9ee6d02f5cb0b`。上传实际工作区已经包含 `TOOL-291` / `TOOL-292`，不可重复叠加；对照窗口候选有3个ASM文件14处 `jr→jp` 修正，以用户字节为准保护。
- **用户确认**：Route35→Route36北接缝残树在 `.290` 已消失、目前走过的地图未见其余异常。此反馈只证明描述的实机范围；没有新的 `.290` Red/Blue MAP，不能宣称ROM0当前还有84B或最新已完成链接容量审计。
- **模式 A**：从已确认的 `.282` HEAD 至 `.290` 有游戏运行文件及独立审计/文档两类累计差异。单ZIP固定3份Git补丁（①从用户 `.290` 真实工作区到本轮清理的纯文档增量，②完整最终状态→暂时隔离全部工具/审计/维护文档的反向隔离，③从 `.282` HEAD到最终状态的累计全量）和两份对应真实差异的中文Git提交日志；①与③互斥，②仅在做两笔提交期间使用。先用②暂退工具及文档提交功能，再 `git apply -R ②` 恢复并提交工具。AI不操作用户Git。
- **长期强制审计**：参考 `RPP_DEVELOPMENT_PITFALLS.md` 首章和 `docs/JOHTO_SEAM_RISK_COVERAGE_292.md`；从实际活动连接表审查四方向连接。新增未审查连接、新增窄接宽/矮接高却无显示条带合同、与Gold源偏移/WRAM容量不一致必须 `FAIL`，而非自动修复。每个新增地图也必须强审真实Bank、边界、碰撞分派、Warp目标、草丛/OAM、音乐/骑车及合法出入口。
- **保留状态**：游戏正式 `FIX-5.62.290`、测试 `TEST-231`，26张活动图；37号路和公园剧情未因清理开放；Gold原始资源、14处用户 `jp`、未开放入口不得改变。`FIX-5.62.290.patch` 的补丁应用范围是 `.282 HEAD→当前Worktree`，不能与累计全量叠加。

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

## FIX-5.62.288｜公园三类缺失运行合同必须纳入扩图闸门

- 新地图必须同时被 ROM0 现有 `JohtoPilotIsClosedOutdoorEdge` ROMX分派、`JohtoSouthIsKnownClosedEdge`、`JohtoOverworldSouthLandDecision` 及真实`ExtraWarpCheck`/registered warp覆盖，缺任何一项强制失败；不能仅检查Gold原图与Warp表。
- 门房碰撞以成熟阻挡掩码比对，允许合法两行门毯通行；长草必须检验玩家/NPC OAM遮挡（含Park4种长草图块）、骑车须共用相同地形/边界规则。
- 保留项目不自行编译ROM及MAP≥64B安全门槛，详见 `docs/JOHTO_PARK_288_RUNTIME_REGRESSION.md`。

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

## FIX-5.62.282｜CLEAN｜正式验收收口（2026-10-31）

- 用户上传 `FIX-5.62.282.patch`：RPP 分支 `常规功能备份`，记录的实际 Git HEAD `b4148ccb783bdf734d621d0b8e8419f24ffe72da`。用户 .282 累计工作区补丁经反向应用还原 HEAD；与已留存 HEAD 快照的**源码文件**一致。本轮清理增量以用户上传的 .282 工作区为准确前置；HEAD 累计补丁以该确认基线为前置，两者不可叠加。
- 用户明确确认：.281 桐树林北门房/34号路出口地毯横移及骑行问题已解决；.282 **骑车且关闭专属自行车音乐时**的门房同曲重播已解决。普通步行的门房音乐此前就正常，不能写成 .282 才修复。其余地图行为、五种音乐模式逐条件、Save/Continue、夜间 Cut/Surf 等没有取得新一轮完整设备验收，不能扩大结论。
- 本次 `MAP_20261031_131234.zip` 内红蓝两个 MAP 的 ROM0 `SLACK: $0054` 即84字节，均大于64字节底线；MAP 附带的版本记录为正式 `FIX-5.62.282`/测试 `TEST-231`。此为用户本机构建生成的 MAP 证据，不是 AI 自行编译 ROM；未见本轮新增 ROM 运行代码。
- 最新 MAP 揭示两项过时测试假设：原 `test_johto_bike_route29_route32_252` 假定 ROMX Bank $48 必为空，现已实际存放 Field Skills；原 `test_johto_rom0_budget_262` 写死旧 MAP 85B 而不能接受本次84B。工具提交仅改这两项测试的正确约束，仍强制注入32B ROM0负例；另修正 README 首行版本标题以适配现有一致性审计。
- **模式 A**：从 HEAD 到最终状态既含游戏 ASM/资源/版本，也含 `tools/` 审计及负向测试。清理包包含 3 份补丁（用户 .282 工作区→最终文档收口、最终→仅功能的工具/审计反向隔离、确认 HEAD→最终累计全量）和两份中文 Git 日志；第一笔功能，第二笔工具/审计。`scripts/` 下游戏运行脚本属于功能。功能/工具两笔均由用户自行决定 Commit/Push，AI 不执行。
- 不变：正式可见版本 `FIX-5.62.282`、测试版本 `TEST-231`、21张已接入活动地图、封闭的未开放建筑及 Route35、Gold 原始 `.blk`、森林成熟碰撞/场地技能、已验收 `jp`、禁止跟踪自动生成 `.2bpp`。清理仅更新维护文档和验收依据，不改变 ROM、存档字段或音频实现。
- 下一开发批目标为满金市北侧 `Route35GoldenrodGate` 与 `Route35`，不在本次清理激活。必须先核 Gold 尺寸/图块/连接/门槛/Warp/来源音乐/骑车/Field Moves/显示缓冲；继承现有 `johto_gate_music_bike_audit.py` 音乐续播检查、门毯横移/方向碰撞与飞行/地点名安全限制，不能仅登记路径便视为可运行。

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

## TOOL-5.62.277｜根据当前项目修订过时审计（仅工具开发候选）

- 本轮仅更新 `tools/` 审计与测试，不修改游戏运行 ASM、Bank、地图、PNG、`jp`、正式版本 `FIX-5.62.276` 或 `TEST-231`。
- 地名：同一条件守卫允许 RGBDS 的 `jp nz` 或 `jr nz`；保留 `$FC` + Johto 地区 + stable ID 三重限制，并通过破坏条件跳转的负向测试。
- 门口：不再要求已迁到 ROMX 的吉花市 Y10/X25/UP 入口仍写在 ROM0；改为检查 `CollisionCheckOnLand` 到 `JohtoPilotGateDoorApproachAllowed` / `JohtoOverworldSouthLandDecision` 的调用、E 返回值和 ROMX 内的精确坐标／方向限制。负向测试修改 X25 必须失败。
- ROM0：随包 MAP 出自更早的 `.270`，26B 不能证明当前 `.276` 已完成链接；离线源码审计将不足64B作为**显式警告**，而 `--require-fresh-map` 必须继续失败，绝不降低64B安全阈值。整合审计输出保留容量警告，静态通过不代表 ROM 构建验收。
- 交付仅两份互斥开发补丁 ZIP（`.276` Worktree 增量、确认 `b4148ccb` 基线累计全量）；不自行链接 ROM，不 Commit/Push。用户实测森林和桧皮镇门房外景已正常，其他功能不借此扩大验收范围。

## FIX-5.62.276｜修复成熟森林运行脚本的链接符号（开发候选）

- 用户本机 Red 构建在 `rgblink` 阶段出现3处 `Unknown symbol`，都来自 `engine/johto_ilex_mature_runtime.asm`：`JOHTO_ILEX_FOREST_WIDTH` 一处、`JOHTO_AZALEA_TOWN_WIDTH` 两处；不是 ROM0 / JR 错误。
- 以项目实际定义的 `JOHTO_SOUTH_ILEXFOREST_WIDTH=15` 和 `JOHTO_SOUTH_AZALEATOWN_WIDTH=20` 替换引用，计算方式与运行地图大小不变；不新增 ROM0 逻辑、PNG、2bpp、Bank 或存档字段，不修改用户已验收的 `jp`。
- 扩展成熟复用审计：解析真正 `DEF/EQU` 宽度定义，拒绝缺失的全局常量；增加两种错误名故障注入测试。原有本地标签预检不检查这类全局符号，之前的“静态通过”不能替代链接。 同时把南线几何检查器的游戏版本硬编码白名单调整为按21张活动地图及ROMX屋顶阶段校验，避免每次升版本后误报。
- 本机须重新 `make red`，再跑蓝版及最新 MAP（ROM0 安全余量至少64B），同时复测森林 Cut/Surf 和桧皮镇左侧补图。按项目要求未由 AI 自行链接 ROM／提交 Git；`.275→.276` 增量和确认 HEAD→`.276` 累计全量互斥，二选一。

## FIX-5.62.275｜成熟分支森林行为复用（开发候选，待本机验收）

- 本轮以 `.274` 源码为开发基线；核心对照 NPC-5.62.243 的 ILEX-217、GATE-202。Gold 角色表仍作为未修改的来源数据，森林正常步行恢复旧版216字节压缩阻挡掩码与成熟 Cut 实际块状态判定，不再只靠重新生成的角色数组。相同稳定 ID、`$FC` 运行句柄可直接复用，但新工程仍需独立 ROMX 接口。
- 修正 `$0f` 与 `$2d` 的 CP/Carry 泄漏：未砍 Cut 树不得被识别为已清除；森林 Cut 动画及相邻摇树保持既有区块替换 `$0F→$2D`。
- 统一 Surf 登岸：南线水格先由 Gold 地图限定判断；非水格必须经同一地图的真实陆地碰撞判定才允许停止 Surf，禁用森林空 `.tilecoll` 的错误岸线回退。空地/墙/树分别验证，不新增全局可走图块白名单。
- 完整复用成熟 `color/tilesets/johto_ilex_forest.asm`（96项）、`JohtoIlexForest.blocked_mask.bin`（216B）和旧版 `JohtoIlexForestCanStepAhead`/Cut 执行语义。桐树林 PNG、已验收跳崖、门房与当前 `jp` 均不变；不提交 `.2bpp` 生成文件。
- 桧皮镇西侧门房室外缺图：旧分支 GATE-202 的 `PatchJohtoAzaleaWestGateBorder` 用于补两块左侧屋顶/墙面图块；从 `LoadTileBlockMap` 两种完成路径共用一次 ROMX 钩子，确保邻图与首次载图都执行。新增 ROM0 `callab` 预计约6字节，实际链接余量以用户新 MAP 为准，必须≥64B。
- Gold 原版批量转换器可用成熟 NPC 工程做源候选审计；新版因没有旧 `maps/JohtoRoute29.blk` 不能直接把旧工具当作新的运行时生成器。本轮保留并运行六图逐格 Gold 检查，新增`johto_mature_reuse_275_audit.py`及负向故障注入，迁移主审计挂钩。
- 开发阶段仅一个ZIP含两份互斥补丁（`.274→.275`及确认 HEAD→`.275`），不编译ROM、不Commit/Push、不声称手机已验收；现有7项旧断言失败需如实报告、不能删除。TEST-231不变。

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

## FIX-5.62.272｜ROM0 空间的长期治理（未链接验收）

- 不能再往 `home/overworld.asm` 重复追加城都地图私有的碰撞派发。将原ROM0 `.ordinaryGateApproach` 后的城都南线判定整体外迁到 Bank `$4F`，ROM0 短网关固定≤30字节；本轮按 RGBDS 宏和指令编码静态计算从124B减至25B、估算释放99B。核心移动／跳崖函数本身不改；前置地图边缘、Sprite 碰撞和门房例外顺序不改。
- 新增 `tools/johto_land_rom0_preflight_272.py` 固定检测 ROM0 网关上限、ROMX Bank 与三态 E 返回语义；保留现有 `tools/johto_rom0_space_preflight.py` 的新 MAP 64B 门槛，不许删除或把旧 MAP 当作新 `.272` 链接证据。
- 未经本机 Red/Blue 最新 `rgblink` 和 MAP，**不得声明 Home Copy Data 已实际链接或 ROM0 达标**。如果新 MAP 余量<64B，应继续把地区特定大型分派外迁，不能搬走必须常驻ROM0的 CopyData、碰撞表或中断。只交互斥两补丁ZIP，不先做正式日志；不编译 ROM/Commit/Push。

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

## CLEAN-267｜正式清理基线及 PNG／JP 保护

- 最新用户上传的 `FIX-5.62.267.patch` 为分支 `常规功能备份` 上的完整未提交 Worktree 导出，基线为 HEAD `438046a6ae6a709b656b8f712eeeecefc6259dda`。清理增量从该**用户实际工作区**出发，累计全量从可逆重建的对应 HEAD 出发；绝不能混用先前窗口生成但未含用户 `jp` 修复的旧累计补丁。
- 已修正 Route33 离线审计及负向测试的 PNG 源文件核对，不再要求 Git 包含被忽略的 `.2bpp`，ROM 游戏代码保持原状。
- 用户实测反馈：洞穴进出与朝向正常、Route33 花屏已消失、骑车及 Fly 可用。尚有一句未说完的“出去的时候……”反馈，其具体内容未获确认，不将所有出洞后的场景标为完整验收。
- `gfx/tilesets/johto_modern.png` 是图形源；`Makefile` 按 `%.2bpp: %.png` 自动生成并依旧被源码 `INCBIN` 引用。`*.2bpp` 被 `.gitignore` 忽略，清理包不得擅自纳入生成的 `johto_modern.2bpp`。PNG 必须在全量补丁中保留。
- 用户对 `home/overworld.asm` 的 `jr nz,.noCollision`→`jp nz,.noCollision` 属于已应用的真实工作区修复，避免短跳距离限制；本轮文档清理不改动或回退该指令。
- 从 HEAD 到 `.267` 的累计差异同时包含运行时及工具审计，按正式清理模式 A：单 ZIP 内 3 个补丁（清理增量、工具／审计反向隔离、HEAD 累计全量）＋两份中文 Git 日志，先功能后工具自行提交；禁止由助手编译 ROM、Commit／Push。TEST-231 不变。

## FIX-5.62.267｜33号道路图块集加载溢出修复（开发候选）

- 症状：联合洞窟南出口进入 Route33 后整屏花屏；并非 Gold 33号路 `.blk`、PNG 或落点写反。
- 根因：`engine/overworld/tileset_header.asm` 原先以8位移位/加法拼出 `tileset * 12`，`JOHTO_MODERN=32` 时中间进位丢失，实际 `$0080` 而非 `$0180`；读取到错误的 ROM Bank/图块指针。`color/loadpalettes.asm` 又以8位 `sla e`×3 求 `tileset * 8`，ID32 时 `$0000` 而非 `$0100`。**旧回归检查没有把新 Tileset ID 32 送过这两段运行时地址计算。**
- 修复：仅将两处索引改用16位 HL 算术，保留 `.266` 地图资源、Gold碰撞、双向 Warp 和 `.265` 朝向。无新 Bank、新 SRAM、无大范围图形替换。
- 防回归：新增 `tools/tileset_index_preflight_267.py`、`tools/tests/test_tileset_index_267.py`，检查 ID 0–32 及故障注入；注意该检查不模拟 ROM VRAM，不能代替手机验收。
- 交付：增量严格从 `.266` 实际开发候选生成，累计全量从 `.266` 原来声明的干净 HEAD `438046a6ae6a709b656b8f712eeeecefc6259dda` 生成，两份互斥；不编译 ROM、不提交 Git、不更新 `TEST-231`。须由用户本机编译并检查新 MAP／南北口和 Route33 显示。

## MAP-266｜联合洞窟南出口＋Route33 开发候选交付（待本机验收）

- 以用户最新完整 `.264` Worktree + 已交付 `.265` 开发修复为增量基线，绝不能误作 `.265` 已提交。累计全量从可验证的干净 HEAD `438046a6ae6a709b656b8f712eeeecefc6259dda` 生成；**互斥补丁二选一**，不叠加。不执行 Git Commit/Push。
- 按成熟 NPC-5.62.243 分支与 Gold `Route33` / `UnionCave1F` 源逐格核验，启用1F南口 `17,31` 与 Route33 `11,9` 双向 Warp 和外侧南移一步；进洞保留当前方向，不强制改向。Route33 独立 Gold 10×9地形／图块／碰撞、草丛视觉角色、音乐／地名／骑车、精确 Gold 跳崖；不改变关都与已验收北口。
- **负向保护：** Route33→AzaleaTown、Route32↔Route33 野外接壤、Union Cave 地下层与剧情遭遇保持关闭；不能因为本轮开南口顺带开放未经验收的地图连接／存档出口。
- 新增图必须保持活动地图数、Town Map、音乐等表长 ASSERT；运行完整单元测试、Gold 迁移／字段技能／门口／ASM 符号和故障注入审计。开发阶段仅两份互斥补丁 ZIP，不附正式 Git 日志，不编译 ROM。旧 MAP ROM0 空间测试异常要单独记录，不得为凑通过删除断言。正式 `MAP-5.62.266`，`TEST-231` 不变。

## FIX-265｜进入洞穴方向不可由出口碰撞方向倒推（待验收开发版）

- Route32 `(6,80)` 朝 UP 进入 Union Cave 1F `(17,3)` 后，默认保留原生 UP，不模拟步进、不强制设置面向 DOWN；出口 `WARP_CARPET_DOWN` 只意味着玩家主动按 DOWN、撞南墙 `(17,4)` 才触发回程。
- 保留 `.264` `ExtraWarpCheck`→ROMX→Carry→最终 guard 的全链路出洞修复和 `wd736` 重置，回到 Route32 `(6,79)` 后仅自动向南 `(6,80)` 一步。禁止修改已验收的门房与关都，不开放 Route33、B1F/B2F。
- 洞穴朝向审计必须拒绝任何到达阶段直接写 `wPlayerDirection`、`wPlayerMovingDirection` 或 Sprite facing（即使强制 UP 也不允许），并用故障注入拦截自动移步／强制朝向回归。以本次 `.264` Worktree 为增量、从可重建的当前 Git HEAD 为全量；仅两份互斥开发补丁 ZIP，不提供正式提交日志、不自行链接 ROM／提交 Git。

## FIX-264｜任何碰撞式 Warp 必须沿整条控制流审计

- **关键教训**：在 `JohtoPilotGateCollisionExitAllowed` 补了出洞方向还不够。玩家碰撞时先通过 `ExtraWarpCheck`，只有 Carry=1 才会进入 `CheckWarpsCollision`，最终 guard 才会运行。
- 新洞口必须同时验证：碰撞/`wd736` Warp 标志 → `ExtraWarpCheck` → ROMX前置资格 → Carry → `CheckWarpsCollision` → 精确方向/坐标 guard → 目标 Warp 表。需以真实代码分支轨迹及反向故障注入确认，不得仅搜索“DOWN”字符串或检查最后一个 guard。
- FIX-263 在视频中复现无法出洞，不能算用户验收。`.264` 只提供开发补丁；用户本机编译与手机复测前不生成正式清理提交日志。不改已验收南北门房和关都逻辑。

## FIX-263R｜补丁真实基线与失败处理

- 最新用户 `FIX-5.62.262.patch` 为 Worktree 差异，基础 HEAD `438046a6ae6a709b656b8f712eeeecefc6259dda`；与交付前本地 `.262` 唯一区别是 `engine/johto_pilot_runtime.asm` 的四条 `jr`→`jp`，不可把本地快照当用户实际状态。
- 从该完整用户差异还原 `.262` 后重新生成增量，保留必要的绝对分支；功能仍为 `.263` 的 Gold WARP_CARPET_DOWN 洞内不自走、向下碰壁出洞、Route32安全单步和骑车许可。若旧 `.263` 曾部分应用，先恢复 `.262`，不得对已污染工作区强打增量。
- 打包前须在 Git 暂存区模拟用户实际模式 `100755/100644`，跑 `git apply --index --check`、正反向逐字节复原和 Gold 回归。不能通过忽略报错或删除 ASSERT 解决。

## FIX-5.62.263 开发基线与验收边界（2026-10-30）

- 用户当前上传的最新完整源码为 `CAV-5.62.260.zip`；其后已提供 `.261` 音乐 ASSERT 修复与 `.262` ROM0 Surf 外迁。`all_maps.zip` 是 ROM MAP 产物，**不是**新的源码全包。本次修复增量以前述 `.262` 已应用的源码为基线；从完整 `.260` 出发则用包含 `.261`、`.262` 的替代累计全量补丁，二选一。
- 本版仅修联合洞穴1F洞口方向、洞内自动走一步和骑车许可，新增独立审计及负例测试。不得把 Gold `WARP_CARPET_DOWN` 当 `DOOR`，也不得从先前测试的结果推断已经验收。
- 本阶段尚未收到 `.263` 本机编译／手机验收；只交两份互斥开发补丁，不提前做 Git 提交日志或工具隔离提交。

## FIX-262｜ROM0 空间和跨 Bank 结果的强制预检

- Johto 活动水域扩展前运行 `python tools/johto_rom0_space_preflight.py --root .`，该项已接入迁移总审计；检查 ROM0 Surf 分流的紧凑入口、原始 Kanto 保留路径、Gold 逐地图水域、吉花市特殊岸线、Bank `$48`、`callab/Bankswitch` Carry/Zero 保持及 ROM0 碰撞表固定要求。
- MAP 容量必须只以**最新用户本机成功链接产生的新 MAP**为最终证据。旧 `.259` MAP 余31字节不能证明 `.262` 能链接；静态估算当前移出ROM0约173字节，也不能宣称新链接成功。项目仍禁止 AI 自行构建 ROM／Git Commit／Push。
- 本次基线为最新用户 `CAV-5.62.260.zip` Worktree + `FIX-5.62.261` 已交付修复；用户上传的 `.260` 带未提交源码，不能把它等同于纯净 Git HEAD。开发阶段仅交互斥补丁、不提前提交日志。

## FIX-261｜新活动地图交付前强制检查表长 ASSERT（2026-10-30）

- 新增任何 Johto 活动地图，除现有 `asm_symbol_preflight.py`、地图迁移、Warp、Gold、Field Moves 检查外，必须执行 `python tools/johto_table_assert_preflight.py --root .`；其结果已经嵌入 `johto_pilot_migration_audit.py`，删掉预检或相关 ASSERT 不得视为通过。
- 应核对 `NUM_JOHTO_ACTIVE_MAPS`、Town Map表、Town Map浏览索引和 `JohtoActiveGSCMusic` 的字节数与槽位一致。CAV-260 曾因第14张联合洞穴缺一条 GSC歌曲导致 `options_menu.asm:1232` 编译 ASSERT 报错。Gold 原始曲目须通过交接参考源码核实，不可以删除 ASM ASSERT 糊弄通过。
- 本次按最新用户 `CAV-5.62.260.zip` Worktree 精确出补丁；该导出 HEAD 是 `438046a6...` 且包含未提交修改，不等同于纯净 HEAD。用户仍需本地构建/MAP/手机复验，验收前不提交清理日志，AI 不编译 ROM/Commit/Push。

## UNION-260｜首张活动洞穴的迁移与交付边界

- 当前开发基线是用户最新 `MUS-5.62.259.zip`；新候选 `CAV-5.62.260`，不改 `TEST-231`。不能用旧 `.256` 或历史 HEAD 混算最新增量。
- 首批只开 Route32 ↔ Union Cave 1F 的双向洞口，B1F/B2F、Route33 全部 fail-closed。采用 Gold 原始块与 NPC compact 资源分别校验，洞穴独立 Tileset/ROM0 collision/Surf；不能将 `JOHTO_PILOT` 野外白名单扩到 cave。
- 入口必须按 Gold 方向、目标 DOOR 和落点后单步自动行走核验；注册新地图时同时检查稳定 ID、活动槽位、bank/headers、Town Map、地点弹窗、音乐、palette、warp、64格水域与岸线。
- 用户尚未本机编译／实测，本轮只交付互斥开发补丁及校验，不附 Git 日志、不执行 Git Commit/Push、不代编译 ROM。

## MUS-259｜门房音乐与骑车验收清理（2026-10-30）

- **本轮最新确认 Git 基线**：用户完整 `FIX-5.62.256.zip` 内 `RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt` 明确为分支 `常规功能备份`、干净 HEAD `403e41e5ba763b4d747a7bbc6a03d6da161ab1be`、正式版本 `FIX-5.62.256`。该 HEAD 已包含遗迹南侧和 FIX-256 的两笔提交；本次仅从该 HEAD 到最终 `MUS-5.62.259` 计算净差异，不能再重复归入旧功能。
- **用户验收**：用户于本轮明确反馈 `.259` 没有问题，可正式收口；之前确认北门房基本进出正常。本次测试反馈按用户报告记录，AI 没有自行编译／链接 ROM、查看最新 MAP 或执行手机音频检测。不推定每种 RBY/GSC/GSCC/RND 模式和所有旧 SAV 个别场景均已逐项验证。
- **最终功能**：激活 Route36、遗迹北门房并接通遗迹外围北口；保留 DOOR 到达时一次向下自动步进；补全三座已开放 Gold GATE 的真实进入侧曲目继承、同曲缓存不重启、北门房骑车权限；北门房中立地点栏不再显示 `Johto`。Gold INDOOR 自然公园门房、Route36 其他出口、胡说树事件与关都权限继续保持原有限制。游戏正式版本 `FIX-5.62.256 → MUS-5.62.259`，未修改 TEST 版本。
- **强制审计**：新增动态活动地图地点弹窗合同、三座门房 Gold 环境／音乐／骑车合同及故障注入。用户验收后的清理阶段须在 Gold 参考源环境下运行 Python 完整测试、地图迁移、门房音乐骑车专项、ASM 符号、Warp/地形和补丁正反向核对；静态结果独立记载。
- **模式 A 两笔提交**：① `feat(johto)` 游戏运行时 ASM、地图资源及正式版本；② `test(tool)` 工具、合同、负向测试、验收文档与下一批洞穴准入计划。清理包固定三份补丁（从已经应用 `.259` 开发状态到清理定稿的增量、从 `403e41e5...` 源码到定稿的累计全量、工具反向隔离）＋两份中文提交日志。增量／累计全量互斥；先反向隔离工具部分提交功能，再用 `git apply -R` 恢复工具部分提交测试。AI 不在用户仓库执行 Commit/Push。
- **下一阶段洞穴底座边界**：现有 Johto 222 stable ID、活动槽位、Header/Bank、Warp、音乐/地名/保存框架可复用；Union Cave 1F ID8 的 `.blk` 仅 staged，Gold 三层 `.blk/.asm`、旧 NPC 1F 专用 tileset/collision 资源已在用户交接包。当前未实现洞穴独立 Tileset 与 ROM0 碰撞、层间 Warp/返回、受控开放、洞内 Surf、遭遇及存档落点回归。先做1F与Route32双向安全闭环，B1F/B2F、Route33和剧情保持关闭，详见 `docs/JOHTO_UNION_CAVE_READINESS_260.md`。

## MUS-259｜三座活动城都门房的音乐与骑车权限必须逐地图核验（开发候选）

- 用户发现北遗迹门房进入时切错36号路音乐／重新播放；原因是此前仅给31号路门房做入侧音乐继承，其余两座使用固定 GSC 场景；北门房还漏放骑车。统一按注册 Warp 的真实来源稳定 ID 选择 RBY＋GSC，若旧存档来源不可用则回退到本门房 Gold 默认曲，不能继承陈旧 WRAM。相同场景时必须保留播放缓存。
- 三座已激活 Gold GATE（稳定 ID 6、102、19）均显式允许骑车；Gold 环境 INDOOR 的35／36号路自然公园门房不得按名称或贴图放行，关都和房屋白名单不改。
- `tools/johto_gate_music_bike_audit.py` 联合活动地图、neutral 地点栏、双向 Warp 合同、Gold 环境、RBY/GSC 源曲、播放缓存和自行车谓词做强制 FAIL 检查，集成 `johto_pilot_migration_audit.py` 并有故障注入。每次开放新门房必须填写音乐／骑行策略，不得遗漏。
- 基线为现有 `.258` 开发状态（可由用户最新完整 `.256`＋已交付 `.258` 累计补丁重建）；开发目标 `MUS-5.62.259`，`TEST-231` 不变。仅源码与静态验证，禁自行编译 ROM／Git Commit/Push；用户实测通过后再做清理三件套。参见 `docs/JOHTO_GATE_MUSIC_BIKE_259.md`。

## FIX-258｜城都地图地点栏与门房中立规则必须全覆盖（开发候选）

- 开发来源：用户最新完整 `FIX-5.62.256.zip` + 已确认的 `.257` 用户基线修正版增量，目标 `FIX-5.62.258`；`TEST-231` 不变。绝不从旧 Git HEAD 伪造本次增量。
- 每增加城都活动地图，必须先新增 `tools/johto_map_name_sign_contracts.json` 的稳定 ID 对应政策：GATE 门房为 neutral；普通道路／城市／已支持室内指定真实 popup 与 Town Map／Save/Continue 名字。`tools/johto_map_name_sign_audit.py` 必须对照实际活动资源描述表逐项核对，遇新地图漏签、门房缺中立分支、道路落入 `Johto` 默认值、异地名称、地区守卫缺失须 FAIL。
- 新的地图迁移审计 `tools/johto_pilot_migration_audit.py` 必须调用该完整名称审计，不能只检查31号门房；所有正式补丁交付前运行故障注入测试。静态名称检查不替代 ROM 构建和设备验收。
- 本轮只改北门房地点名牌判断及离线审计、合同、测试和维护文档，不改已验收的门房 Warp／自动行走、Surf/Cut/跳崖、存档结构或关都名称。无用户验收不出清理三件套日志、不自行 Git Commit/Push，不自行 RGBDS 编译。

## ALPH-NORTH-001｜北门房上下通行与 Gold 负向测试（开发候选）

- 当前开发基线为用户最新 `FIX-5.62.256.zip`，目标 `MAP-5.62.257`，`TEST-231` 不变。旧 Gold/NPC 分支只用于来源核对与避坑；不照抄其有跨 Bank 图块问题的道路边缘或胡说树 NPC 代用品。
- 本轮开放 Route36RuinsOfAlphGate 稳定 ID19 与 Route36 ID16；北门房顶端两个 UP DOOR，底部两个 DOWN carpet，遗迹北门 UP DOOR，36号路只开放 Gold #3/#4 DOWN carpets。仅真正 DOOR 落点自动向下走一步；绝不能把南门房右车道落入北门房判定。
- 保留旧版所有南侧门房／Surf／Cut／跳崖和存档行为；未完成出口与剧情一律关闭。须跑 Gold 地形、Warp 与负向测试再交增量补丁，ROM/手机验收由用户完成。未验收前无 Git 提交日志、不自行 Commit/Push。

## FIX-5.62.256｜验收清理模式 A（2026-10-30）

- **真实提交基线**：用户上传的 `MAP-5.62.253.zip` 导出记录显示干净 HEAD `3b163292e7fcedef584c469af3dd744add3f573e`。`.254` 南侧通路、`.255` Select 修复、`.256` Gold 方向跳崖均在此 HEAD 之后，尚无用户提供的新 Git Commit 证明；本次日志必须累计覆盖 `3b163292... → FIX-5.62.256`，不能只写最后一个补丁。
- **用户验收**：用户明确报告 FIX-256 已测试通过；遗迹南侧通路与横向门房也已测试、没有问题。按用户报告记录；助手没有自行 RGBDS 编译／链接 ROM、生成新 MAP 或运行手机。
- **正式版本**：`FIX-5.62.256`；`TEST-231` 不变。版本前缀按本版主要修复选择 `FIX`，不回写历史 `MAP-5.62.253` 等版本。
- **当前地图范围**：11 张活动地图；Gold 覆盖 692 WATER、7 CUT_TREE、92 HOP 碰撞格，遗迹跳崖表有16条物理安全方向。遗迹北门房与 Route36 仍未激活。
- **静态复核**：Python 193 项运行、192 通过、1 项跳过（源码导出不含生成的 `patches/rppred.map`，故 Bank MAP 检查按规则跳过）；Surf preflight/coverage、Field Moves、迁移审计75/75、门房参考审计13/13、Warp/落点17/17、ASM局部标签2,068文件均通过。所有 PASS 仅代表静态合同；用户的设备验收是独立证据。
- **模式 A 两笔提交**：① `feat(johto)` 包含南侧两张新地图、Warp/门房、Select、遗迹 Gold 坐标方向跳崖、正式版本及用户功能说明；② `test(tool)` 包含 Gold 门房合同、Field Moves/Surf/迁移审计、负向测试和维护文档。工具合同与测试必须留在第二笔，不能混入功能提交。
- **交付三件套**：一个 ZIP 固定包含清理增量、工具/测试反向隔离补丁、基线累计全量补丁和两份中文提交日志。增量以 FIX-256 开发工作区为前置；全量以 HEAD `3b163292...` 为基线；两者互斥。先反向隔离工具部分提交功能，再 `git apply -R` 恢复工具部分提交第二笔。用户自行核对本地 HEAD/index 并 Commit/Push；助手不执行 Git 操作。
- **下一阶段**：Route36（ID16）＋Route36RuinsOfAlphGate（ID19）＋遗迹外围北门。竖向门房 Gold 上端 DOOR 为 STEP_ON/UP，目标落点 DOOR 后自动 D_DOWN；下端 WARP_CARPET_DOWN 为 COLLISION_ONLY/DOWN；自动步进必须按目标落点角色判断，不能复用横向南门房的无自动步进逻辑。National Park Gate 与其他未完成出口继续关闭。详见 `docs/JOHTO_ALPH_NORTH_GATE_PLAN.md`。

---

## FIX-256｜遗迹跳崖必须按 Gold 坐标和方向登记

- Gold `RuinsOfAlphOutside` 的 HOP 碰撞角色不能直接转成一个通用 tile-pair whitelist。紧凑图块可能被多个 Gold 坐标复用，且 Gold HOP 标签本身不保证两格落点可通行。
- 必须保留 Gold 的 `(x,y,direction)` 白名单，并按 Gold 中间障碍与最终落点验证。当前安全表16条；`(9,30,DOWN)` 必须排除，因为 `(9,32)` 是 WALL。
- `HOP_DOWN_LEFT` / `HOP_DOWN_RIGHT` 是复合方向：分别按 Gold 原版允许 DOWN+LEFT、DOWN+RIGHT，不能将其统一映射为左跳或右跳。
- 复用公共 `HandleLedges → .foundMatch` 执行器；只替换遗迹触发判定。Route29/30/31/32、Violet 与关都的既有逻辑不得随意更改。
- Field Moves 审计必须逐方向比较 Gold 安全候选与运行时坐标表；仅确认存在一个地图专属表不算通过。参见 `docs/JOHTO_RUINS_LEDGE_FIX_256.md`。

## FIX-255｜Select→Start 误触发修复（原遗迹图块配对试修已由 FIX-256 替代）

- 用户实机报告 `.254` 两项缺陷：单独按 Select 偶发打开 Start 菜单；阿露福遗迹左下角左向跳崖不能触发，右侧与下侧功能正常。保留全部已验收地图/水域/门房行为。
- `home/overworld.asm` 的 `TryFishOrRideBike` 会覆盖 A；旧代码直接读取其返回 A 的 Start bit。用 `push af / pop bc / ld a,b` 保留原按钮掩码，`POP BC`、`LD A,B` 不修改标志位，继续使用快捷例程的 carry 表示按键被消费；同时兼容模拟按键路径。
- Gold `RuinsOfAlphOutside` 原始 `HOP_DOWN_LEFT` 转角 `(x5,y30)` 在紧凑图块中左向配对 `$06->$3B`，全图唯一。仅向遗迹专属 `JohtoAlphSouthLedgeTiles` 添加这对；Route29/30/31/32、桔梗市和关都跳崖表保持原样。不修改图块数据、Surf/ Cut、Warp、存档或剧情。
- 正式标记 `FIX-5.62.255`，`TEST-231` 保持。仅开发补丁，不附提交日志；静态检查不代替本机正式红蓝/测试构建及实机 Select/左向跳崖回归；不执行 Git Commit/Push、ROM 编译。

## ALPH-SOUTH-002｜遗迹南侧通路运行时接入（用户已验收）

- 从 ALPH-SOUTH-001 离线候选接入两张新图：Route32RuinsOfAlphGate 稳定 ID102→slot9、RuinsOfAlphOutside ID20→slot10；活动地图9→11，正式版改为 `MAP-5.62.254`，测试版仍 `TEST-231`。
- Gold 原版南侧四对入口按两车道双向登记：32号路 x4,y2/3 ↔ 南门房东侧 x9,y4/5 ↔ 南门房西侧 x0,y4/5 ↔ 遗迹外围 x13,y20/21；保留既有 Route31/Violet 门房与 Route32 冲浪。
- 遗迹外围 Gold 48 格 WATER 接入原有 Surf 三入口及上岸；14格 Gold HOP 在254初版曾 map-ID 独立复用 Route31 跳崖配对（该实现已由 FIX-256 的坐标／方向表替代）；无 Cut 树。门房允许骑车、地点栏/存档名与音乐表同步。
- **关闭范围：** 遗迹内拼图、研究中心、联合洞穴、北门房、Route36、36号路后续出口均未开放；不新增 SAV 字段、不修改关都逻辑。
- 用户后来明确报告南侧门房与遗迹通路实测正常。当前静态工具已更新为11张活动地图、19条登记 Warp 的合同；静态报告不代替用户验收记录。详见 `docs/JOHTO_RUINS_SOUTH_RUNTIME_254.md`。

## ALPH-SOUTH-001｜遗迹南侧资源准备阶段（尚未开放运行地图）

- 此次以用户新上传 `MAP-5.62.253.zip` 为基线，Gold + NPC 旧分支作为资源来源，**仅离线暂存**遗迹外围、32号路遗迹门房及北侧两张源布局；新增 `tools/johto_ruins_stage_contract.json`、独立校验与负例测试。
- 未新增游戏运行时 Header、Warp、活动地图槽位、存档字段；现有 9 张地图与 ROM 均无变化；正式版本 `MAP-5.62.253` 与 `TEST-231` 不动。**不能把 staged candidate 称为可玩激活。**
- 后续先激活 32号路⇄门房⇄遗迹外围，完整审计出入口方向、地毯碰撞与内部门口封闭；36号路与胡说树留后续。不自行 RGBDS 编译、Git Commit/Push。参见 `docs/JOHTO_RUINS_SOUTH_STAGE_254.md`。

## ROUTES-253｜当前活动地图 Field Moves 全覆盖与 Route32 地点栏（正式清理，2026-10-29）

- **本轮正式前缀纠正**：`MAP` 表示地图／野外地形（冲浪、砍树、跳崖、门房与地点栏）功能；旧 `PAL-5.62.250` 等已存在历史版本保持原样，不延续 `PAL` 到本次新功能。正式版本仅将 `PAL-5.62.253` 校正为 `MAP-5.62.253`，数字仍为 `.253`，`TEST-231` 保持不变；该更正不改变任何游戏行为。今后版本前缀须按当次主要功能选择，不机械沿用上轮缩写。
- **已确认基线**：最新可核实的干净 Git 导出仍为 `PAL-5.62.250` / HEAD `722b449ab8ab3a4cf62d905dee6265870e8935ad`。`.251`、`.252`、`.253` 都是开发候选的累计工作区状态，不能假定它们已成为 Git 提交。最终候选为 `MAP-5.62.253`；本轮只做清理，不再改游戏行为。
- **用户验收**：用户明确反馈本轮所有本机测试均通过，包括正式／测试红蓝构建、新 MAP 与手机回归。该项按用户报告记录；助手没有自行编译／链接 ROM，也没有自行运行手机或模拟器。
- **最终范围**：9 张活动地图共 644 个 Gold WATER、7 棵 CUT_TREE、78 个 HOP 碰撞格全部登记；若叶镇此前暂缓的 8 格已启用。Route32 地点栏已从通用 `Johto` 修正为 `Route 32`。当前未激活的联合洞穴、33号道路、桧皮镇仍不开放。
- **本轮重新执行的静态检查**：`GOLD_SOURCE_ROOT=<Gold根目录> JOHTO_GOLD_SOURCE=<Gold根目录> python -m unittest discover -s tools/tests -p 'test_*.py'`：175 项全部通过，无跳过；Surf preflight 与 Gold WATER 逐格核对 PASS；Surf 覆盖与 Field Moves 覆盖 PASS（9 张活动地图、644 WATER、7 CUT_TREE、78 HOP）；ASM 局部标签预检 2,067 个文件 PASS；Gold 迁移审计 69/69、门房审计 12/12、Warp/落点审计 17/17 PASS。静态结果与用户报告的设备验收分开记载。
- **正式清理模式 A**：累计差异包含新增／修改的离线审计工具、Gold 合同、负向回归测试，因此必须拆成两笔：① `feat(johto)` 游戏运行时代码、地图资源、正式版本及用户功能说明；② `test(tool)` 覆盖审计、合同、测试与配套维护文档。游戏版本在第一笔从 `PAL-5.62.250` 更新到 `MAP-5.62.253`；第二笔不改游戏版本，也不更新测试 ROM 版本。
- **交付内容**：单一 ZIP 固定包含 3 份补丁（清理增量、工具部分反向隔离、基线累计全量）和 2 份中文 Git 日志。增量以用户已应用 `.253` 开发状态为前置；累计全量以干净 `.250` HEAD 为基线；两者互斥。反向隔离补丁从完整最终状态中撤回第二笔工具／测试／配套文档，得到只含第一笔功能的状态；用户完成第一笔 Commit 后，用 `git apply -R` 恢复工具部分，再提交第二笔。
- **执行边界**：不自行 Git Commit/Push，不自行编译 ROM，不假设 `.253` 已经提交。用户应先核实本地 HEAD、工作区与 index，再按日志顺序自行执行提交。

## GATE-ROUTES-252｜Gold 骑车环境和 Route29/Route32 地形（历史阶段，已由 ROUTES-253 接替，2026-10-29）

- Gold `GATE` 是可骑车环境，但名字带 `Gate` 不是充分条件：`Route35NationalParkGate` 和 `Route36NationalParkGate` 属于 `INDOOR`，明确不放开。当前**仅**给 Johto 稳定 ID6 Route31VioletGate 的 Bike 检查加 `(map=$FC, region=Johto, stable ID)` 判定，关都原 Bike 白名单保持原状。更多门房在激活时按 Gold 环境逐图审核。
- Route29 精确两棵 Cut，Route32 278 WATER 和1棵 Cut。将 Route32 水格接入 Surf 原有三入口，Gold FLOOR 岸线不可被共享 tile 误判；Route29/32 Cut 使用已存在 `$63→$8D`、`$5F→$8F` 单象限图块交换，不增加 Bank `$03` 入口、映射或 ROM0 旧功能改写。
- `.251` Gold 技能节自动放在近满 ROMX bank，此轮指定原 MAP 空闲 Bank `$48` 保持远调用接口，需用户本地编译确认新 MAP，不能拿旧 MAP 充新验收。测试、合同与文档必须随游戏修改一起交付。
- 基线仍为用户 `.250` 干净导出 HEAD `722b449ab8ab3a4cf62d905dee6265870e8935ad`；`.251` 只知上一轮开发候选，不推断已合并到 Git。交付 `.251→.252` 增量／`.250→.252` 累计全量，严格二选一；AI 不自行 RGBDS 编译或 Git Commit/Push，未收到用户本机回归不生成提交日志。专项说明在 `docs/JOHTO_GATE_ROUTE29_ROUTE32_252.md`。

## CHERRY-250-ACC-001｜吉花市 Surf 用户验收后双笔提交收口（2026-10-29）

- **本次真实提交基线**：用户最近上传的 `PAL-5.62.248.zip` 是已提交且工作区干净的 `d1d833b69c681517102304221e813dd5aa76ff44`。CHERRY-249 与 CHERRY-250 均在此后作为开发补丁，尚未收到新的 Git Commit／HEAD，绝不能从 `.243` 或臆造 `.249` 的 Git 提交计算日志。
- **功能与用户反馈**：吉花市接入 Gold 原版 142 格 WATER，按地区与稳定 ID 限定 Surf 招式、Surfboard、游泳中续行和上岸；西南岩石平台 `(x4..7,y12..13)` Gold FLOOR 共8格，修复紧凑 TILE `$3C` 在水上登陆与陆上移动双路径的误挡，不将 `$3C` 全局放行。用户先报告该平台无法登岸，CHERRY-250 修补后明确要求进行本轮验收清理；这属于用户报告的收口决定，不得写成助手独立运行模拟器或四种 ROM 构建及所有岸线逐项测试均通过。
- **工具与长期约束**：`johto_surf_contracts.json`、`johto_surf_preflight.py` 和负向测试覆盖 Gold WATER 几何、Surf 三入口、登陆 FLOOR／绘图 TILE 复用、地形误判（`MISSING_SHORE_PASSABILITY`）。吉花市、桔梗市登记已实现；Route30／Route31／Route32 仍未开放 Surf；若叶镇东侧按用户要求继续跳过。源 JSON 必须继续 Git 追踪。
- **按项目模式 A 分两笔**：① `feat(johto)` 仅游戏代码及 `PAL-5.62.248 → PAL-5.62.250` 的版本变化；② `test(tool)` 才包含 Surf 合同、Python 测试、专项文档和长期规则，游戏版本保持 `.250`。不改 `TEST-231`、SRAM、门房、其他地图与 ROM 资源。
- **交付与提交安全**：本轮 ZIP 提供从用户已应用 `.250` 工作区出发的纯文档清理增量、从干净 `.248` ZIP 的累计全量，以及两份按真实差异拆分的 `git apply --cached` 暂存补丁与中文提交日志。增量／全量二选一，不重复套用；`--cached` 只用于暂存，不得普通 `git apply` 到工作区。用户自己核查实际 HEAD、工作区与 index 后执行两笔 Commit；AI 不自行 Git Commit／Push，也不自行编译 ROM。
- **未独立验收**：本环境没有对 `.250` 运行 RGBDS 正式／测试红蓝链接和最新 MAP；Gold 对照与 Python 静态审计不能替代这些构建。旧 SAV 全版本兼容、关都全部水域和所有可登陆岸线也不由此推定。下一版先准备跨窗口交接再开放 Route30 Surf。

## CHERRY-250 / PAL-5.62.250 — 吉花市西南岩石平台登陆及 Gold FLOOR 审计（开发候选）

- **故障证据**：用户截图显示在吉花市西南岩石平台南边水域无法登岸。Gold `CherrygroveCity` 地图碰撞定义平台 `(x4..7,y12..13)` 共 8 个格为 `FLOOR`；紧凑运行 Block `$71` 绘制的是 8×8 图块 `$3C`，但 `johto.tilecoll` 不允许 `$3C`。同一图块 `$3C` 在本图还用于 `WALL`，绝不能全局放行，否则穿墙。
- **最小修复**：不改 Gold 水格 142 条、不改 Blockset／碰撞白名单、不改存档、门房和其他地图。新增 `JohtoCherrygroveShoreFloorAhead`，仅允许吉花市稳定 ID2 的这 8 个 Gold `FLOOR` 坐标，水上经 `CollisionCheckOnWater` 停止 Surf 上岸、陆地经 `CheckTilePassable` 放行平台内部的连续走动。其余 `$3C` 仍碰撞。复用原版已有 Surf 状态恢复函数，不另造状态机。
- **工具改进**：`tools/johto_surf_preflight.py --gold` 现在除对照 Gold WATER，还会从 Gold FLOOR／当前 compact `.blk`／Blockset／tilecoll 动态检测“海岸边属于可走 FLOOR，但运行白名单不放行”的连通区域。CHERRY-249 原代码会报 `MISSING_SHORE_PASSABILITY`；只有水陆两条执行路径都正确接入有范围限定的例外，且坐标与 Gold 完全一致，才通过。`tools/tests/test_cherrygrove_shore_250.py` 包含故障反例。
- **实际边界**：完成的是静态源码修复与审计。正式 Red/Blue 与 TEST 编译、最新 MAP 空间及该平台四周上下岸、步行、回水、存读档实测由用户本地确认。未确认之前不得标为运行验收通过，也不制作 Git 提交日志、不自行 Commit/Push。

## CHERRY-249 / PAL-5.62.249 — 吉花市冲浪接入（开发候选，待用户本机编译与实测）

- **基线**：用户上传 `PAL-5.62.248.zip`，本轮从该完整源码开始；保留 SAV-244、Route32-245/246、桔梗市 VIOLET-247/248 和 SURF-AUD/COVER 工具改动，不改变存档布局或活动地图数。正式标签升至 `PAL-5.62.249`，`TEST-231` 不变。
- **Gold 源数据**：`CherrygroveCity` 原版地图有 142 个 `WATER` 碰撞格，尺寸为 20×9 Blocks / 40×18 collision cells。坐标表从 Gold 原始 `.blk` 与 `johto_collision.asm` 逐格解码；水域表不通过共享 8×8 图块 ID 推断，也不改全局 tilecoll。
- **运行实现**：新增 `JohtoCherrygroveIsActive` 与 `JohtoCherrygroveWaterAhead`，限定共享地图句柄 `$FC`、Johto 区域、稳定 ID `JOHTO_CHERRYGROVE_LOCAL_ID`。把吉花市接入现有三个 Surf 入口：`IsSurfTile`、`IsNextTileShoreOrWater`、`CollisionCheckOnWater`；非水分支先恢复 `wTileInFrontOfPlayer` 到 `C`，再复用既有陆地通行扫描。桔梗市的 140 格合同和 Cut/跳崖实现保持不变；若叶镇东侧水域继续按用户要求跳过。
- **工具合同**：`tools/johto_surf_contracts.json` 加入吉花市，coverage audit 预期状态从 `MISSING_SURF` 变为 `REGISTERED`。仍未实现 Route30（32 格）、Route31（44 格）、Route32（278 格）；未激活联合洞穴不计入活动地图。
- **静态验证**：完整 Python 测试 122 项运行、120 通过、2 跳过；Surf 预检与 Gold 逐格比较通过；ASM 局部符号预检 2,067 个文件通过；地图迁移审计 69/69、门房 12/12、Warp 17/17。静态通过不是 RGBDS 链接或实机证明。
- **手机验收要求**：本机正式 Red/Blue、TEST Red/Blue 构建与 MAP；吉花市用 Surf 招式、Surfboard、四向游泳、从各合法岸边上岸、上岸后步行、重新入水、存档/Continue；回归桔梗市上岸、Cut、跳崖及关都冲浪。未通过不得再开放下一水域。
- **交付边界**：只生成开发补丁，不附 Git 提交日志、不代 Commit/Push、不自行 RGBDS 链接 ROM。覆盖审计 `REGISTERED` 不等于用户验收。

## VIOLET-248-ACC-001｜三笔 Git 提交收口（2026-10-29）

- **实际依据**：用户提供 `PAL-5.62.248.patch`，RPP-BASE 为 `b610217566cedf3ed8f9138d126ab40d56ed41a6`（已提交 PAL-5.62.243）；该补丁累计 SAV-244、Route32-245/246、VIOLET-247/248 与 SURF-AUD-001。本轮以该工作区补丁还原最终文件，并保留 `.248` 游戏实现与 `TEST-231`，不更改 ASM 或存档结构。
- **用户验收**：用户反馈本轮工作区已测试且没有问题；此前明确确认 Route32 往返、桔梗市 Cut、跳崖和 VIOLET-248 Surf 上岸恢复。该反馈不等于助手运行 ROM，不自动证明所有历史旧存档样本和全部红蓝构建场景均被单独覆盖；尤其最初卡住的 SAV 原始样本仍需独立证据。
- **三笔独立提交（按顺序）**：① `fix(save)`：仅旧存档继续游戏时恢复 Tileset 指针和阶段版本 `.244`；② `feat(johto)`：Route32 接入、Fly/Town Map 表、桔梗市三种地形、Surf 上岸修复及最终 `.248` 版本；③ `test(tool)`：Surf 审计、地图与存档防回归测试、长期维护文档。`home/overworld.asm` 和 `data/game_version.asm` 在前两笔均有分阶段差异，**不可按完整文件路径粗暴暂存**。
- **交付执行**：当前用户工作树仅应用收口文档增量，然后在**暂存区保持干净且 HEAD 仍为上述 `.243`** 的前提下，依次 `git apply --cached --check`、`git apply --cached` 三份分笔暂存补丁；每一笔核对 `git diff --cached` 后自行 `git commit -F 中文日志.txt`，切勿对工作树直接应用分笔补丁或把恢复全量重复叠加。累计全量只允许在干净 `.243` 基线恢复时使用。三笔日志标题为英文 Conventional 前缀加中文说明，正文中文。
- **边界**：不由助手编译／链接 ROM，不代提交或 Push。静态审计／补丁回放与用户手机实测分开记录，日后需以用户提供的新 HEAD 更新基线。

## SURF-COVER-002 — 新水域接入前先盘点所有已开放地图

- 先执行 `python tools/johto_surf_coverage_audit.py --gold /Gold根目录`；它从活动 Source/Runtime 描述符发现水域缺口，不能仅凭已登记地图的 `johto_surf_preflight.py` PASS 就宣称所有水域已实现。
- 用户明确要求若叶镇右侧（NewBarkTown）水面先跳过；当前按地图推进顺序第一处待接入是吉花市。除非用户改变范围，不得把联合洞穴等未激活资源算作已经开放。
- 先有覆盖盘点，再为每张目标地图登记 Gold 精确水格、三入口与上岸分支，最后复跑完整 Surf 预检和负向测试。覆盖盘点和源码静态检查都不能替代 RGBDS 链接和用户实测。

## SURF-AUD-001（工具维护）— 城都水域新增前必须复用旧逻辑并静态预检

- 用户确认 VIOLET-248 桔梗市已可上岸。后续地图首先复用项目现有三条 Surf 入口及关都陆地通行扫描，不能只照抄 Gold 水格而忘记 `wTileInFrontOfPlayer -> C`。
- 新增任何城都水面，必须登记 `tools/johto_surf_contracts.json` 并运行 `python tools/johto_surf_preflight.py --gold /Gold根目录`、`python -m unittest discover -s tools/tests -p test_johto_surf_preflight.py`；失败不得打包。没有 Gold 资源时仅能完成非源数据审查，不能宣称逐格一致。
- 旧分支文档有 Surf runtime / geometry 专项脚本名称，但用户提供的旧参考包不含对应脚本文件；当前审计复用的是现有 RPP / Gold 解码库及源码行为合同，并非从旧脚本直接复制。详细边界见 `docs/JOHTO_SURF_PREFLIGHT.md`。
- 本次仅添加工具、合同与文档，**不改动游戏 ROM 源码和可见版本 PAL-5.62.248**；用户尚未提交 SAV-244 到 VIOLET-248 的累计功能修改，不推断新的 Git HEAD。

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

## 旧存档图块指针回放规则（SAV-244）

- 存档 `wCurMapTileset` 的 bit7 表示地图正文从存档恢复（新旧存档均如此）；这个分支允许跳过 ROM 地图 Header，但**不能**沿用可能已经过时的图块集指针。必须保留 `LoadMapHeader` 中旧存档刷新 `LoadTilesetHeader` 的路径。
- 刷新时保存/恢复 `wDestinationWarpID` 并临时设为 `$FF`，避免以刷新指针为由改变存档坐标。保护城都地区/稳定 ID 验证与既有关都读档兼容；不得改 SRAM 布局，不能宣称所有旧档都兼容。
- 后续改 ROM Bank、Tileset、存读档、碰撞或头数据时，交付前运行 `python -m unittest discover -s tools/tests -p test_save_tileset_reload_244.py`、ASM 预检和相关地图审计；仍须用户本机编译/实际旧存档回归才能验收。

## MUS-243-DOC-001 — 最新已报告验收与正式双提交基线（2026-10-29）

- **最近已确认提交基线**：用户上传的 `PAL-5.62.239` 主项目 ZIP，导出元数据记录分支 `常规功能备份`，完整 HEAD `2b0d260729dbf28bc72dd9a739e646b1bfaf35e8`。ZIP 未包含 `.git`，本环境没有手机实时 Git 状态。用户明确说后续 JSON、LOC、MUS-241 等补丁已应用但尚未提交；没有收到任何新的 HEAD，不能虚构中间提交。
- **验收与状态**：用户对 MUS-243 上轮所列音乐和回归项目给出“都测过、没问题”的实机反馈；LOC-240 地点乱码修复也获正确显示反馈。正式版保留 `PAL-5.62.243`，不再改动音乐 ASM。用户尚未提供可独立核验的 `.243` 两色 MAP 空间报告；不把用户的功能验收等同于本环境编译、MAP 审计或全222图完成。
- **按用户原始项目要求选择模式 A**：从 HEAD `.239` 到 `.243` 的累计未提交差异包含游戏运行代码，也包含 `.gitignore`、`tools/asm_symbol_preflight.py` 和工具测试，因此正式收口需**3份补丁+2份日志=一个ZIP**。第一笔仅包含游戏功能与版本文件；第二笔包含工具、测试、Git 忽略规则及配套文档。两份提交日志均从**实际累计差异**分工生成，不单纯记录本轮文档修改。
- **应用顺序**：先在用户已应用 `JSON-TRACK-002 + LOC-240 + MUS-241 + MUS-242 + MUS-243` 的未提交状态应用清理增量；再用工具反向隔离补丁暂时退回工具/文档到 HEAD，仅保留功能做第一笔 Git Commit；接着 `git apply -R` 撤回隔离，恢复工具/文档并做第二笔 Git Commit。全量补丁仅供从干净 `.239` HEAD 恢复使用，绝不能与增量叠加。AI 不自行 Commit/Push 或编译 ROM。
- **边界**：未来新增地图需同步配置 Gold 曲目、来源归属和连接同曲续播审计。用户本次确认的是当前已开放地图与所列回归场景，不代表未开放地图、所有平台或所有历史存档已验收。

## MUS-243 / PAL-5.62.243 — 无缝相邻地图同曲不重播（历史开发说明，用户验收见上方 DOC-001）

- **修复范围**：在 `home/overworld.asm` 的 `CheckMapConnections .loadNewMap` 中，在加载目标 Header 前保留上一地图的 Gold 场景及 RBY 原始 BGM；加载后仅当目的地仍是城都 `$FC`、Gold 场景相同、RBY BGM 相同、当前音乐缓存符合步行／Bike Song Off／Bike Song On／Surf 的预期时，跳过 `PlayDefaultMusicFadeOutCurrent`，保持播放位置。**音乐不同、缓存失效、首次加载、Warp、战斗返回、关都原逻辑均不跳过。** `wd72e` 的战斗后强制重播路径不在普通无缝同曲过图中误触发。
- **Gold 依据**：原版 `home/audio.asm` 的 `FadeToMapMusic` 与 `PlayMapMusic` 比较正在播放的 `wMapMusic` 与目标曲，匹配即返回；`Route30` 与 `Route31` 的地图资料均为 `MUSIC_ROUTE_30`。保留关都原有单曲缓存与正常音乐切换；地点牌是否显示是独立规则，不能拿地图名作歌曲是否变化的依据。
- **覆盖范围边界**：现有 Gold 原曲对照只覆盖 8 个已激活的城都槽位；222 个稳定 ID 并**未**全部完成运行时映射，不新增未开放地图和曲目。关都原有 RBY 音乐及模式映射不等于“222 张 Gold 地图已经适配”。
- **交付**：在 JSON-TRACK-002 + LOC-240 + MUS-241 + MUS-242 已应用、都未 Git Commit 的前提下，提供 MUS-243 增量；累计全量从已确认 `.239` / `HEAD 2b0d2607` 恢复。二者互斥，绝不叠加；用户自行编译红蓝 ROM、检查最新 MAP、手机实测并提交。`tools/tests/test_johto_connected_music_243.py` 提供不运行 ROM 的回归检查，AI 每次改 ASM 仍必须运行 `tools/asm_symbol_preflight.py`。
- **验收**：Route30↔Route31 双向，步行 + Bike Song Off／On + GSC、RBY、RND 连续播放不重头；在吉花市↔Route30、门房↔桔梗市等不同曲场景必须正常换曲；战斗恢复、Surf、存读档、地点牌、门房与关都回归。静态通过不冒充以上实际通过。

## 交付前 ASM 符号预检：每次新窗口必须执行（MUS-242）

- 2026-10-29 用户发现 MUS-241 实际链接错误 `ResolveMusicStyle.rbyFamily` 未定义；原 Python 音乐静态测试未检查分支符号。此类错误在交付前应当被拦截，**不是把“静态测试通过”当作汇编通过**。
- **任何窗口修改 `.asm` 后，交付前强制运行** `python tools/asm_symbol_preflight.py`，默认对完整工程 ASM 的 `JR/JP/CALL` 局部点标签进行作用域校验，并运行 `python -m unittest discover -s tools/tests -p 'test_asm_symbol_preflight_242.py'` 和相关既有审计。发现 undefined local label 即停止打包。新工具的负向故障注入必须持续通过。
- **真实链接仍是必须由用户执行的独立关卡**：`python tools/asm_symbol_preflight.py --build` 会在用户本地使用现有 RGBDS 调用 `make -B red blue test-red test-blue map`，产出正式 Red/Blue、TEST 两色及正式 MAP。AI 严格不自行编译/链接 ROM；没有用户报告的本机构建结果，不能宣称无 `JR` 越界、跨文件符号错误、Bank 溢出或运行正常。若用户提供最新编译错误，先修该错误再继续功能开发。
- 增量基于当前 JSON-TRACK-002 + LOC-240 + MUS-241 已应用、仍未 Git 提交的工作区；累计全量基于上次真正已确认的 `PAL-5.62.239 / HEAD 2b0d2607`。增量、全量二选一，不得叠加；不重复补丁，也不得修改游戏已有存档结构。

## MUS-241 / PAL-5.62.241 — 城都 8 张已激活地图的音乐场景与中立门房（开发待验，2026-10-29）

- **前置工作区**：用户确认已应用 JSON-TRACK-002、LOC-240（地点显示实机已正常），尚未 Git Commit。此次只追加 MUSIC-241 增量；不重复添加/覆盖之前 JSON、Save/Continue 名称修复。正式版本 `.240 -> .241`，`TEST-231` 不变。
- **原版核对**：MUS Gold `data/maps/maps.asm`：若叶镇 New Bark、29 号路 Route29、吉花市 Cherrygrove、30/31号路同为 Route30、向导家 Cherrygrove、桔梗市 Violet、31号路门房 Route30（但中立门房按进入来源继承，不固定开一段歌曲）。旧 `NPC-5.62.243` 的 `LookupJohtoMapGSCMusic` / `CheckJohtoMusicSceneTransition` 仅作五模式与场景缓存参考，绝不直接使用旧物理地图号。
- **新工程映射**：以 `(wCurMap=$FC, region=Johto, stable local ID)` 经 `GetJohtoActiveSlot` 查找 8 条活动槽位的 Gold 主题；状态/表 `0,1,2,3,4,125,5,6` 对应 8 槽。只有当前地图默认 BGM 才参与 Gold 场景映射，战斗、Surf、飞行、GB Player 直选曲继续走现有全局风格路径；Bike Song Off 的骑行仍使用当前地点主题。
- **门房音乐**：进入门房的已登记 Warp 在源 ID 被覆盖前，写入原来闲置的 `$D7C9` `wJohtoGateMusicSourceLocalID`。来自 Route31 ID4 时保留道路 RBY/GSC/RND 已在播曲，来自 Violet ID5 时保留城市曲；旧存档或非法来源退回 Route31 主题，不能从共享句柄 `$FC`、`wWarpedFromWhichMap` 或陈旧 `wLastMap` 猜来源。返回同侧尽量不重启，跨到另一侧选目标地点曲。门房仍**不额外显示地点牌**，地点显示独立。
- **缓存与存档**：`$D7CA` 由旧未用字节记录最近 Gold 场景，不变更后续 WRAM/SRAM 地址或存档长度；跨不同 Gold 场景（即使同 RBY ID）仅在 GSC/GSC+C/RND 且播放地图 BGM 时清除旧原曲缓存。RND **不在进门/地图载入时主动抽曲**，只在真正启动新曲时重抽；RBY/RBY+C 不被强制切换。切回关都清除场景标识并在相应模式下恢复正常选曲。
- **交付和验收边界**：本轮静态测试与补丁回放不等于 ROM 通过。AI 不编译 ROM、Commit 或 Push；等待用户本机红蓝 ROM 构建、新 MAP、五种模式、门房两侧进出、Bike Song On/Off、Surf、存读档、关都与渡轮回归。详情 `docs/JOHTO_MUSIC_SCENES_241.md`。

## JSON 合同及生成文件的长期 Git 管理规则（JSON-TRACK-002，2026-10-29）

- 遵循用户提供的旧 `NPC-5.62.243` 参考分支：**禁止使用根目录全局 `*.json` 忽略规则**，也不再依赖为每个源 JSON 单独写 `!path.json`。新地图合同、审计配置、可复现的资源清单等源 JSON 默认必须能被 Git 发现。
- 只对约定的临时输出目录进行目录级忽略：`extras/**/*.json`、`tools/generated_reports/**/*.json`、`tools/cache/**/*.json`；需保存到 Git 的来源文件、登记清单不得写进这些目录。其它转换输出优先放项目外隔离目录。
- 后续改工具或添加新的 JSON 时，运行 `python -m unittest discover -s tools/tests -p test_gitignore_json_policy.py`，并用 `git status --short`／`git check-ignore -v --no-index <path>` 核对新增源文件。Git 默认可发现不等于已加入索引，仍需由用户决定 Git Commit／Push。
- 已经存在的 `tools/johto_pilot_door_contracts.json` 原样保留，不重复以新增文件补丁创建。

## P6-DOC-001 / PAL-5.62.239 — 清理模式 A 的执行边界（2026-10-28）

- 最新用户 ZIP 真实 HEAD 为 P5 `5c41a696...`，当前 `.239` 源码带未提交修改。正式清理采用**模式 A，功能与工具两个 Git 提交**；用户自行检查真实 Git 状态并 Commit/Push。此次清理不修改游戏可运行 ASM、不改变版本及音乐设置。
- 当前 ZIP 包含原先因 `.gitignore` 忽略而没有进入 Worktree Patch 的门房合同 JSON；文件内容已核验。本次清理增量只调整 `.gitignore` 精确例外及维护文档、移除旧版临时修复文件，**不含新的 JSON 添加操作**。从 P5 HEAD 的完整恢复补丁仍包含 JSON 新建，以便干净仓库恢复。
- 按模式 A 交付增量、工具反向隔离、P5 基线全量三份补丁和功能/工具两份完整提交日志。工具隔离补丁会暂时撤回工具文件，包括已存在的 JSON；操作前应备份该 JSON，并且不能同时与全量补丁叠加。
- 用户反馈门房主路径已可进出，尚未逐项覆盖所有条件。音乐模式和门房来源继承的现存问题留到下一轮独立修复，不在本次提交日志中写成通过。

## P5-DOC-008 / PAL-5.62.233 — 城都底层与两条道路累计验收收口（2026-10-28）

- **本轮 Git 基线**：`常规功能备份`，用户 P4 导出 HEAD `6e65ad26b14822a53128aefd5a3307fc6faeb46d`，游戏正式版 `PAL-5.62.230`。ZIP 不含 `.git`；这是导出元数据，用户提交前应再检查本机 `git rev-parse HEAD`、分支及暂存区。
- **本轮未提交范围**：P5-FRAMEWORK-001（地区感知四方向连接、地图属性/Town Map/音乐映射、完整地图名牌 ID、fail-closed 登记式 Warp）及 Route30 ID3、Route31 ID4（Gold 原始块与运行块、资源/Header/连接条带、封闭边界、跳崖和路牌）；保留既有的五张户外地图和关都编号。此前 `.231`、`.232`、`.233` 均未获得独立 Git Commit 确认。
- **模式 B 单笔功能提交**：从最近已确认的 P4 HEAD 到最终 `.233` 收口，未更改 `tools/`、离线审计程序或工具测试；本轮交付仅一份 ZIP，内含清理增量（已应用 P5-ROUTE31-002 修复后的 `.233` → 收口状态）、累计全量（P4 HEAD → 收口状态）、一份完整拟提交日志。二补丁互斥，禁止叠加。
- **实际验收**：用户报告五张地图走过、30↔31 连接处未见树林残影、跳崖正常；正式红蓝 MAP 有对应活动 Header/资源/连接符号，ROM0 各余594B，Bank `$1C` 红版余0B／蓝版余39B。曾出现 Route30 双向 Header 33B 断言失败；已补漏字节、保留34B ASSERT，并据最终用户构建和跑图记录收口。
- **未覆盖**：城都室内 Warp 目前无实际登记；门房/洞穴多 Tileset、所有未激活地图、全部旧存档及关都综合回归不因本次五图验收自动通过。静态检查、用户 MAP、用户手机反馈分别记录，不互相冒充。
- **后续提交节奏**：这次把已经累积、未提交的 P5 框架和两条道路一次收口，是过渡性累计提交；今后优先每批一两张相邻地图，验收通过就及时提交，避免长期累积。正式版本 `PAL-5.62.230 -> PAL-5.62.233`；测试功能没有变化，不在本笔日志中列出测试版本。用户自行 Commit/Push。

---

## P4-DOC-007 / PAL-5.62.230 — 城都阶段2验收收口（2026-10-27）

- **最新项目 ZIP 基线**：分支 `常规功能备份`，导出 HEAD `8c1789757f529de6eeb43de17b9b2d3e3eb8646a`（已提交的 P3 / `PAL-5.62.224`）。P4-001～P4-006 为其后的累计未提交功能与文档修改。本次清理**只更改四份长期维护文档**，正式 PAL 仍 `PAL-5.62.230`；TEST 代码及版本未动。
- **验收证据**：用户先前确认吉花市↔29号道路可走、P4-004 城都飞行和普通地图位置正常、P4-006 Bike Song Off 上下车不重播音乐；既有渡轮、跳崖和显示反馈为此前阶段实测。未在本环境重新编译/链接 ROM，尚无 P4-006 新红蓝 MAP、各音乐模式的完整矩阵、全部存读档/关都回归证明。
- **模式 B 单提交**：相对该 HEAD 的累计差异无 `tools/`、离线脚本或独立审计工具变更；游戏内 `scripts/*.asm` 如有改动仍属于功能代码。清理增量基于已应用 P4-006 → 文档收口；累计全量基于已确认 HEAD → 收口，两份互斥。ZIP 内另附一份 `commit-message.txt`。
- **范围边界**：Johto 新稳定编号 0／1／2 已激活，剩余编号仅登记不开放。到访解锁 Fly 的11条预登记项不能绕过活动 Header 安全门禁；剧情/野怪/昼夜/原版 NPC 及后续地图留待下一批。用户自行 Git Commit/Push；下一阶段须用后续新导出重新核对 HEAD。

---

## P3-DOC-006 / TEST-231 — 首批城都两地图收口（2026-10-27）

- 当前确认基线为干净 P2 HEAD `495b7dc86ff6cbed5ed80483d1e8488dcb0e70bf`（`PAL-5.62.219 / TEST-226`）；P3-001～005 累计到 `PAL-5.62.224 / TEST-231`，尚无后续已提交新 HEAD 的资料。
- 收到用户 TEST-231 普通地图配色通过反馈；本次只收口 `TODO.md`、`docs/JOHTO_MIGRATION.md`、`PROJECT_DELIVERY_RULES.md` 和 `RPP_DEVELOPMENT_PITFALLS.md`。不改 ASM、图像、战斗、Wild、骑行、游戏显示版本与 tools/，采用模式 B 单提交。
- 清理增量从 TEST-231 已应用源码 → 文档收口后；累计全量从上述 P2 HEAD → P3-DOC-006，二者择一。ZIP 同时包含一份完整拟提交日志，不提交或推送 Git。
- TEST-231 本机截图支持当前 Route29 的 Town Map 颜色通过；用户先前反馈飞行、轮船、跳崖、人物正常。不冒称当前旧 MAP 是 TEST-231 重链接结果，不擅自升级其它测试范围。保留自行车／全部 Fly 解锁／剧情／遭遇有意后置。

---

## PAL-5.62.219 / TEST-226 — 城都 P2 底座验收清理与提交边界（2026-10-27）

- **准确基线**：本次用户主项目 ZIP 的导出记录为分支 `常规功能备份`、HEAD `7c3040b601a221419a50c9bcf572ab2446b6385c`（P1 已提交）+ 未提交的 P2-001～P2-006 Worktree；ZIP 不含 `.git`，不能视作本环境执行的 `git status`。
- **清理范围**：保留 222 固定城都 ID、安全活动槽位/Header/Bank 解析、地区保存兼容、Gold 若叶镇/29 号道路源资源及候选运行数据、Tileset 加载迁移、P2-006 palette 赋值表/集合补齐与长度断言。P2-005D 的 B+SELECT 临时入口与强制激活失败方案不纳入；城都活动地图数量仍为 0。
- **模式 B，单提交**：累计差异未涉及 `tools/` 或独立测试审计脚本。清理增量是当前 `PAL-5.62.219 / TEST-226` 工作区 → 文档收口后的同版状态；累计全量是 HEAD `7c3040b6...` → 收口状态。两份只能择一应用，ZIP 同带一份拟提交日志。
- **已有证据**：用户较早反馈 P2-003 存读档及 P2-005B 关都地图回归正常；当前导出附带正式红蓝 TEST-226 MAP，但本次清理未自行链接 ROM，未实机验证 P2-006 修复乱码或城都可进入。提交时如实注明该边界，并由用户按项目习惯自行编译/MAP 核验与 Git Commit/Push。
- **完成定义**：此笔最多作为 P2 地图底层架构阶段收口，不能声称整个城都通用运行框架、首两张地图双向连接及可玩验收完成。继续保留原项目所有空间、交接和地图审计门禁。

---

## ROM-5.62.211 / TEST-218 — P1 ROM0 清理与提交边界（2026-10-27）

- 清理基线：`TEST-217.zip` 的干净导出 HEAD `486c89c4a032473306267e95d5865149fc0b12a6`，无 `.git`；P1-001 已交付并有后续正式红蓝 MAP。未收到 Git Commit 成功确认，不能把这次清理当作已提交的新 HEAD。
- 变更内容：ROM 扩至 2MB；248 项关都 Header 指针表迁入 Bank `$40` 并增加跨 Bank 查表入口；未引入城都地图或新旧地图编号兼容代码。
- MAP 与回归：正式红蓝各 824B ROM0 空闲，已报告 PC 中心、山洞、普通房屋进出及存读档正常。Fly/跨图边界、测试红蓝 MAP 及 ROM 文件头仍未单独验收。
- 正式清理采用**模式 B**：P1-001 工作区 → 清理完成的文档增量、从上述干净 HEAD → 清理完成的累计全量以及一份精简功能提交日志，三文件单 ZIP。两份补丁互斥，不执行 Git Commit/Push。

---

## TRF-5.62.210 / TEST-217 — DOC-218 正式清理基线与提交边界（2026-10-25）

- **新确认的 Git 基线**：用户上传干净 `TEST-215.zip`，导出记录 HEAD `92ac347531c3fe2f72597a60d91d24b7dd2e9aa2`、分支 `常规功能备份`；包内历史显示 TEST-215 已提交。该导出不含 `.git`，不声称本环境执行 `git status`。此前 `eae3e430…` 是已提交的更早历史，不能重复纳入本次提交说明。
- **提交差异**：从 HEAD `92ac3475…` 到当前清理状态的正式 `TRF-5.62.210` 成功变身清理旧 Disable 两字段，以及独立 TEST-216～217 测试菜单新增 16–21、16/17 双字段判定、文档与验收记录。`DOC-218` 为纯文档清理，不再修改 ASM／正式或测试 ROM 版本。
- **验收范围**：TEST-216 用户 16/17/18 主路径可见符合；TEST217.mp4 的 19/20 正常单招 Struggle 通过，21 真实 Disable 施加后禁用的是敌方 `Disable`（不是 `Tackle`）。05/09 既有野生敌方 PP=0 夹具不稳定仍未修。严格区分录像观察、静态审查与未完成 ROM/Link/MAP。
- **三件套模式 A**：交付 `TEST217→DOC218` 文档清理增量、从干净 HEAD `92ac3475…` 到 DOC218 的累计全量及含两份拟提交日志的合集 ZIP；另提供测试工具反向隔离补丁，用户可先提交正式功能，再恢复测试工具提交第二笔。增量与累计全量不可叠加。所有日志按真实 HEAD 至最终状态写，不重复历史已提交 TRF-209/TEST-215。
- **禁止 AI 自行 Commit/Push/编译 ROM**：用户在本地确认准确 HEAD、源码状态、四目标构建／MAP 后自行提交；没有用户确认的新提交不能当成下一轮基线。

---

# 项目补丁交付与提交日志规范（常规功能备份分支）

> **长期适用，供以后每个新窗口直接读取。** 本文件属于项目源码目录，必须随正式补丁纳入仓库。用户随 ZIP 导出的 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 包含完整项目要求；该目录是自动生成的辅助资料，**不能只修改它来保存长期规则**。有其他项目约束时同时遵守原项目要求，不以本文件覆盖已有空间、编译、测试与 Git 规则。

## 项目资料优先级与缺失资料处理（用户新增长期要求）

- **修改本项目时，必须优先使用用户上传的项目 ZIP、准确基线补丁和用户提供的参考资料。若压缩包缺失、无法读取、版本不确定，或完成修改必需的参考资料不齐，立即暂停相关修改，直接向用户索取准确项目 ZIP／资料；不得擅自去 GitHub、网页、公开仓库或其他网络来源补找替代品。**
- 如果已有旧 ZIP + 用户提供且可验证的连续补丁能精确还原最新工作区，可以先使用，不必重复要求上传；如果无法证明一致性，必须询问，不猜基线。不因远端仓库存在而视其为最新本地代码。
- 这一条优先约束包括后续窗口、新人交接、审查和生成补丁的流程；资料不足时明确指出缺口，不提交未经核对源码的猜测补丁。

## 交付阶段区分：功能待验只出补丁；用户要求验收清理三件套时必须附提交日志

1. **增量补丁（`.patch`）**：基于上一轮已经交付的补丁状态；给出精确的前置补丁编号／版本。若上一轮是否应用不确定，写明依赖关系；**不能默认为 Git 已提交**。
2. **全量补丁（`.patch`）**：基于用户本轮提供的原始项目 ZIP，涵盖从该 ZIP 至当前目标状态的累计修改；写清 ZIP 的版本／HEAD。
3. **合集 ZIP（`.zip`）**：包含以上两份补丁；在用户要求验收清理三件套／准备提交时，**还必须包含 `commit-message.txt`**。文件名和补丁编号与交付链接一致。功能刚交付、尚待用户验收时，不要擅自写提交日志。
4. **提交日志（`.txt` + 聊天内可复制文本）**：当用户明确要求**验收清理三件套、提交收口、准备 Git 提交或直接写日志**时，必须完成；以最近实际已提交 HEAD 至最终清理状态的累计差异为依据，附独立链接、ZIP 内副本和聊天正文。不能把末轮纯文档增量的 121→121 当成正式日志跨度；尚未验收的功能开发阶段不得自行提前写日志。

## 用户要求验收清理三件套或提交时的日志写法与基线状态

- 参考 `RPP_PROJECT_CONTEXT/patches/individual/` 中的历史 Commit 标题及描述，格式如 `feat(dex): ...`、`docs(project): ...`，按本次实际修改主题选用；日志包含修改项、检验结论／未验收项及 `Version: 原版本 -> 新版本`。
- **用户现行提交习惯（2026-10-15 确认）：每个已收口版本均由用户自行 Git Commit；后续每版的清理提交日志只写该版本相对上版的内容，不重复前版已提交功能。仅在用户特别说明某一版未提交时，才累计包含那些未提交版本。**这个约定不等于核实远端 Push 或具体 HEAD；如后续 ZIP 的实际差异与所述基线冲突，先重新核对，不虚构提交哈希。
- 累积未提交的 S1、清理、规则补丁时，若用户尚未确认 Git 提交，**一份拟提交日志应覆盖从最近已确认 Git 基线到目标状态的全部未提交修改**，不能只写最后一次文档清理，也不能虚构中间提交。
- **仅用户明确告知已执行 Git Commit，并确认提交点后**，才把该提交作为后续日志及补丁的 Git 基线。交付、测试、生成日志 ≠ 已提交。禁止 AI 自行 Commit、Push。
- 即使只是维护文档、验收清理而没有 ROM 行为改动，也要提供三件套；**用户提出验收清理三件套时必须附提交日志**，但单纯开发中间版、尚待验收的功能补丁不主动预写。可保留游戏内版本不变；待用户明确要求时，再于提交日志中说明版本未变化。功能改动的游戏可见版本按项目现有约定更新，勿批量改旧注释以凑版本。

## 提交日志语言与历史风格（强制）

- Git 提交标题采用项目历史的 Conventional Commit 格式：类型／作用域前缀保留英文，例如 `feat(johto):`、`fix(johto):`、`test(tool):`；**标题的实际修改说明使用中文，提交正文也使用中文**。技术标识、文件名、命令、API、曲目名及测试工具名保留其原文。
- 不得擅自把提交标题和正文整体改成英文。生成日志前，必须先查看用户项目中 `RPP_PROJECT_CONTEXT/patches/individual/` 的真实历史提交；若历史提交标题为英文前缀加中文说明，应保持一致。
- 双提交的两份日志都遵守此规则；日志需简洁、准确地记录本笔真实差异、根因／修复、实际检查、用户实测范围和未验证边界。

## 交付前校验与最小测试

- 增量／全量各自从准确基线做正向和反向补丁检查，验证完整文件字节、路径、权限（含 `100644/100755`）及非预期改动。对 ASM 修改做符号完整性、保存区与 MAP 空间检查，遵守不由 AI 编译 ROM 的要求。
- 每次交付在聊天中写明本阶段实际完成、待完成及**最小测试范围**，不得把静态检查说成游戏运行验证；测试反馈只支持用户实际描述的场景。
- 补丁编号每轮不同，文件名以主题开头，不交付完整项目源码 ZIP。ZIP 中日志不是源码提交的一部分；项目长期规则必须体现在本项目可纳入 Git 的文件中。
- **功能测试完成后进入提交流程，必须先做验收收口清理**：核对用户实际反馈、代码审查结果与尚未测试的边界；更新项目 `TODO.md`、当前专项文档和项目基线记录；必要时整理可复用的开发陷阱；再以更新后的源码状态重新生成并校验增量、全量、合集 ZIP。**用户提出验收清理三件套，就视为已经明确要求提交日志**；此时根据届时真实 Git 基线生成累计提交日志，与两份重生补丁共同封装。**只改 ZIP 内的附带文本、不更新项目文档和两份补丁，不能算完成验收清理。** 即使游戏 ASM 与可见版本号不变，文档新增差异也必须进入正式补丁。

## 历史基线与验收记录（2026-10-12；以下为旧阶段归档，当前基线见最下方 121 记录）

- 本轮最初提供的原始项目 ZIP：`ANIM-5.62.113` / HEAD `a9440aca`；累计全量补丁始终从这份 ZIP 生成。旧版原始代码／文件不因仅更新提交日志而改变。
- 用户已明确确认 `DEX-5.62.114` 和 `DEX-5.62.115` **已 Git 提交**。最近一次**已确认提交的版本**为 `DEX-5.62.115`；未收到提交哈希，不虚构哈希。
- `DEX-5.62.116`：野外／训练师遭遇独立形态 Seen 登记，用户已测试，未独立确认 Git 提交。
- `DEX-5.62.117`：增加成功野外捕获形态 Owned、已见形态选择与切换、当前形态资料权限。用户已实测普通／阿罗拉小拉达分别发现与捕获、跨波波及伽勒尔蛇纹熊的详情切换，并未见形态串位。对审查提出的 `ret`、`wPokedexViewForm`、`D` 寄存器三个问题进行了静态复核，未发现确定错误。**只代表上述范围内的验收，不代表全部获得入口或直接入箱已实测。**
- 用户已要求为 `DEX-5.62.117` 走提交流程，但**尚未明确报告本次 Commit 已执行成功**；在收到这一确认前，Git 基线仍为 `DEX-5.62.115`。本次拟提交日志覆盖 `DEX-5.62.115 -> DEX-5.62.117`，包含 S2-A、可见解锁及本次验收文档清理。
- 本次清理增量是纯文档变更，前置是**已交付并应用的 DEX-5.62.117 功能补丁**；全量仍从 `ANIM-5.62.113` 累积至清理后的 5.62.117。游戏版本号、ASM、PAL、地图、物种总数均不改。
- 后续剩余：赠送／进化／交换独立获得记录、精灵球部分／全部形态收集显示、地区形态研究统计；目前登记 42 条地区形态并非最终名单，形态槽位容量 128、已分配身份位 80 个，未来新形态保持已分配编号不变。旧存档迁移不在项目修改阶段考虑范围内。


## 新项目 ZIP 基线补充（2026-10-13；不改写上方历史交付记录）

- 本次新导出 ZIP 为 `DEX-5.62.117` 干净 HEAD 源码；`RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt` 明示分支 `常规功能备份`，HEAD `5abf1cf0b57fa34a0d0de74279dfa973ce82c78d`，该条 117 Commit 记录为“未 Push”。ZIP 不含 `.git`，故这里记录的是导出元数据，**不是在本环境执行 `git status` 的证明**。
- `DEX-5.62.118` 的增量与本轮全量**都**以该新 ZIP 为基线；这是本轮新的独立原始 ZIP，不沿用先前 `5.62.113` 全量补丁起点。增量／全量仍各自独立验证。收到用户明确的新 Commit／Push 确认前，不把 118 写成已提交。
- 118 本次仅处理列表精灵球形态收集状态；赠送／进化／交换、地区研究统计以及未实测的满队入箱均保留其现有状态，不假定已验收。若用户随后反馈游戏实测成功，进入正式提交收口前仍需记录真实测试结果并按三件套同步更新文档。

## 119 修复补丁基线与验收状态（2026-10-13）

- `DEX-5.62.118/S4-001` 已交付、用户执行编译到链接阶段，但报 `RegionalDexOwnedAction.missing` 未定义；**118 未通过链接，不得声称本阶段编译成功或实机验收通过**。
- `DEX-5.62.119/S4-002` 的增量严格基于已经应用 S4-001 的 118 源码状态，全量以本次 `5abf1cf0` 的干净 117 ZIP 为起点并包含 S4-001 与 S4-002 两轮改动。两份补丁**不能叠加应用**。
- 本轮修复局部标签作用域及普通物种 Owned 回退检查传参，增加可复用的 RGBDS 标签／远调用寄存器陷阱；未变更形态身份、存档、配色设计与物种计数。只要用户尚未明确确认 119 Commit，就保持其为待提交状态。

## 119 用户实测与后续待办整理（2026-10-13；仅文档变更）

- 用户反馈 119 主要游戏功能可运行：普通波波彩球、单独捕获阿罗拉小拉达灰球、两种蛇纹熊全部捕获彩球；满队捕获并直接入 PC 后图鉴更新，上下切换正常。此反馈支持这些路径的实机验收，不自动代表全部刷新入口、更多地区形态或全部 ROM 版本通过。
- 野外遇敌 HUD 小灰球现依物种级 Owned，不符合用户新增的按**当前敌方具体形态是否已捕获**显示灰球／不显示球的要求；暂不更改小球尺寸、图块或颜色。第二种蛇纹熊捕获不再弹出完整图鉴，现有代码基于物种首次捕获判断，是否需要每个首次捕获形态均弹出尚未决定。
- 用户重新指定图鉴详情按键目标：START 向后切换已见地区形态、SELECT 查看当前宝可梦背面。此前正背图功能暂缓记录以新 TODO 为准；不能影响图鉴列表的现有 START／SELECT 功能。详见 `TODO.md` 与 `docs/REGIONAL_DEX_114_STAGES.md`。
- 本轮 **DOC-119-003** 只清理 119 验收记录与新增 TODO，不改 ASM／游戏可见版本。自 `S4-002` 应用后的 119 文件状态出发生成文档增量；自用户提供的 117/HEAD `5abf1cf0` 项目 ZIP 出发生成累计全量。两份只能择其一；尚无用户确认 119 Git Commit。

## 120 S5 敌方 HUD 形态捕获标记（2026-10-13；交付时待验，现已有用户核心实测）

- 源码继续以用户 ZIP `DEX-5.62.117 / HEAD 5abf1cf0` 及已交付 `S4-001`、`S4-002`、`DOC-003` 的精确状态作为本轮基线；未获新的 Git Commit 确认，不假定 119 已提交。
- `DEX-5.62.120/S5-004` 只调整野外遭遇 HUD 的已捕获小灰球是否显示：通过原始 Species2 + 锁定的野外形态 marker 检查具体形态 Owned；未捕获时清旧球；没有地区身份的普通物种仍回退物种级位。原 `$E9` 图块、尺寸、PAL、图鉴列表三态、208 物种计数和存档结构不变。
- 当时尚无最新项目 ZIP 的提交确认，曾按旧 117 基线规划未来提交日志；**该历史计划已被后续用户上传 ZIP 中的 119 HEAD `89694af4` 更新，不能再作为当前日志跨度**。增量补丁仅覆盖 `DEX-5.62.119 + DOC-003 → 120`。用户侧 ROM 编译与实机测试均未由 AI 执行。

## 121 S6 源码基线及验收边界（2026-10-13）

- 用户本次新传 ZIP 文件名含 `119`，但 `data/game_version.asm` 实际是 `DEX-5.62.120`。`RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt` 记录 HEAD `89694af4d11d3e7d706a2fd91fddc90030c7ecf4`（119 的 Git Commit），并有未提交 120 HUD 工作区修改。增量／基于此项目 ZIP 的全量必须以**实际 120 文件状态**为前置，不能重做或覆盖已经实测正确的 HUD 改动。
- 最新导出记录中最后一个实际 Git Commit 为 `DEX-5.62.119 / 89694af4`，后续 120 与 121 的代码交付、实机验证都不自动变为 Git 提交。**只有用户明确要求时**，才以届时确认的 HEAD 和累计差异制作正式提交日志，不能把功能待验或文档清理当成提交请求。
- 121 不改变身流程；120 野外 HUD 小球已由用户反馈通过独立形态测试。此次只要求首次捕获另一形态弹出正确图鉴及重复捕获不弹的最小实测，不重复要求旧版变身、PC 入箱、S4 彩球的整套回归。

## 121 S6 用户验收与 DOC-006 清理（2026-10-13；纯文档补丁）

- 用户已确认 `DEX-5.62.120/S5-004` 野外遇敌 HUD 的小灰球按实际普通／地区形态独立判断正确；`DEX-5.62.121/S6-005` 新增的“捕获此前未 Owned 的另一形态后，能够自动进入图鉴”也已由用户实际游戏验证通过。此次验收结论只覆盖用户明确反馈的核心场景，不能据此宣称**重复捕获已 Owned 的同形态一定不再弹窗**、所有捕获顺序／形态图鉴页面以及全部 ROM 版本已经逐一验证。
- 以前已确认的变身、图鉴灰／彩球、满队直接入箱等功能，此轮 121 没有修改它们的执行路径；没有回归信号时不重复要求用户专门实测。
- 本轮 `DOC-006` **只整理项目规则、TODO 和专项验收说明**，不修改任何 ASM、图像、PAL、存档位表、游戏版本或 Git 提交状态。游戏继续显示 `DEX-5.62.121`。
- 文档增量补丁从已应用 `S6-005` 的 121 文件状态开始；累计全量补丁从用户最近上传 ZIP 的**实际 `DEX-5.62.120` 工作区**开始，累计包括 `S6-005` 和本次 DOC-006 清理。该 ZIP 文件名含 119 不代表文件状态是 119。两份补丁择一应用，不能叠加。
- **最新澄清：功能未验收时不能擅自写日志；用户要求“清理三件套”就必须同时写完整 Git 提交日志并放入合集 ZIP，日志覆盖最近实际已提交 HEAD 至最终清理状态的全部未提交改动。** 上方含“每轮日志”字样的旧阶段说明是历史规则，均以本节和文件顶部的最新交付规范为准。

## 121 DOC-007 验收清理日志收口纠正（2026-10-13）

- 用户确认上一版 DOC-006 清理三件套遗漏提交日志，属于交付错误；**请求清理三件套本身即包含提交日志要求**，并不与“开发尚待验收时不可提前写日志”相矛盾。
- 本轮只修正项目交付规则和专项文档的错误描述、补齐日志及重新生成补丁，不改 ASM、游戏数据或版本。当前源代码状态仍为 `DEX-5.62.121`；提交日志基线为最新导出确认为已提交的 `DEX-5.62.119 / 89694af4`，而非 DOC-007 文档增量的 121→121。
- 主要文档增量基于已应用 S6-005、尚未应用 DOC-006 的 121 文件状态；如已经应用 DOC-006，则改用 DOC-006→DOC-007 的额外修正规则补丁。全量仍基于本轮用户上传 ZIP 的实际 120 Worktree；同时另附 119 HEAD→121 的累计补丁便于核对 Git 提交跨度。


## DEX-5.62.122 开发基线补充（S7-001；待实测，不是 Git 提交）

- 新上传项目 ZIP 内的 `data/game_version.asm` 为 `DEX-5.62.121`，`RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt` 明示干净 HEAD `0ce0b96768ce88911828c0973fb8641eee84adde`、无未提交 Patch。该基线**覆盖旧文档中“仅 119 已提交”的历史状态**；ZIP 没有 `.git`，不能将导出记录写作本环境执行 `git status` 的结果。
- 本阶段进行详情 START 后一已 Seen 形态、SELECT 当前形态正背切换，目标版本 `DEX-5.62.122`；同轮增量与本次 ZIP 全量都以其真实 121 文件状态为前置，不能重复覆盖已经提交的 120/121 功能。
- 用户此轮只说继续开发，**没有要求验收清理／提交日志**。只交付待验收补丁两份与合集 ZIP，不预写 Git Commit 日志。待用户实测并要求验收清理三件套时，再更新验收状态并正式提供日志。


## DEX-5.62.123 / S7-002 补修与当前有效约束（2026-10-13）

- DEX-5.62.122/S7-001 已被用户实测发现 SELECT 背图切换后偶发画面空白／花屏，不能写成验收通过或已提交。用户要求背面朝向在 START、上下物种切换和退出/重新进入图鉴之间保持，游戏重启默认为正面；122 与 123 应在修复并验收后统一提交。
- 123 的增量以已应用 S7-001 的 122 文件状态为准确前置；累计全量仍以最新用户确认的原始干净 121 / HEAD `0ce0b967` 项目 ZIP 为基线。日志只有在用户要求验收清理三件套时产生，当前不提前制作。
- 123 不改变存档字段/地区形态身份/配色资源、变身/捕获/PC/HUD 等既有功能。对旧版用户已验收路径，不无故要求重复整套回归。


## DEX-5.62.124 / S7-003 开发交付边界（2026-10-13）

- 基于尚未提交的 123 / S7-002 增量，或基于干净 121 / HEAD `0ce0b967` 的 122+123+124 累计全量；不可重复叠加两种补丁。124 仅改图鉴 PAL 与图片上传的先后次序以防止中途彩色 PAL 提前暴露半成品图块；没有改独立 Seen／Owned、变身、地区图鉴球和 PC。
- 未经 ROM 编译与实测，不能宣称花屏已经验收解决。图像重绘过程可能出现白色遮罩，而不应与残缺图块混为同一验收结论。开发阶段不生成 Git 提交日志，用户要求正式验收清理三件套时再生成累计日志。

## DEX-5.62.124 / S7 验收清理基线（2026-10-13）

- 用户本轮上传 `DEX-5.62.124.patch`，头部标注分支 `常规功能备份` 和 BASE `0ce0b96768ce88911828c0973fb8641eee84adde`。该文件包含 121→124 的完整工作区差异，共 10 个文件，能在此前用户上传的干净 121 ZIP 上正向回放，并能从实际 124 工作树反向回放。用户提供的是 Patch，不是新的 Git HEAD 提交证明。
- 用户实际确认 124 的 SELECT 正反、上下更换物种、START 切换地区形态均可正常使用，原先报告的图像花屏未在本轮反馈中再出现。此处不延伸宣称另一种 ROM 模式、重启偏好等未经专项测试的路径已通过。122/123 是同一轮功能中间版本，不需要独立 Git 提交。
- 自审发现前次 S7-003 交付中，名为“121→124 全量”的文件实际上只有 123→124 的 5 个文件改动，**不能再当作从 121 出发的完整补丁**。本次正式合集重新以用户上传的完整 10 文件 Patch 为依据制作累计全量，并通过正反向及字节/权限验证。严禁沿用旧误标的全量文件。
- 本次正式验收清理增量仅修改 `PROJECT_DELIVERY_RULES.md`、`TODO.md`、`docs/REGIONAL_DEX_114_STAGES.md`、`RPP_DEVELOPMENT_PITFALLS.md`；ASM、游戏版本 `DEX-5.62.124`、PAL、存档与固定地区形态 ID 不变。提交日志严格采用最新已提交的 121 HEAD → 清理后的 124，且在 ZIP 与聊天正文同时提供；AI 不替用户编译 ROM、Commit 或 Push。


## DEX-5.62.127 / S8-003（外部捕获图鉴 A 两页；开发阶段）

- 以前 126 的外部图鉴临时 SELECT 正反切换由本轮新需求替代：首次捕获页 1 正面，第一次 A 进入页 2 背面，第二次 A 退出；B 提前退出，SELECT／START 无额外动作。该版本只改外部图鉴输入及页面/背图切换，不修改 StatusScreen、内部图鉴已验收的正背和形态循环。
- 继续依照固定基线生成 126→127 增量、121/HEAD `0ce0b967` →127 累计全量与无日志合集。仅当用户要求验收清理三件套时再生成提交日志；本轮不得声称已链接或实测通过。


## DEX-5.62.128 / S8-004 用户最终范围与清理提交（2026-10-13）

- 用户明确取消 125～127 首次捕获自动图鉴的所有正／背面扩展，恢复 124 原外部描述 `TextCommandProcessor` / A/B 路径；**不能回退 121 的逐形态首次捕获弹出**，也不能触碰 124 内部图鉴的记忆式正背面浏览。
- Party、战斗 Party 和 Bill's PC 存取详情继续使用 126 修复后的共享 StatusScreen SELECT 临时正背切换及 UP/DOWN 保持状态；不要把这部分一并撤销，或为捕获弹窗重写它。临时 WRAM 仅用于 Party／PC。
- 用户要求“清理三件套”，**必须**附 Git 提交日志 TXT、ZIP 副本和可复制正文。127→128 增量只对准确 127 源码；累计全量和提交日志从最近可核实的干净 121/HEAD `0ce0b967` 到最终 128。未经提供新的已提交 HEAD，不自行声称 124/127 已 Commit；如果用户后来实际提交了 124，应据新确认的 HEAD 重建提交跨度。
- 静态检验和正反向补丁验证不等于 ROM 链接或 128 实机验收。用户曾证明 125 三个 Party／PC 入口能切换，126 修复后撕裂是否消失未收到独立确认；不得把“保留现状”写成“所有显示路径已经验收”。


## DEX-5.62.129 / S9-001 新提交基线（2026-10-13）

- 用户明确确认 128 已执行 Git 提交；新版本开发从 `DEX-5.62.128` 源码状态出发，不再将 121→128 的中间补丁列入下次提交说明。用户暂未提供 128 的提交哈希，不自行编造；本次增量从已验收清理的 128 文件状态出发，累计全量仍按本次可复原的最初干净项目 ZIP 121/HEAD `0ce0b967` 的准确内容生成，二者只应用一份。
- **正式 Git 提交日志必须简短、面向最终提交状态**：只写本次提交实际保留的代码／行为、必要边界及版本跨度。不要罗列本地试验、已撤销的中间版本与反复修正的临时过程；用户要求验收清理三件套后再生成日志，功能待验阶段不预写。
- S9 为赠送、进化、交换实际成功获得渠道的独立形态 Seen／Owned，复用原存档位与已有身份表，不改捕获、UI、配色或通信协议；不能把静态／补丁回放代替 ROM 链接和游戏实测。


## DEX-5.62.129 / S9 验收收口（2026-10-13）

- 用户确认赠送／领取、成功进化和 NPC 交换三个获得渠道的专项实测均正常，且 TEST-002／TEST-003 已全部反向撤销。通信交换双端、赠送箱满边界及其他来源未单独验收，不扩写结论。
- 本次 DOC-004 只清理维护记录，游戏版本保留 `DEX-5.62.129`；正式累计全量按 128 已提交基线 `584b1ba896dea5e2f630d9ebaf9b16399866b712` → 129，文档增量仅针对已应用 S9-001 的 129 工作区。
- 正式提交日志只写最终保留的获得登记功能、三项实测及尚未覆盖的通信交换，不罗列本地临时测试过程；不执行 ROM 编译、Git Commit 或 Push。


## S10 / DEX-5.62.130 源码交付基线

- 用户上传的最新项目 ZIP 的游戏版本为 `DEX-5.62.129`；`RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt` 记录干净 HEAD `88853cab9961eef6a37f08cfdfe8e898a52da14a`，无未提交 Patch；ZIP 不含 `.git`，这不是本环境运行 `git status` 的结果。130 的增量和本轮该 ZIP 的全量均从同一准确 129 状态产生，不能重复叠加。
- 130 开发阶段仅交付增量、全量、合集 ZIP 及应用/测试说明；用户要求验收清理三件套时才另附**简短、只写最终实际改动**的 Git 提交日志。AI 不执行 ROM 编译、Commit/Push；补丁回放不代表链接或实测成功。


## DEX-5.62.131 / S10-DOC-003 定版清理与提交基线（2026-10-13）

- 用户明确选择以 `DEX-5.62.131` 现有功能方案定稿并要求清理三件套；**这是定版／准备提交指示，不是对 131 修复后 ROM 运行成功的实测报告**。130 的 `Seen: 0/42` 后卡住是已报告的问题；131 的 `TX_NUM` 后两处 `text ""` 为源码修复，修复后的博士本人／PC 对话及 Seen／Owned 增减仍待用户验证。
- 本轮 `S10-DOC-003` **仅维护** `TODO.md`、`docs/REGIONAL_DEX_114_STAGES.md`、`PROJECT_DELIVERY_RULES.md`、`RPP_DEVELOPMENT_PITFALLS.md`；不改变 ASM、游戏可见版本 `DEX-5.62.131`、ROM Bank、身份表、存档或旧图鉴评价。S10-001／S10-002 的开发期记录作为历史保留，以本节的交付状态为准。
- 增量补丁从**上一轮已交付并应用 `S10-002` 的 131 工作区**出发，仅包含上述定版文档变化。累计全量从**本轮上传的真实 `DEX-5.62.130` Worktree ZIP** 出发，包括 130→131 的文本修复、版本号和 S10 文档记录，再加本轮清理。两者二选一，不叠加。
- 拟提交 Git 日志覆盖导出信息记录的最新 HEAD `88853cab9961eef6a37f08cfdfe8e898a52da14a`（`DEX-5.62.129`）到最终 `DEX-5.62.131`，包括 130 地区研究统计、131 文本修复及维护记录，而不只写 `131→131` 的文档增量。上传 ZIP 已含 130 未提交修改；**ZIP 基线与 Git HEAD 基线不同**。仅用户之后确认完成 Git Commit 并提供新提交点，才更新未来的 Git 基线。
- 合集 ZIP 必须包含本次增量补丁、累计全量补丁及 `commit-message.txt`，提交日志也提供独立文件和聊天内可复制正文；补丁需验证正反向、逐字节、路径、权限及差异范围。不由 AI 编译 ROM，不执行 Git Commit/Push，静态验证不能冒充 ROM 链接与实机验收。


## INT-5.62.133 / INTRO-DOC-003 定稿验收清理（2026-10-14）

- 以用户这次上传的 `DEX-5.62.131` 干净项目 ZIP／导出 HEAD `ac1612cea3ca0fb9e8c8383ee8ce4d9e4994f15f` 为本次累计全量及拟提交日志起点。先前的 `INT-5.62.132` 与 `INT-5.62.133` 补丁均未获“已 Git Commit”确认，不能擅自转移最近已提交基线。
- 用户明确实测：新游戏前（无 Continue）显示 Mateo 首页；已有 Continue 则跳过 Mateo 首页并保留其他开场。这两条主路径按测试反馈验收；损坏存档、软重启和其他 ROM 模式未经单独实测，不能越界称通过。
- 审查确认：`PlayShootingStar` 只跳过 Mateo 分支；只读存档判断复用玩家名标记和主存档校验和；音频更新期间使用 `wHaltAudio` 防止 SRAM Bank 0 切换，并恢复原值；Bank-switch 返回 Carry 供分支使用。未发现本次已验收主路径需要新增运行逻辑的确定性问题。用户测试不等于本环境执行 ROM 编译或链接。
- 本次 `INTRO-DOC-003` 只清理 `TODO.md`、`docs/INTRO_MATEO_CONTINUE.md`、`RPP_DEVELOPMENT_PITFALLS.md`、本文件及该功能两处 132→133 注释。**未改变功能指令、存档布局或游戏内版本 `INT-5.62.133`**。不顺带实现 START 直接 Continue。
- 正式增量从已应用 `intro-5.62.133-002` 的 133 文件状态出发；正式累计全量从本次 131 ZIP 出发包含 132／133 功能修复及本轮清理；两份择一应用，不叠加。合集 ZIP 内附两补丁及 `commit-message.txt`。拟提交日志覆盖已确认的 131 HEAD → 定稿 133，简述最终保留功能与实际验收／未覆盖边界。用户自行 Commit/Push。
- 补丁应分别正反回放并核验逐字节一致性、权限、路径、汇编符号及逻辑；ZIP 没有 MAP，因此没有实际链接空间结论。AI 不编译 ROM。


## MENU-5.62.137 / MENU-FULL-010 针对用户重新上传 131 ZIP 的基线说明（待游戏验收）

- 当前用户明确撤销旧工作区并重新上传干净 `DEX-5.62.131` 项目 ZIP／导出 HEAD `ac1612cea3ca0fb9e8c8383ee8ce4d9e4994f15f`；上轮 `009` 错误地从 `INT-5.62.133` 起算，不适用于本 ZIP。本次 `010` 累计全量直接从真实 131 文件状态到 `MENU-5.62.137`，补齐 133 Mateo 条件首页功能与 137 菜单优化；新建 `engine/intro_save_check.asm` 和 `docs/INTRO_MATEO_CONTINUE.md`。
- 完整还原 `engine/titlescreen.asm` 原样，保留完整叫声、标题音乐、调色板与轮播时序；菜单按 B 走原 `DisplayTitleScreen`。只加快菜单白屏阶段并缓存 Continue 信息页以减少按 B 闪烁，不加入意外的 `engine/battle/core.asm` 战斗转场试验或导出用的 `RPP_PROJECT_CONTEXT` 元数据。
- 本版只完成静态源码与补丁适用性验证，尚未编译、链接或实机测试 137。没有 MAP 文件，不能宣称链接空间验证通过；目前不生成待提交日志，不执行 Git Commit/Push。


## MENU-5.62.138 / MENU-012 功能开发补丁（待游戏验收）

- 用户将优化时间明确限定为宝可梦完整叫声结束后至主菜单出现的白屏，不要求缩短或删除音效。视频中 137 白屏约 1.25 秒只作为实测基准；代码节省帧数是静态估计，不得写成 138 已实测的秒数。
- 本轮只在 `engine/save.asm` 将 `LoadSAV` 的 `ClearScreen`、`LoadFontTilePatterns`、`LoadTextBoxTilePatterns` 移入 `.badsum`，避免正常有存档时在主菜单必然重载同一套 VRAM 资源。所有 SRAM 校验、加载路径和损坏数据告警保留。`engine/titlescreen.asm` 严格不变；`engine/menu/main_menu.asm` 的 137 Continue B 无闪缓存同样不变。
- 本轮增量以已应用 MENU-5.62.137（011／010，直接来自 131）的工作区为准确前置；累计全量来自用户 3476 文件 `DEX-5.62.131` ZIP／HEAD `ac1612ce`，包含 133 Mateo 与 137 菜单功能及 138 优化，两者择一、不叠加。仍不编译 ROM，不执行 Commit/Push，当前没有 MAP 文件；先待游戏验收，不提交日志。


## MENU-5.62.139 / INTRO-013 正式收口（2026-10-14；准备用户自行 Git 提交）

- 这次用户明确决定 **Mateo Presents 每次启动均显示**，不再针对有 Continue 的存档跳过。该最新选择覆盖 `INT-5.62.133` 的历史条件显示方案；撤销 `PlayShootingStar` 的 `IntroHasContinueSave` 远调用和条件标签，删除无人使用的 `engine/intro_save_check.asm`，同时删除 `main.asm` 对该 ROMX 例程的包含段。标题轮播 `engine/titlescreen.asm`、流星和耿鬼／尼多力诺音效／跳过按键、完整 `PlayCry` 均不更改；不新增 HOME、ROMX 或存档字段。
- 保留 `MENU-5.62.137` 主菜单后台绘制／Continue 信息页返回缓存、防 B 键穿透，和 `MENU-5.62.138` 正常存档路径去除重复图形传输的优化；用户对 138 的白屏加载表示明显改善，但本次 139 恢复 Mateo 尚待重新实测。此前视频对白屏约 1.25→0.83 秒的测量属录屏近似估计，不含宝可梦叫声。损坏存档警告、软复位、跨版本 ROM 等未单独验收。
- 用户指出 GAME FREAK 流星与耿鬼／尼多力诺对战按 A 时偶发音量／声音切换异常，本次**不猜测性修改音频**，仅列下一版单独排查。不得将先前 Crysaudio 通道重叠的静态推断写作已经复现并确认的根因。
- 上次 `138` 为尚未确认 Git 提交的工作区功能补丁；最新可核实干净提交基线仍是用户上传 `DEX-5.62.131` ZIP／HEAD `ac1612cea3ca0fb9e8c8383ee8ce4d9e4994f15f`。本次正式**增量从已应用 `MENU-5.62.138/012` 起**，**累计全量从该干净 131 项目 ZIP 起**；两者择一。ZIP 内应有两份补丁与 `commit-message.txt`，提交日志描述 131→139 的最终实际保留修改，而不是只写 138→139。
- 本轮按“验收清理三件套”更新原生 `TODO.md`、此文件和 `docs/INTRO_MATEO_CONTINUE.md` 后重生补丁并验证；源码 ZIP 无 MAP，本环境不编译、不执行 Commit/Push。139 的 Mateo 常驻及其与主菜单的组合仍须用户完成最小运行检查。


## SFX-5.62.140 / AUDIO-014 开场中断音效独立补丁（待验收）

- 用户明确报告已提交 MENU-5.62.139，此次开发以其完整 139 源码为增量基线；累计全量仍以本对话原始干净 `DEX-5.62.131` ZIP／导出 HEAD `ac1612ce` 为起点。根据要求不擅自 Commit/Push，不在开发待验阶段生成提交日志。
- 仅在 GAME FREAK 流星／耿鬼与尼多力诺开场返回 Carry（中断）时，停止仍活动的 CH5～CH8 音效及对应硬件 DAC，使用可浮动 ROMX 而非在 HOME 增加整段例程。正常播放、音乐总线、标题 `PlayCry`、Mateo、主菜单加载及 Continue B 返回缓存均保留。不在全局 `PlayMusic` 内加入停止所有 SFX 的行为，以免破坏音效叠加的其他场景。
- 符号、补丁正反应用、内容及权限由静态验证；项目无 MAP，不编译/链接，音频瞬断、Music Off/BGM Volume 0 和其他 ROM 变体需要游戏实测。


## SFX-5.62.141 / BATTLE-015 低 HP 战斗音效专项（用户已完成核心实测）

- 用户已确认 140 开场流星／对战按键中断音效问题修复，**未明确确认已 Git 提交 140**，因此 141 的增量基线是已应用 `audio-5.62.140-014` 的源码，不视作新的已提交 HEAD。累计全量仍以用户提供的干净 `DEX-5.62.131` ZIP／导出 HEAD `ac1612ce` 为起点；两份补丁二选一。
- `WaitForSoundToFinish` 的 `Danger` 提前返回会跳过战斗音效衔接。141 只处理 `MoveAnimation` 的两处等待及 `PlayApplyingAttackSound` 的一次等待，不更改全局音频引擎和其他等待。低 HP 路径有 180 帧上限，正常 HP 行为保持，Respect `wSFXDontWait`，不停止正在播放的声道。浮动 ROMX 例程降低紧 Bank `$1E` 的占用。
- **用户确认 141 已实测**：低血量条件下，旧版与新版对照；伏特攻击、电光、撞击和其他普通招式，玩家／敌方双方使用，旧版存在的音效尾音残留在 141 受测场景消失。140 开场按键跳过音效修复先前亦获用户反馈“没问题”。十万伏特、免疫／未命中／多段技能、静音、上限等未获专项实测，不扩大结论。
- **提交及交付**：用户明确表示 139 已提交，但未明确 140 已独立 Git 提交；本次清理日志按 **`MENU-5.62.139 -> SFX-5.62.141`** 覆盖 140 开场音效与 141 战斗音效两项。清理 `DOC-016` 增量以已应用 `SFX-5.62.141/BATTLE-015` 的源码为基线，累计全量以用户原始干净 `DEX-5.62.131` ZIP／HEAD `ac1612ce` 为基线；仅择其一。项目版本保持 141，清理只改 TODO、专项说明、维护规则和新交接文档。AI 不编译／运行 ROM，无 MAP 空间结论，不执行 Git Commit／Push。

## 142 电梯等待清理与 143 训练师倒下音效（2026-10-14；功能交付待验）

- 本轮用户 ZIP 包含 `SFX-5.62.142` 工作区（HEAD `7a89953cdc83b083dcf1be962f428c650fdcc405` 为已记录的 141 提交；142 的 5 文件改动仍为未提交）。不可把 142 当作新的 Git Commit。本轮增量与基于上传项目 ZIP 的全量均从真实的 142 工作区文件状态起算，两份只择其一，不叠加。
- 用户给出 141／142 电梯视频并说明已测试、旧版无明确缺陷且差异不大；142 仅记为旧标志等待的源码清理，不写为已复现问题修复或全场景通过。
- 143 仅在训练师战 `SFX_FAINT_FALL` 与 `SFX_FAINT_THUD` 之间替换旧声道 ID 忙等，浮动 ROMX 根据实际 CH5 活动状态和 SFX 身份有界等待，不改野外／己方倒下流程及全局 Crysaudio。用户未反馈 143 ROM 实测，不得将其记为已修复；没有 MAP，也不由 AI 编译。开发待验阶段不提前写提交日志；正式提交跨度仍应从已确认的 141 Git HEAD 起覆盖 142 + 143。

## SFX-5.62.143 / AUDIO-DOC-019 验收清理与拟提交收口（2026-10-14）

- 用户上传了《143音效.mp4》并表示已尽量测试建议场景，但音效变化很难靠听觉分辨；录像可观察常规敌方／己方倒下、红血击倒敌方、训练师战胜以及双方反伤倒下。受测基础流程未见明显异常，**不推断旧版一定听得出问题、不宣称全声道／全部条件验收**。此前 142 电梯对照仅支持“未见显著影响、作为旧代码清理”；两项源码改动均保留。
- 反伤双方倒下时己方可能跳过叫声／倒下文字，是原战斗特殊分支；用户明确不改，本轮没有触碰对应逻辑。只对 143 已有实现做**纯文档收口**，`data/game_version.asm` 保持 `SFX-5.62.143`，不更改任何 ASM、Crysaudio、存档、地图或招式素材。
- 最近已记录 Git HEAD：`7a89953cdc83b083dcf1be962f428c650fdcc405`（`SFX-5.62.141`），用户本轮要求“先提交／清理三件套”表示**准备提交**，并不等于本地 Git 已执行 Commit；正式日志覆盖 **141 → 143**（142 电梯 + 143 倒下声 + 文档），不能从未提交的 142 起算。
- 本次增量为已应用 AUDIO-018 的 143 → 清理后 143 **纯文档补丁**；累计全量从用户当前上传的含 142 未提交工作区的项目 ZIP → 清理后 143，包含 143 代码与本次文档。两份严格择一，不叠加；合集 ZIP 同时包含两补丁与 `commit-message.txt`，日志另行提供。上传项目 ZIP 的工作区文件状态与实际 HEAD 不同。
- 未逐项验证 Music Off／BGM Volume 0、游轮／渡船、Link Battle、特殊连续倒下、180 帧边界及其他 ROM 变体；项目没有 MAP，没有实际链接空间证明。AI 不编译 ROM，不自行 Git Commit／Push。下一轮新功能从**用户实际确认已提交的 143** 开始；若未提交，仍以 141 HEAD + 当前工作区为准。


## SFX-5.62.144 / FLY-020 开发基线（2026-10-14；待用户实测）

- 最新上传项目 ZIP 的导出记录明确是干净 HEAD `79f1f6b4730b4ebbb2ac1a2d2bb520e77861511f`（`SFX-5.62.143`，143 已被本地 Git 提交）；与上方从 141 准备 143 提交的历史记录不同。本轮新开发以**用户这份真实 143 ZIP**为增量和全量补丁的共同起点，修改后为 144，不能重复包含早期 142／143 差异或捏造另一个 Git 状态。
- 144 只在飞行动画两个入口使用共用的定向 SFX 播放包装器，保留静音噪声路由以尝试消除两个末尾 click。源码和录音对照支持这一假设，尚待用户以 ROM／模拟器录像验证；不能把静态核对和波形检查当成 144 已修复的证明。无 MAP、未由 AI 编译 ROM。
- 本轮是**功能待验**，按项目要求仅交付增量 `.patch`、基于上传 ZIP 的全量 `.patch` 和合集 `.zip`；它们都基于同一干净 143 ZIP，二选一应用，不能叠加。只有用户明确要求验收清理／提交日志时，才进行正式收口并提供日志；不执行 Git Commit／Push。


## SFX-5.62.145 / FLY-021（2026-10-14；144 click 未解决，145 待验）

- 用户《144Click.mp4》证明 144 Fly 末尾 click 尚在，Music On／Off 均可出现。144 的 NR51 保持不是已验收的修复。用户另提出 Volt Tackle 敌方施放缺少玩家施放时的高频横震；已查证 `H_WHOSETURN` 显式限制，先记 TODO，145 不混入动画代码变更。
- **增量基线**：先前交付并在用户 144 视频中使用的 FLY-020 / `SFX-5.62.144` 修改状态。**累计全量基线**：本对话提供的 143 干净项目 ZIP（导出 HEAD `79f1f6b4…`）；两份补丁严格二选一，不叠加。用户没有说明 144 已 Git Commit，不能擅自更新 Git HEAD。新包独立编号 FLY-021。
- 145 在现有 Crysaudio CH8 `endchannel` 上增加仅 `SFX_FLY` 的原版 Audio2 尾声兼容；用户测试之前不能宣称已修好。增量、全量、合集按项目要求交付，不生成提交日志，不编译 ROM，不执行 Git Commit/Push，继续检查符号与补丁回放、路径／权限。


## ANIM-5.62.146 / VOLT-022 开发记录（历史试验阶段；以末尾验收收口为准）

- 本次用户重新提供完整工程 ZIP，实际游戏版本 `SFX-5.62.145`，导出记录 Git HEAD `79f1f6b4730b4ebbb2ac1a2d2bb520e77861511f`（已提交的 143），`current_worktree.patch` 记载了 144/145 尚未提交的工作区修改。**增量与本次 ZIP 全量均从准确的 145 工作区出发**；不是从干净 143 文件直接打新的功能补丁。增量和全量择一应用，不叠加，不擅自改变 Git 提交基线。
- 144 (`FLY-020`) 和 145 (`FLY-021`) 只是针对特定模拟器症状的游戏侧实验，已按用户要求撤销其全部运行时代码；研究过程／潜在模拟器差异详见 `docs/FLY_CLICK_PLATFORM_DIAGNOSIS.md`。保留上方历史条目是为了可追踪性，**它们不是当前生效修复**。
- Fly 的游戏侧测试只按用户在 My OldBoy 与另一模拟器上的 143 对照标记 PASS；GBPocket 仍存在 click，归入独立模拟器问题。不得把模拟器根因当作已确定的游戏缺陷，也不把音效尾声研究记录当作无价值内容删除。
- 新功能只包括 `engine/battle/volt_tackle_animation.asm` 解除敌方命中横震的两处限制。游戏显示 `ANIM-5.62.146`；这是可撤回的观感试验、并非已验收决定。代码不改通用 VBlank、不增加 HOME/WRAM、不编译 ROM。参见本轮定稿的 `docs/VOLT_TACKLE_146_ACCEPTANCE.md`。
- 本次功能待验仅交付增量 patch、基于本次 145 ZIP 的全量 patch、两份补丁合集 ZIP；**不预写正式提交日志**，也不执行 Git Commit／Push。无 MAP 可证明具体 ROM 空间；仅提供静态、补丁回放与最小实测建议。


## ANIM-5.62.146 / VOLT-DOC-023 正式验收收口（2026-10-14；待用户本地执行 Git Commit）

- 用户对比 145、146 两段敌方 Volt Tackle 视频后明确表示 146 观感满意，批准本版提交。**定稿效果保持 146 已交付的两处方向判断删除**，不再改动画 ASM、游戏内版本或飞行与音频源代码。更新 `TODO.md`、验收专项文档及此规则文件，并记录后续可能尝试的目标局部震动只能另起版本。
- 145 ZIP 是真实上传的工作区文件状态；内含 144/145 尚未提交的 Fly 修改，导出记录确认最新实际 Git HEAD 仍为 `79f1f6b4730b4ebbb2ac1a2d2bb520e77861511f` / `SFX-5.62.143`。本次**清理增量**从已应用 `VOLT-022` 的 146 试验状态出发（文档收口），**基于 ZIP 的正式全量**从用户上传的 145 工作区出发（Fly 两次撤回 + Volt 146 改动 + 文档收口）。两份只能选一份，不叠加。
- 正式拟提交日志（另有 `.txt` 并装入合集 ZIP）以 143 已提交 HEAD → 146 定稿状态为跨度，**只概括最后保留的行为及边界**：撤销 Fly 144/145 游戏侧试验、保留平台诊断，敌方 Volt Tackle 恢复与玩家同节奏横震，补齐项目规范/验收记录。不把已撤销的试验当作生效功能，不把用户批准提交等同于 Git 已真实 Commit。
- 项目不包含 MAP，本环境不编译／链接 ROM，不执行 Git Commit／Push；补丁正反回放、文件内容/权限及静态符号检查完成才可交付。若用户完成本地 Git 提交，下轮须由用户确认新 HEAD 后再更新 Git 基线。


## MOVE-5.62.161 / ROCK-DOC-009 验收清理与拟提交记录（2026-10-15）

- **最新可精确验证的已提交源码**：用户上传的 `MOVE-5.62.156` 干净 ZIP／导出 HEAD `710dbf8ceb7691922e2b6e72e0bd9f1e1f61e116`，分支 `常规功能备份`。用户已确认 159 的 Party／PC 三处详情和 161 的回忆／遗忘列表及完整流程、战斗／经验道具升级直接学习和四招替换均正常；但对话中未提供 159／160／161 的独立 Git Commit 哈希。本次拟提交日志据此保守覆盖 **156 → 161** 的最终代码与清理文档；不得把实测通过写成已经 Git Commit/Push。
- **清理结论**：157 显示实验已排除，158 失败分流也不在最终 161；仅把两处 ASM 文件内共三处 159/160 历史版本注释统一为最终 161；未修改任何汇编指令、游戏内版本、MoveDex、PP 道具、存档或战斗核心。更新 `TODO.md`、本交付规则、`RPP_DEVELOPMENT_PITFALLS.md`，新增 `docs/ROCK_POLISH_161_ACCEPTANCE.md` 记录确证场景、调用协议、重复格式化循环与后续风险。重复代码不在已验收版本上冒险压缩。
- **清理增量 `ROCK-DOC-009`**：以前次已交付并应用的 `MOVE-5.62.161/S3-007`（或等价 `S3-008`）源码状态为输入，仅包含上述四个项目文档文件及两处 ASM 文件的三行历史版本注释。**累计全量 `ROCK-FULL-010`**：从用户上传的干净 `MOVE-5.62.156` ZIP 源码状态，累计包含 159／160／161 最终有效 ASM 与本次验收文档。两者只能二选一，不叠加。合集同时包含两份补丁和可直接复制的 `commit-message.txt`，提交日志只总结最终保留的实现，不把被撤销的 157/158 失败方案写成成功功能。
- 不在本环境编译或链接 ROM；原 ZIP 无 MAP，无法核实 ROM Bank 空间与运行时 SRAM 现场。清理只有文档及 ASM 注释差异，不需要声称新 ROM 实测；两条补丁正反回放、完整文件字节、路径与 `100644/100755` 权限需校验后交付。用户自行 Git Commit/Push；未来如确认独立提交过 159／160，以用户真实 HEAD 重新界定下次基线。


## TEXT-5.62.165 / ITEM-MENU-TEXT 验收清理与拟提交状态（2026-10-16）

- 用户新上传的项目 ZIP 实际 Worktree 为 `MENU-5.62.164`，导出 HEAD `c9d97b93df35f997ded375113ec83b2d6a621162` 是已提交的 `MOVE-5.62.162`；ZIP 自带 `RPP_PROJECT_CONTEXT/patches/current_worktree.patch` 记录 163/164 未提交差异，不得把 ZIP 的 164 文件状态称为 Git HEAD。
- 本次 165 功能补丁基于该 164 Worktree 应用；用户已验收 163 的战斗 PP 回合相关场景、164 升级能力值框残留及场外返回，并在 165 明确试过 Fast／Normal／Slow 三档文字速度和消息先于能力面板显示。未报告的其他道具边界按未专项验收记录。
- 此次正式提交日志累计 **`MOVE-5.62.162 -> TEXT-5.62.165`**，包含 163 战斗 PP 成功退出、164 队伍重绘、165 道具结果文字逐字延迟／背景传输，以及正式验收文档。本次清理只改三个涉及入口的版本注释／维护文档，不改变 ASM 指令或游戏可见版本；重复映射例程仍留待后续优化。
- **清理增量**从已交付的 `TEXT-5.62.165` 源码状态到本次正式清理结果；**基于本轮指定 ZIP 的全量**从用户上传的实际 164 Worktree 到清理后 165，严格二选一，不叠加。另附可下载的提交日志并放进合集，聊天正文也需完整提供。原始 ZIP 没有 MAP，不编译／链接 ROM，也不擅自执行 Git Commit/Push。


## MOVE-5.62.169 — 双招扩容阶段提交收口（2026-10-16，待用户 Git Commit）

- 本轮用户上传的 ZIP 是 **168 Worktree** 而非干净 165：导出 HEAD `8b41b7a139a88eff550a6826b3d922baf90771e2` 是最新已提交的 `TEXT-5.62.165`，`current_worktree.patch` 包含尚未提交的 166～168。169 P3-A～P3-F 同属本次待提交跨度。
- 用户已应用 169 P3-G，但明确要求不验收培育屋扩展身份、直接撤销；本次正式目标退回 P3-F 的所有执行指令，只更新当前有效的 169 源码备注和项目记录，**不把 P3-G 写成已验收功能**。
- 正式清理增量前置：已应用 P3-G 的文件状态 → `MOVE-5.62.169` 最终；全量前置：本轮上传的 **实际 168 Worktree** → 同一目标。两份只择一，合集还包含完整 `commit-message.txt`。
- 提交日志按**已确认 Git HEAD 165 → 当前 169** 累计总结 166～169 最终保留实现，不含已回退培育屋功能的贡献。用户确认 Git 提交前，169 仍不能称已提交；不推断 Push。未编译 ROM、无 MAP、只记用户实际反馈的有限验收。
- 下一独立阶段优先验证从 2 招扩到 10／20 招的通用能力，暂缓 Day Care、交换、变身／复制和扩展 MoveDex 等外围加固。详情以持续维护的 `docs/MOVE_EXPANSION.md` 为准。

## 专项文档精简原则（169 二次收口，持续适用）

- **不按版本号或 P3-A/P3-B 等每轮生成新 Docs**：同一持续开发的系统只维护一份当前有效的专项文档；已解决的阶段性待验记录由 Git Commit 和历史补丁追溯。遇到真正独立的新子系统或必须单独保留的完整研究数据时，才评估新建文档。
- `TODO.md` 只把当前待办、明确实测、当前风险放在最前面，避免旧版“未实现／待验”覆盖新事实；`RPP_DEVELOPMENT_PITFALLS.md` 留长期可复用 ABI、栈平衡与存储陷阱。正式清理可删除冗余阶段文档，但须把仍有效的技术边界与用户验收依据迁入唯一专项文档，不修改已验收执行指令。


## MOVE-5.62.171 — 十招扩容与回忆候选收口（2026-10-16）

- 最新用户项目 ZIP 为干净 `MOVE-5.62.169`，导出 HEAD `437b285e68046e9f3d8cca206385f9789ac3121c`；170 与 171 均在其后，用户未报告这两版已经 Git 提交。正式提交日志覆盖 **169 → 171**，不是只记录 171 文档收口。
- 170 将扩展表从 2 招增至 10 招（后八招为占位），用户视频验证 03～10 的升级学习提示及遗忘列表识别；170 初次链接报告 11 个局部标签问题，FIX-025 修正标签归属和恢复 PP 标志位循环。171 将普通、地区、扩展回忆候选统一为至多 32 行并同步逐行 ordinal；用户确认“可以回忆了”，截图显示 Ext Move 07/08 与 Cancel。**不推断 10 招全部战斗、PC、存档、32 行极限等已验收。**
- 本次正式清理增量从已应用 `move_171_relearner_INCREMENTAL_027_from_170_FIX025.patch` 的 171 工作区出发；全量从上述用户提交的干净 169 ZIP 出发，包含 170、FIX-025、171 与本轮清理。两种补丁二选一，合集含两补丁及 `commit-message.txt`。仅整理当前专项文档、待办、基线／陷阱及本次修改代码段的版本注释，不改变已实测的汇编执行指令或游戏版本 `MOVE-5.62.171`。
- 不开展扩容外围加固，不让助手编译／链接 ROM；无 MAP 空间结果。Commit／Push 由用户自行完成，实际新 HEAD 等下一次项目 ZIP 再核对。


## MOVE-5.62.172 — 二十招容量节点收口（2026-10-16）

- 最近已核实 Git HEAD：`ab20fd05673a1bcd00bdb4680d91be81f9bf6aa0`（干净 `MOVE-5.62.171` 项目 ZIP）；172 在其后尚未确认用户 Git 提交。本次正式提交日志覆盖 **171 → 172**，不能把用户要求提交等同于新 HEAD 已存在。
- 172 只将扩展序号由 10 增至 20、追加 `Ext Move 11～20` 的数据／名称，并延长口呆花／大食花 30～39 级容量测试入口。用户截图确认 20/11/15/03 的详情与 PP、遗忘列表、18/19 的回忆列表可见；这是**阶段容量主路径**验收，不是全部 11～20 战斗与存档边界验收。
- 清理增量以前次已交付／用户已应用的 `move_172_P4_INCREMENTAL_031_from_committed_171.patch` 工作区为前置；全量从本轮上传干净 171 / HEAD `ab20fd05` ZIP 文件状态到最终 172。两者二选一，合集含 `commit-message.txt`；交接说明作为项目外独立 Markdown，不在 `docs/` 再添一份。清理不改 ASM 执行指令，也不新编译／链接 ROM。


## MOVE-5.62.173 — 四十招容量阶段验收与测试学习入口清理（2026-10-17）

- 新上传 172 ZIP 的导出信息为 `MOVE-5.62.172` / HEAD `6b2e65496d8a28fe3678314b9aebace4ed269dd1`，**实际 Worktree 包含 035 静态容量保护与未撤销的 19 条负向测试记录**，不是干净 HEAD。最终 173 全量补丁必须以这份上传 ZIP 的实际源码状态为前置，不能擅自退回 HEAD。
- 已交付 `move_173_REPAIRED_40_FULL_046_from_uploaded_172_worktree.patch` 将上述 172 工作区修复到 173 的 40 招分散容量测试状态；本次正式清理增量以前一补丁 **046 已应用且未附加其他修改**的源码为前置，删除 20 家族在 19／20 级发放 01～40 的临时入口、对应 NPC 测试候选和测试家族表。40 项身份、数据、名字及 sidecar／存档支持仍保留，游戏可见版本继续 `MOVE-5.62.173`。
- 用户《173扩充到40技能.mp4》给出了受测主路径；用户还确认普通与扩展战斗正常、已持有扩展技能自动从回忆师列表过滤；33 条负向测试编译日志验证 RGBDS 容量断言工作。**不以用户对清理前测试 ROM 的验收代替清理后 ROM 的新构建与回归**，也不推断全部技能／PC／边界已测。
- 正式交付：`047` 清理增量（来自已应用 046 的 173 测试状态）、`048` 累计全量（来自上述上传的含负向测试 172 ZIP），二选一；合集 ZIP 含两补丁与同内容 `commit-message.txt`，日志在聊天正文也给出。提交日志覆盖已确认 Git **172 → 173** 所保留的全部最终变更，不重复临时试验的数据分配；用户自行 Commit／Push。未由 AI 编译或链接 ROM，MAP／空间结论仍待用户运行结果。


## MOVE-5.62.176 正式收口／拟提交基线（2026-10-17，项目外交接）

- 用户上传 `MOVE-5.62.176.patch` 的 RPP-BASE 为 `60b3970b5144deceb4cd3d2d16c075d70f3c8c3a`，对应已确认提交的 `MOVE-5.62.173`；该文件是相对 HEAD 的未提交工作区 Patch，不能视作新 Commit。与已交付 058 全量的七文件代码／文档增删内容完全一致，说明 053 临时 19／20 级测试分配已撤销，174～176 修复保持。
- 用户在清理后报告普通技能升级学习正常、战斗技能交换抽查未见问题；此前 176 视频包含 SELECT 混合身份换位与 Party 查看、175 视频包含 Struggle 反伤。上述属受测场景，不等于完整 40 招／12 盒／特殊复制／逐版链接验收。
- 本轮正式收口只更新验收记录和 174～176 所改代码段的最终版本注释，**不改变任何 ASM 执行指令、招式数据、学习测试入口、存档结构或游戏版本号**。正式增量 059 从已应用 057／058 的 176 工作区出发；正式全量 060 从用户已提供的干净 173 ZIP／HEAD `60b3970b` 出发，到本次全部最终修改。两份不可叠加；合集须附同一份 `commit-message.txt`，日志跨度为 `MOVE-5.62.173 -> MOVE-5.62.176`。
- 独立交接 MD／ZIP 不纳入仓库。用户完成 Git Commit 后须重新上传完整项目 ZIP，核对新的 HEAD、Worktree、MAP、Push 状态；**不能把本次拟提交状态写成已经 Commit/Push**。AI 未编译、链接 ROM，也不执行 Git Commit/Push。


## MOVE-5.62.178 / MOVE-DOC-074 正式清理与拟提交基线（2026-10-17）

- 用户新上传的完整项目 ZIP 实际包含干净 `MOVE-5.62.176`、HEAD `23858fc8b513d2d0800c193b6e58249bf5f9c45a`、分支 `常规功能备份`；177/178 后续补丁均未收到独立 Git Commit 证明。本次拟提交跨度为 **176 → 178**，包含 177 地区判重、178 共享升级学招入口以及最后文档清理，不包括 176 已提交的老修复。
- 用户在 178T2/T3F 临时测试版受测普通／阿罗拉小拉达同招式升级、遗忘和回忆、详情、战斗、Party/PC 存取读回，且报告战斗经验升级与名称完整；178T3 曾复现临时 NPC 远调用覆盖 B 导致回忆昵称乱码，073 临时修复后用户反馈正常。只按受测范围验收，不把实验逻辑保留在正式版。
- **074 清理增量**：前置必须是已应用 064+065+067+069+071+073（或等价）的准确 `178T3F` 测试工作区。它撤销所有 177T～178T3F 临时遭遇、授招、回忆来源及测试用 BC 包装，保留与受测版一致的 178 共享学习执行指令，并更新项目现有文档。
- **075 累计全量**：从上述用户上传的**干净 176 完整项目 ZIP**直接至 178 正式最终代码，累计含 177 地区身份判断、178 公共入口及正式文档；不需要先打 061～073。074 与 075 二选一，不得叠加。合集同时包含二者与完全一致的 `commit-message.txt`，独立日志和聊天正文同内容。
- 178 正式 ROM **不再**由 1 号道路两种测试小拉达、6／7 级临时学习及额外回忆候选分配 Power Whip。保留技能数据并不意味着仍有获得渠道；旧测试档遗忘后无法按临时规则回忆。提交前请先备份测试档并完成清理后最小回归。
- 禁止助手编译／链接 ROM、执行 Git Commit/Push。176 MAP 不能证明 178 的 Bank 链接空间；用户本地提交成功后的新 HEAD、Worktree、Push 状态只能由后续导出资料确认。


## MOVE-5.62.179 / TMHM-DOC-077 验收清理与单独拟提交（2026-10-17）

- 本轮准确基线为用户上传的干净 `MOVE-5.62.178` ZIP，导出 HEAD `f54c194013b1ebb3ed73c3951bb656171f22b5b1`（分支 `常规功能备份`，ZIP 不含 `.git`）。179 功能补丁是此前交付的 `075`（与 `076` 实际变更相同）；这次**清理增量 `077`** 从已应用 075/076 的 179 工作区出发，仅更新验收相关项目文档；**正式全量 `078`** 从上述干净 178 ZIP 出发，包含 179 行为、版本号和文档。两份严格二选一，不叠加。
- 本次保留的 ASM 行为仅为 TM/HM 和 Move Tutor 共享的 `CheckIfMoveIsKnown` 逐槽读取 Party sidecar，仅普通身份匹配才判定已学；其它流程、177/178 的代码及存档格式不动。用户《179教学.mp4》验证 TM03 剑舞在扩展 ordinal 14 碰撞情况下正常学习、重复 TM03 拦截、教学师普通火焰拳与扩展 ordinal 7 共字节时可学习；小拳石后续截图显示扩展 07 与普通火焰拳共存，用户反馈复测正常。
- 179T 临时教学测试脚本用户已撤销，本次正式补丁不允许包含地图 NPC／告示牌改招或赠送学习机的临时入口。用户测试存档的经验值调整与 179 的源码收口无关。没有据此推定 HM、红蓝链接、新 MAP、满槽取消、所有兼容性／扣费组合通过。
- 179 与后续 Transform、Mimic、Metronome 等派生／复制招式各走**独立版本、独立补丁、独立 Git 提交**，不得为“顺手加固”混到同一 Commit。合集附 `commit-message.txt`，日志跨度为已提交 `178 → 179`；由用户自行 Git Commit/Push，助手不编译、链接 ROM 或假装已有新的 HEAD。


## MOVE-5.62.180 / MOVE-DOC-083 Transform 正式收口与拟提交（2026-10-17）

- 最新实际上传的 179 ZIP 导出 HEAD `972abc2b878f4c680d490c5e3646c8eb1e9f638d`，但仍含旧 179T。用户明确反馈 **079 清理已合入上一个 Git 提交**，且已经撤销 180T/082；由于尚无该提交的新导出 HEAD，不可将旧 ZIP 的 HEAD 冒充当前 HEAD。
- 180 正式功能修复玩家成功 Transform 后复制对手普通技能时旧战斗扩展身份残留；不改 Party 持久掩码；变身状态下升级学招不反灌原 Party mask。游戏版本 `MOVE-5.62.180`。用户《180变身.mp4》受测变身后四个普通技能正确显示、复制招可实际使用；视频未展示战后／换人恢复、失败变身、战斗升级学招，红蓝链接和新 MAP 也未提供。
- 本次收口的 **文档增量 MOVE-DOC-083** 从已应用 080 的 180 工作区出发；**累计全量 MOVE-FULL-084** 仅从本轮上传的旧 179 ZIP 出发，故包含 079+080+180 验收文档；**当前含 079 的基线全量 MOVE-CLEAN-085** 从该旧 ZIP 经 079 反向撤销临时脚本后的精确文件状态出发，只含 080+180 文档。三份都不能叠加。用户已应用 080 时只使用 083，勿再应用 079/084/085。
- 082/180T 只用于本地临时授招，用户已撤销，正式 180 绝不纳入地图脚本；079 清理已在上一提交，也不应写进本次 180 独立 Git Commit 日志。日志只涵盖 180 的两个 ASM 修改、版本号及项目验收文档。当前不假装助手编译或提交，真实 Commit/Push 和红蓝 MAP 待用户确认。

## MOVE-5.62.187 / MOVE-DOC-188 同类派生招式身份验收清理（2026-10-18；准备用户 Git 提交）

- 用户把 185 Mimic、186 Mirror Move、187 Metronome 作为同一批次提交；用户《185MIMIC.mp4》《交换Mimic.mp4》《186Mirror.mp4》《MIMIC1.mp4》《187摇手指.mp4》支持双向 EXT07 执行以及 Mimic 后 SELECT 的**录像受测场景**。187T 固定抽 EXT07，不验证正式真随机分布及其余 39 招。用户已确认撤销 186T；本次用户工作区补丁不含 185T／186T／187T 临时逻辑，不能由此推定测试 SAV 已恢复。
- 用户上传 `MOVE-5.62.187.patch`（RPP-BASE `ebbac188...`）能够从先前原始 ZIP 的**实际 184G3 文件状态**回放，回放内容与此前正式 187 工作副本涉及的 10 个文件逐字节一致；没有 `scripts/186T_test_helper.asm`、`scripts/187T_test_helper.asm`、玉虹大厦临时 NPC 或 7 号道路临时野生分布。
- **清理增量 MOVE-DOC-188**：从上传的**已经应用 185～187 功能的 187 Worktree**出发，只更新受测状态、唯一扩展招式专项说明、可复用测试 SECTION 陷阱、规则／基线记录及本组三个功能新增注释版本；不更改功能指令、游戏版本 `MOVE-5.62.187` 或永久数据。
- **累计全量 MOVE-FULL-189**：从本轮原始 `fix(move)__183_...zip` 的**实际 `MOVE-5.62.184G3` 文件状态**出发，累计加入用户 187 补丁的 185～187 功能与本次收口；清理增量和累计全量二选一，严禁叠加。ZIP 同时放入两份补丁及 `commit-message.txt`，聊天内同样给出完整提交日志。原 ZIP 头记录 Git HEAD `ebbac188`（183），但实际源码已是 184G3；尚无 184G3 独立已提交 HEAD 证明，用户本地 Commit 前必须自行核对 Git diff 的真实跨度，本工具不虚构 HEAD／Commit。
- **检验边界**：代码主路径以用户游戏录像为证；本轮只执行静态审查与补丁正反校验，不编译／链接 ROM，旧 MAP 不是 187 的空间证据。联机、随机分布、嵌套派生、全部扩展招以及红蓝分别构建仍未验。AI 不自行 Commit/Push。


## MOVE-5.62.188～189 / DOC-190 验收清理及当前基线（2026-10-18）

- 本次准确基线是用户此前提供的干净 `MOVE-5.62.187` 项目 ZIP，导出 HEAD `ea163ba9a4ec8b96d20e761c833aef3f5c9e6713`；当前上传的 `MOVE-5.62.189(1).patch` 是从该已提交 HEAD 到 189 测试工作区的差异，**不是已提交 189**。189 工作区含 `189T` 野生／训练家测试分配及 Route 8 复战脚本，收口增量负责删除它们。
- 本次 DOC-190 **清理增量**准确前置为上述用户 189(1) 工作区（未应用独立 Fire Punch 修复及 189D 诊断）；**累计全量**从干净 187 项目 ZIP 到清理后 189 正式源码，包含 188 和 189 两阶段正式内容与文档清理。二选一，不得叠加。合集 ZIP 必须同时包含 `commit-message.txt`，正文日志跨度为 `187 → 189`。
- 188T 用户录像的 EXT07／普通 Fire Punch Seen 对照通过；189T 野生及训练家原生 EXT07 已在受测路径显示／执行，用户额外确认训练家 EXT07 动画和伤害。189T 中普通 Fire Punch 导致 PAR 暴露共用 `RollStatusSideEffect` 远调用错误；本轮**不**夹带外部火焰拳修复、189D 诊断、AI、会心、Fly 或 Psywave 改动，相关缺陷留待独立补丁／回归。
- 正式 189 的来源配置表故意为空，表示完成敌方来源协议而**不是正式招式分配**。本轮清理不改 188／189 正式战斗指令、存档、四槽 sidecar、游戏版本或已提交 185～187 功能；用户须本地进行清理后的新 ROM 编译／链接和最小回归。Git Commit／Push 仍由用户自行执行，未提交前不更新 HEAD 假定。

## 189 提交状态补记（2026-10-18；仅核正旧记录）

- 用户最新项目 ZIP 的导出信息显示 189 已本地 Git Commit：`9cfd1f689ef9c886d2d65f3be46986e70551d3a5`；工作区干净，尚未 Push。上方 188～189 DOC-190 节所述“准备提交”“尚未提交”保留为**当时的清理前历史背景**，不可再作为当前 HEAD 结论。
- 本次仅更新提交状态文本，不改 ROM 指令、测试环境、游戏可见版本或已验收范围。未来功能补丁以用户本次实际 189 文件状态为前置；若本地 amend 使 HEAD 改变，以用户随后提供的新真实 HEAD 为准。


## MOVE-5.62.190 / DOC-191 正式验收收口记录（2026-10-18）

- 用户最新原始项目 ZIP 为 `fix(move)__收口敌方扩展招式身份记录与原生来源(1).zip`；`RPP_PROJECT_CONTEXT/02_EXPORT_INFO.txt` 明确分支 `常规功能备份`，最近已提交 HEAD `60e8832b8b08283bf135518ef79af7f847098f30`（189），ZIP **实际源码是带 190 正式修复的未提交 Worktree**。附带 `current_worktree.patch` 可反向重建 189 HEAD 所涉及的四个文件，不得把 ZIP 的 190 版本字样当作 190 Git Commit。
- 本次用户提交的《190三拳.mp4》在 190T 强制追加效果条件下验证普通 Fire Punch→BRN、Ice Punch→FRZ、ThunderPunch→PAR 三项通过；用户反馈已撤销 190T。当前 ZIP 仅包含四个正式工作区改动文件，不见临时测试差异。录像没有证明正式随机概率统计、所有异常状态边界、双 ROM 构建／链接；SAV 与测试后 ROM 恢复也未经独立确认。
- **清理增量**以本轮用户 ZIP 的实际 **190 Worktree（190 正式补丁已应用、190T 已撤销）** 为前置，只含本次项目文档收口；**基线全量**以实际提交 HEAD `60e8832b` 的 189 四文件重建状态为起点，包含 190 的两处 ASM 修复、版本更新及所有收口文档。二者是替代方案，不能叠加。
- 本轮没有修改工具／审计脚本，使用单笔 `fix(move)` 提交准备（两份补丁＋一份 `commit-message.txt`）；不改游戏运行指令、测试配置、存档或游戏可见版本 `MOVE-5.62.190` 的当前工作区行为。190 仍**待用户自行 Git Commit/Push**，后续只有经用户提供新提交状态核实后才能更新 HEAD 基线。191 EXT02 高会心身份碰撞另起独立版本。


## 191 同类身份碰撞合并批次（待验，2026-10-19）

- 用户确认 190 已本地提交；本环境尚未收到提交后的新 HEAD/ZIP，不能编造 SHA。本轮把 F02（会心）和 F05（Fly/Dig 表）作为一组**扩展身份撞号**合并至游戏版本 `MOVE-5.62.191`，AI 错表另期。正式增量只针对上次 190 最终收口后的文件状态；另附从用户先前 190 ZIP 工作区出发的累计全量供对照，两者严格二选一，不叠加。
- 同批提供**191T 独立、可正反撤销**测试补丁；野生配置和确定性会心只在 191T，正式修复不加来源配置，也不动任何测试 SAV。提交日志只在用户实测并要求收口后生成；不编译 ROM／不替用户 Git Commit。


## MOVE-5.62.191 / MOVE-DOC-192 身份撞号合并批次验收收口（2026-10-19；准备用户自行 Git 提交）

- 190 已由用户报告自行 Git 提交，但本窗口没有新的 190 HEAD SHA/项目导出；先前用户提供的 190 ZIP 仍是 189 已提交 HEAD 加 190 Worktree 的历史文件，**不可当作当前 Git 提交状态**。本轮 191 **增量清理**基于已交付 `MOVE-5.62.191-001` 的正式工作副本（未含 191T），只增加验收文档与 192 阶段方案；**191 全量**以已收口 190 文件状态为准确前置，包含 191 正式修复及同一轮文档收口，二者择一应用，不能叠加。若本地文件与此 190 基线不一致，停止应用并重新核对。
- 用户反馈 191T 四组测试全部通过：小拉达 EXT02 无强制会心、喵喵普通 Karate Chop 强制会心、波波 EXT16 不命中 Fly 空中目标、六尾普通 Gust 可命中 Fly 空中目标。该强制概率属于临时测试逻辑，不等于正式随机会心概率。用户已明确撤销 191T；正式交付不得包含测试野生表、来源表、调试阈值或 SAV。
- 本次收口不改变 191 ASM 指令、游戏版本 `MOVE-5.62.191`、PP、Party/PC/SRAM 或训练师 AI 行为。双 ROM 链接、正式概率统计、Gust 对 Fly 的倍伤数值、Dig 对照和全部派生组合均未逐项确认。AI 不编译 ROM，也不执行 Commit/Push。提交日志写 **190（用户已提交）→191**，不重复描述 190 修复；由于新 SHA 未提供，日志不虚构 Commit 哈希。
- **下一批 192**：训练师 AI 的 EXT 候选读表和评分独立进行。190/191 既有战斗实际执行数据和测试用配置不改；根据可撤销 192T 验证方案专项测试，详见 `docs/MOVE_192_AI_CANDIDATE_PLAN.md`。191 若尚未提交，192 不能擅自假定出现了新 Git HEAD。


## MOVE-5.62.193 / MOVE-DOC-193 验收清理与拟提交基线（2026-10-19）

- 已核实原始项目 ZIP 为**干净 `MOVE-5.62.192`**：分支 `常规功能备份`，导出 HEAD `5fccba737114c5074433737b05b94d4933168aa1`，无 Worktree Patch；ZIP 不含 `.git`，不能声称本环境执行了真实 Git 状态检查。193 正式源码可由这份 192 基线依次应用「升级学习接口正式功能增量」与「Section 重复／跨 Bank 修复增量」精确重建。
- 用户实测确认 EXT01 能升级学会、遗忘、回忆、正常释放；普通 Pound 和其他正常招式也能学习和释放。这是本轮规定的最小受测范围，不额外要求整个升级系统重测。`193T` 临时 6 级 Power Whip、7 级 Pound 来源和版本后缀，用户明确已撤销；清理目标经静态对照不含这些来源。
- 本次清理仅更新 `TODO.md`、`docs/MOVE_EXPANSION.md`、本规则、`RPP_DEVELOPMENT_PITFALLS.md` 和新增功能文件的一行备注，**不改 ASM 执行指令、宏编码、正式数据或版本文本**。`SECTION FRAGMENT` 的定稿编译修复保留。
- 本轮相对已提交 192 HEAD 没有任何工具／审计脚本改动，按项目最新要求使用**模式 B：单笔 `feat(move)` 提交准备**。清理增量精确前置为「已应用 193 功能 + Section／Bank 修复、未应用 193T」状态；基线全量精确前置为上述 192 ZIP 干净 HEAD。两者二选一，不能叠加。统一 ZIP 仅放两份补丁和一份 `commit-message.txt`。
- 补丁正反回放与文件字节／权限验证属于静态核查；用户未另附撤销 193T 后的 ROM 双模式构建日志／新 MAP，本环境不自行编译、链接或执行 Git Commit／Push。最终新 HEAD 由用户提交后下次导出核实，不能提前填造。

## ANIM-5.62.196 嬉闹慢速动画独立提交准备（2026-10-20）

- 原始项目 ZIP 为干净 195 / HEAD `550e6cd5ce1a22c596e28fa2a6d49c5f782327f9`。196 仅包含 196A 慢速主体、正式无字母版本号和对应 TODO／专项文档，不包含 196B 的双效果。
- 196 清理增量以已应用 196B 的开发工作区为输入，剥离双效果并收口慢速；196 全量从干净 195 直接到正式 196。二者择一使用；合集附独立 196 提交日志。
- 用户提供 195A／196A 视频并在后续 196B 中继续实机测试；未验证双 ROM／新版 MAP。提交和 Push 由用户自行执行，不能凭清理文件认定已有 196 HEAD。

## ANIM-5.62.197 嬉闹双独立追加效果单独提交准备（2026-10-20）

- 196A 与 196B 为两项开发候选，正式拆为连续两笔：`ANIM-5.62.196` 慢速动画，再 `ANIM-5.62.197` 双 10% 效果。197 提交不重复 196 的动画改动。
- 197 清理增量从正式 196 文件状态出发；累计全量仍从用户上传的干净 195 / HEAD `550e6cd5` 出发，供一次性恢复最终状态，**不能用于第二笔独立提交**。二者择一使用；合集含 197 单独日志。
- 用户已实测两个追加效果能分别触发，也能同时触发；未完成正式概率统计、双 ROM／新 MAP 及全部边界验证。尚未核实用户已 Git Commit／Push，不虚构后续 HEAD。

## MOVE-5.62.199 — Dynamic Spark 不含 Counter 的独立提交收口（2026-10-21）

- 用户已说明 198 本地提交，本轮提交内容只覆盖 198→199 的 Dynamic Spark；导出源码可由此前用户上传的 197 ZIP + 198 正式清理全量补丁精确重建，不编造未知的 198 Git SHA。
- 199 正式版采用 199C 已实测满意的 MoveDex 原字模与稳定选招 UI，加上烧伤重算攻击 999 上限；MoveDex 固定 Dynamic，Fight 菜单当前预览 Physical/Special，实际执行时按最新阶段能力重新判定，相等特殊。Spark 数值、动画、追加效果不改。
- 清理剥离 199D/199E Counter 双侧缓存、ROM0 桥接、WRAM 保留字节改动及 T1/T2 测试数值。Counter 自身的旧行为与 Spark 联动留待后版研究，不宣称本次完成 Counter 兼容验收。
- 本次清理增量准确前置为已交付的标准 199E（未加 T1/T2）；累计全量准确前置为可重建的完整正式 198 源码。两者二选一，附一份提交日志；若用户仍在 199C／199D，不能误用 199E 增量。
- 用户反馈仅证实常规类别变化、标签、光标主路径；执行前同回合能力变化、烧伤 999 极值、Counter、派生招式、双 ROM 链接与新 MAP 没有经过独立验收。本环境不编译 ROM，不执行 Git Commit 或 Push。


## BATTLE-5.62.200T-004 / Spark Dynamic 平局归物理（2026-10-21）

- 上文 `MOVE-5.62.199` 的“相等特殊”是当时的历史规则；用户在 200T-003 之后明确更正为 **Attack >= Special 选 Physical，Attack < Special 选 Special**。Spark 原本是物理招式，平局恢复 Physical。
- MoveDex 仍固定标记 Dynamic；战斗菜单与实际伤害结算使用同一规则。200T-004 仅更新比较分支、TEST 09 显示对照和相应文档；不重配其他 16 项已测场景、不调整 Counter 或状态计算。
- 增量以准确 `BATTLE-5.62.200T-003` 工作区为基线；如尚停留在 002，使用单独的 002→004 增量；累计全量以用户上传的干净 `MOVE-5.62.199` 为基线。各路径只能选一份。未经用户 ROM 验收，不宣称完成实机测试。


## BATTLE-5.62.200 / 验收清理三件套提交准备（2026-10-21）

- **基线真实性**：用户最新 `BATTLE-5.62.200.zip` 是 13 个修改文件 + Worktree Patch，不是完整工程；已核对其 `modified_files/` 与 `200T-004` 重建工程对应文件逐字节一致。正式累计全量以用户上传的**干净 `MOVE-5.62.199` ZIP** 为准，其导出 HEAD `66c9b058aa4558ec9d0712cd7349ee877f8996f0`（199 已提交，200 未提交）。
- **最终定案的 Dynamic 规则**：普通 Spark 静态 `DYNAMIC`，MoveDex 永久显示该标签，Fight 预览／伤害执行时各自重新比较；Attack >= Special → Physical（平局物理），Attack < Special → Special；烧伤不参与分类，但物理伤害仍受烧伤影响。其他固定招式不变。旧199“相等特殊”是历史版本规则。
- **本批正式内容**：200 的真实 HP Counter 受击记录、最后一次物理命中×2、命中判定、假会心显示清理；烧伤／麻痹相关能力重算；烧伤 Dynamic 的同 Bank 重算与 999 上限；用户 200T-004 明确指定的平局物理分支。保持 `BATTLE-5.62.200` 游戏可见版本；不自作主张改 Counter 失败文字、固定伤害规则或优先级。
- **临时场景清理**：正式源码恢复玉虹大厦 NPC、7 号道路遭遇表、临时 WRAM 别名、野生战斗 200T hook、17 项场景台词／脚本及测试专用 `docs/BATTLE_200T_TEST_LAB.md`；仅保留正式战斗功能和可 Git 跟踪的规则／TODO／踩坑／专项记录。未完成、未精确复算的测试单列，不扩大验收范围。
- **交付三件套**：准确 `200T-004 Worktree → 正式200` 清理增量、准确 `已提交199 HEAD → 正式200` 全量补丁，以及包含两份补丁和同文独立 `commit-message.txt` 的 ZIP，二者只能择一应用；提交日志覆盖 199→200，不是 200T-004→200 的末次文档差异。第二轮（暂命名 201）另起独立开发／测试／提交，不并进这一笔。
- **本次静态审查不等于 ROM 验收**：用户本地需构建／链接 Normal 与 Hard 并检查 MAP，恢复测试前 SAV、实测去除测试场景后的正常互动／野生战斗、FIGHT 菜单和 Counter。助手不执行 ROM 构建、Git Commit 或 Push；新 HEAD 仅凭用户后续导出确认。

## BATTLE-5.62.201 / 正式收口与提交准备（2026-10-21）

- **准确基线**：用户最新上传已提交 `BATTLE-5.62.200` 项目 ZIP；导出干净 HEAD `8030b0f2f162eeb9c2a39e8ca5e7205eacaf8ff9`。201 开发补丁 `DEV-001` 在其上加入正式引擎修复和 201T 三项临时测试。用户未声明 201 已 Git 提交。
- **保留规则**：能力阶段仍在 -6～+6 内运作，即使能力数值已达 999／1 也允许合法阶段变化，重算输出钳位在 1～999；Counter 没有有效物理 HP 受击时显示 `But it failed!`，真正命中判定失败仍显示 `Attack missed!`。200 的 Spark Dynamic（相等物理）、Counter -5／两倍最后一次实际物理受伤以及烧伤／麻痹修复保持不变。
- **用户反馈**：201T 的三项中，防御预置 +6 后瞪眼、变硬交替可正常升回、Counter 条件失败文字符合、Spark 平局物理并可被敌方 Counter 反击；内部 999 具体数值未在游戏画面独立读数，双模式 ROM／MAP 尚未由助手验证。
- **收口动作**：移除 201T 告示牌、测试文字、Route 7 测试遇敌、进野战临时注入、WRAM 测试别名和专用测试说明，**保留全部 201 正式战斗修复**。测试存档另行恢复。
- **三件套**：准确 `BATTLE-5.62.201_DEV-001 → 正式201` 清理增量；准确 `已提交 200 HEAD → 正式201` 累计全量；合集 ZIP 含两份补丁和同文 `commit-message.txt`，另提供独立日志。二者择一，**不能叠加**。游戏可见版本 `BATTLE-5.62.201`；提交由用户自行执行。


## BATTLE-5.62.202 / Counter Ghost 免疫与临时测试清理（2026-10-22）

- **准确基线**：已提交 `BATTLE-5.62.201`，导出 HEAD `eba1a803a7791a74bd2706982345d2894e3f93e2`；本轮工作区在该基线上叠加 202T～206T 的临时测试与正式修复。最终正式目标为 `BATTLE-5.62.202`。
- **正式保留**：Dynamic Spark 最低能力值 1、混乱自伤固定自方 Attack/Defense、公共伤害除数最低 1、Counter 对 Ghost 属性免疫；保留 201 的能力阶段限幅与 Counter 失败提示规则。
- **用户测试依据**：TEST 21 到 -6 后 Spark 为 Physical；TEST 30 选择 Spark/Tackle 的混乱自伤各扣 16 HP；205T 物理／特殊极低除数与 TEST 03／05 未报告新异常；TEST 04 视频确认 Counter 对 Gastly 显示属性无效且 HP 不变。未要求复测精确多段 HP、替身、换人和真实未命中。
- **清理范围**：恢复玉虹大厦 NPC／导师对话、Route 7 Normal/Hard 野生遭遇表；删除临时 NPC 测试入口、短标签、`Battle203TConfigureWildEnemy` hook、WRAM 别名及两份临时测试指南。正式版本号从 201 更新为 202。
- **三件套**：清理增量以 `BATTLE-5.62.206T` 工作区为前置；累计全量以已提交 `BATTLE-5.62.201` / HEAD `eba1a803a7791a74bd2706982345d2894e3f93e2` 为基线。合集包含两份补丁与同文 `commit-message.txt`；二者只能择一应用。
- **验证边界**：补丁正反向与源码／临时符号检查可完成；本环境不编译 ROM、不生成新 MAP、不执行 Git Commit／Push。用户本地仍需构建 Normal/Hard 并核对新 MAP。

## BATTLE-5.62.203 正式收口基线、源码与验收边界（最终清理记录）

- 本轮导出工作区的最近确认 Git 提交仍是 `BATTLE-5.62.202` / `3595661a0c6857a583e74738293156f12cfac25f`，分支 `常规功能备份`。后续一系列后缀 T 开发候选均不视为提交；最终游戏对外只显示 **`BATTLE-5.62.203`**，不保留中间测试版号作为正式标签。
- 最终正式差异是：混乱自伤直扣自身本体且正确重建 `HL=wDamage+1`、Jump Kick/Hi Jump Kick 自身反伤（浮动 ROMX Helper）、多段击中替身的承伤/破裂提示顺序和次数。不要变更 202 已提交的 Dynamic Spark、Counter 幽灵免疫与公共伤害低除数保护。
- 历史早期录像及本窗口 `211T.mp4`/`212T测试视频.mp4` 的详细测试过程、双方覆盖、静态执行链、局限性和未覆盖项统一归档在 **`docs/BATTLE_203_FINAL_REVIEW.md`**，而**不是**反复复制到提交日志或把临时场景指南留在正式 ROM 项目中。`211T` 15 击属于已删除的测试夹具跨 Bank 返回错误；后续录像两侧均见 3 击，不要写成正式伤害错误。
- 清理后恢复正式 Celadon Mansion 老太太/三导师/告示牌、Route 7 Normal/Hard 野生表和 `InitWildBattle` 既有 `RegionalFormClearNewMonForm`；删除测试场景脚本与文本、固定命中/击数/替身 HP 注入、WRAM 别名、测试 helper 与 `main.asm` INCLUDE，保持 WRAM 布局不变。
- 最终验收的本地剩余工作只有 Normal/Hard 双构建、新 MAP 和清理后 NPC/普通野战简短烟雾检查；不再无理由重录已测战斗。旧 210T MAP 只是历史参考，不能当最终构建成功证据。本环境不编译 ROM、不 Git Commit/Push。
- 交付按本文件顶部规范及 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 模式 B：**清理增量**（当前已应用的 212T 测试状态→最终203）、**基线全量**（已提交 202 HEAD→最终203）、**一份简明 commit-message.txt**，合为一个 ZIP；只选择增量或全量应用，不叠加。充分的技术原理与逐条受测记录始终写在专项文档，提交日志只摘要当前这笔实际变更。


## BATTLE-5.62.204 — 可选战斗测试构建定版交付（2026-10-23）

- 新上传的工作区 ZIP 有未提交改动；已记录的最新已提交 HEAD 为 `71d78a1a4a80949e4ec903212991a4726ed24f9c`，正式版本 `BATTLE-5.62.203`，分支 `常规功能备份`。当前工作区中的测试 ROM 标记为 `B-5.62.203-T09`，Pokey 已由用户手工定位到 **`($00,$0A)`**；这不是新 Git HEAD。
- 此次累计差异只有编译期可选的战斗测试设施（独立对象、NPC、临时输入 Hook、测试说明）及正式可见版本升级，无新增正式战斗规则。正式版从 `BATTLE-5.62.203` 升到 `BATTLE-5.62.204`，测试版为 `B-5.62.204-T09`，原老太太和导师不被覆盖；不在源代码层面回滚用户定位。
- 依项目要求的特殊情形规则，本轮是**一个可选测试工具交付**，没有需单独提交的正式运行时功能变更；因此采用单提交模式 B（两份补丁 + 一份日志），不为只有版本字符串变化的正式 ROM 制造一笔空功能提交。实际提交由用户自行执行。
- 清理增量以**此轮新上传的实际 T09 工作区**为前置，全量补丁以准确重建的已提交 203 HEAD 为前置，互斥不可叠加。`RPP_PROJECT_CONTEXT/` 及导出 MAP 均为自动生成的资料，不手工纳入补丁。
- 测试交互和长期隔离边界只以 `docs/BATTLE_TEST_BUILD.md` 为当前说明。T01～T08 旧操作教程被清理，确定的栈/Bank 等维护经验保存在 `RPP_DEVELOPMENT_PITFALLS.md`。不把之前通过的旧战斗录屏当成本次构建实际验证。
- 用户本地还需执行正式 Red/Blue 和必要的测试构建，检查链接/MAP 与 Pokey 显示/操作；AI 不编译 ROM、不 Git Commit/Push。

## TEXT-5.62.205 — 对话区域刷新优化验收清理（2026-10-23）

- **版本基线**：最新用户上传的是干净 `BATTLE-5.62.204` / HEAD `6d87cab1c761adae4ff58d4fcaa997fd4a502296`，源码 ZIP 不含 `.git`，记录来自导出元数据，未由本环境执行仓库提交状态检测。没有新的 205 已提交 HEAD 证明。
- **收口功能**：保留 `TEXT-205-001` 的下方六行文字刷新请求和 LCD 预 VBlank 调色板同步防护；原始字体、Fast/Normal/Slow 速度值、滚行/按键、存档、测试工具和战斗测试设施均不改。用户撤销了后续 Slow=2 帧候选，最终 Slow 继续=3 帧，不能将撤销的修改合入。
- **普通／测试版号独立**：普通 `make red/blue` 可见 `TEXT-5.62.205`；`make test-red/test-blue` 仍可见原 `B-5.62.204-T09`。此次正式清理只变更正式可见版本号，不为文字优化同步提升测试 ROM 专用代号。更新 `docs/BATTLE_TEST_BUILD.md` 中普通版对应的说明，不修改专用测试代码。
- **验收边界**：用户上传了 205 的 NPC 对话运行录像，正常速度观感改善，慢速依旧是原速度；对画面其他区域、战斗文字、Red/Blue 双构建以及清理后链接/MAP 未获得用户明确完整验证；不能以视频观感外推全项目稳定性。
- **交付模式 B**：本阶段没有新增或修改需独立提交的 `tools/` 工具／离线审计脚本。清理增量 = 已应用 `TEXT-205-001` → 文档及版本恢复后的最终 205；基线全量 = 204 HEAD → 最终 205；ZIP 内固定两份互斥补丁和 `commit-message.txt` 一份，提供独立日志和正文。日志只覆盖 204→205 的最终保留差异；AI 不编译/链接 ROM，不 Commit/Push。

## IMP-5.62.207 / TEST-209 验收清理与双提交准备（2026-10-24）

- **准确基线**：用户上传的 TEST-208/T14 Worktree ZIP 声明最近已提交 Git HEAD 为 `54b4eb5f00d83eca8ea518b8d8b2ea93320fbc7b`（`TEXT-5.62.205`）；ZIP 附带的 `RPP_PROJECT_CONTEXT/patches/current_worktree.patch` 已反向应用并逐文件核对，能够准确重建该 HEAD。T14/T15 是其后的未提交 Worktree，不得将 `IMP-5.62.207` 或 `TEST-209` 当成已提交版本。
- **用户验收**：用户明确反馈当前相关功能与测试场景均已测试、未发现问题。此反馈不等同于本环境执行 ROM 编译／链接／MAP 或联机测试。
- **第一笔功能提交**：`feat(battle): 为百变怪加入入场自动变身`。只包含运行时入场钩子、共享 Transform 判定／复制、动画入口、必要 ROMX 迁移与 WRAM 标志、正式版本标签及对应功能 TODO。版本 `TEXT-5.62.205 -> IMP-5.62.207`。
- **第二笔测试工具提交**：`test(battle): 增加变身者专项场景并收口测试菜单`。包含测试 ROM 专用 15 个 Imposter 场景、原 3 个 Substitute 场景的菜单分组、Pokey 入口、测试版标签 `TEST-209`、菜单 BG 状态恢复、测试夹具及其说明／审查／收口记录。版本 `B-5.62.204-T09 -> TEST-209`。该测试工具依赖第一笔功能提交，必须先提交功能，再提交测试工具。
- **模式 A 交付**：合集内固定为清理增量、测试工具反向隔离、HEAD 基线全量、功能提交日志、测试工具提交日志，共 5 个文件。增量以前置 TEST-209/T15 当前 Worktree 为基线；反向隔离将最终状态退回“只保留第一笔功能”的状态；全量从已核实 HEAD `54b4eb5f` 到最终状态。三份补丁均为替代流程的一部分，必须按聊天说明应用，不能把增量和全量叠加。
- **检查与限制**：已对准确 HEAD 重建、补丁正向应用／反向撤销、文件内容、SHA-256、路径及 Git 可执行权限进行核对；用户报告测试通过。AI 未编译／链接 ROM、未生成新 MAP、未执行 Git Commit/Push。联机双端及异常退出状态仍列为未由本环境独立验证。


## TRF-5.62.208 / TEST-210 — 手动 Transform 同回合执行复制招式（开发候选）

- **基线**：用户本轮上传的干净 HEAD `eae3e430690fcc798083887b09d44e891717cead`，分支 `常规功能备份`，源码版本 `TEST-209` / 正式功能 `IMP-5.62.207`。本轮只交付开发增量、HEAD 全量与仅含两份补丁的 ZIP；不生成提交日志，不执行 Commit/Push。
- **功能差异**：成功的直接手动 Transform 立即继续当前行动，玩家选一个复制招式，敌方与 Link 使用 Mimic 风格的随机非空槽；失败按原手动 Transform 结束行动。自动 Imposter 入口不追加招式。正式版本标签 `TRF-5.62.208`，测试标签 `TEST-210`。
- **当前状态**：已完成源码修改、维护文档与静态差异检查；本环境未编译／链接 ROM、未生成新 MAP、未进行模拟器／实机／Link 测试。用户验收后再进入正式清理。

## TRF-5.62.208 / TEST-211 — 历史场景随功能迭代复用（开发中，未验收）

- 用户明确要求旧 Pokey 场景不是永久验收资产；本轮把 15 个 Imposter 场景位置重配为 10 项手动 Transform 同回合续招专项、5 项自动入场回归，保留原 3 项 Substitute 测试。TEST 构建独立、无新 SRAM，正式游戏版本继续 `TRF-5.62.208`，测试标签改为 `TEST-211`。
- 用户当前提供的工程干净 HEAD `eae3e430690fcc798083887b09d44e891717cead` / TEST-209，经上一轮功能补丁得到 `TRF-5.62.208 / TEST-210` 开发状态；**未确认 208 已提交**。本轮增量基于准确 208/210 状态，基线全量从该 HEAD 叠加功能与场景调整，不假设新的提交。
- 仅交付开发版增量/全量/一个 ZIP，不预写正式 Commit 日志，不自行 Git Commit/Push。用户仍需本地构建及按 TEST-211 场景表做少量复测，旧版录像与旧场景通过不代表 211 自动通过。

## TEST-212 — 新交接恢复开发候选（未验收）

- 源码来自用户上传 `TEST-211.zip`（带未提交 Worktree），并依据《RPP_TRF_TEST212_开发中断交接文档》重建 15 场景。原上轮 `/mnt/data/test211_work` 的九文件草稿没有附在本次上传中，不能宣称与其字节一致。
- 本轮开发仍在 `常规功能备份` 分支的导出 HEAD `eae3e430690fcc798083887b09d44e891717cead` 上累计。正式 `TRF-5.62.208`、测试 `TEST-212`。只交付**TEST-211 当前已应用状态 → 新候选**增量及**HEAD → 新候选**累计全量两份互斥补丁，单 ZIP；禁止叠加应用。
- TEST-212 只更新测试夹具、测试条件下的敌方续招槽和文档；现有正式战斗、自动 Imposter、SRAM/WRAM 布局与 Substitute 三项不作新的代码修改。
- AI 不编译、链接、执行 ROM、生成 MAP 或运行 Git Commit/Push。十五项新测试均须用户本地验收；静态核对、补丁应用、SHA-256 对照不等于 ROM 正确运行。


## TEST-214 / TRF-5.62.208 — 复杂交互优先测试矩阵（2026-10-25，开发候选）

- **基线**：用户上传 `TEST-213.zip`，导出记录分支 `常规功能备份`、HEAD `eae3e430690fcc798083887b09d44e891717cead`；源码为 HEAD 上带未提交 Worktree 的实际文件。随包 `current_worktree.patch` 已反向应用检查并可重建该 HEAD。不得把 TEST-213 当作 Git 提交。
- **目标**：保留 TEST-213 续招菜单画面缓存修复，把 15 项菜单改为复杂交互优先：玩家／敌方后手 Fly、Dig、EXT、KO、Substitute 镜像，PP/RESTORE、双向真实换入、双方变身失败及两项先手蓄力对照。场景步骤和预期以 `docs/BATTLE_TEST_BUILD.md` 顶部 TEST-214 表为准。
- **代码隔离**：只调整测试夹具、`BATTLE_TEST_BUILD` 下的敌方固定续招槽、测试标签与维护文档；正式 `TRF-5.62.208`、正式 Transform/Imposter 算法、SRAM/WRAM 布局及原 3 项 Substitute 测试不改。测试版标签 `TEST-214`。
- **开发交付**：增量补丁 = 上传 ZIP 中的 TEST-213 Worktree → TEST-214；全量补丁 = 可重建 HEAD `eae3e430…` → TEST-214（含原有 Worktree 差异）。两份只择一应用，ZIP 仅含两份补丁。
- **验证边界**：本轮做源码静态审查、基线重建和补丁正反回放；AI 不编译／链接 ROM、不生成 MAP、不执行 Git Commit/Push。所有 15 项均待用户本地 TEST Red/Blue 构建及游戏测试，不能将静态检查写成实测通过。

## TEST-215 — 续招菜单 B 键修复候选（未验收）

- 上轮实际候选为 `TEST-214`（正式 `TRF-5.62.208`），由本轮输入的 TEST-213 Worktree + 已交付 `TEST213_to_TEST214_complex_matrix.patch` 重建并核对。新候选仅为手动 Transform 成功后的第二次选招菜单增加 type 3，忽略 B，A 按原 PP/Disable 过滤确认。没有修改旧 Disable 状态继承、Mimic、原选招模式或敌方选招 AI；05/09 零 PP 测试夹具问题仍未修。
- 测试字符串为 `TEST-215`，正式为 `TRF-5.62.209`；累计 HEAD 仍采用导出记录的 `eae3e430690fcc798083887b09d44e891717cead`，不把 214/215 当作已提交。开发阶段仅交付 TEST-214→215 增量、HEAD→215 全量的互斥补丁单 ZIP，不预写 Commit。ROM/Bank/MAP/实机仍待用户本地验收。


## TRF-5.62.209 / TEST-215 — 用户定点验收后的提交收口（2026-10-25）

- **真实基线**：仍是已提交 `TEST-209 / IMP-5.62.207`，导出 HEAD `eae3e430690fcc798083887b09d44e891717cead`、分支 `常规功能备份`。208～215 全部是该 HEAD 以后的累计未提交源码状态；不能以 TEST-214、TEST-215 的版本字符串推定已 Git Commit。
- **当前候选**：正式 `TRF-5.62.209`，测试 `TEST-215`。用户已确认第二次选招菜单 B 无效，普通菜单 B 仍正常；`214.mp4` 对 01/02/06/10 主路径有观察记录，03 Dig 后段证据不足；05/09 野生敌方前置招式与设计不符，07/14 也可能不稳定。15 项不得写作全部通过。
- **保持旧逻辑**：Disable 槽号跨变身的既有状态不修改；野生敌方 PP=0 仍可抽选是旧规则，不作为正式 AI 故障修复。已通过的画面缓存刷新、Transform 续执行与 B 键修复保持 ASM 字节不变；已提交 Imposter 入场功能不重复纳入新增功能的实现。
- **本次清理方式**：当前 TEST-215 工作区 → 最终整理状态的文档清理增量；自准确已提交 `eae3e430…` → 最终状态的累计全量。由于累计差异还包含独立测试构建的场景夹具和菜单版本，此次按**模式 A**拆为功能提交与测试工具提交，并附反向隔离补丁和两份日志；执行前自行核对精确 Git HEAD 与工作区。
- **提交／验证边界**：用户自行 Commit/Push；本环境没有执行 ROM 编译、链接、MAP/Bank、正式/测试四目标或 Link 双端运行，不将静态差异回放视为这几项 PASS。TEST-214 的 05/09 测试设计缺口与未验边界留作未来独立测试维护，不混入本轮正式引擎修改。


## TEST-216 开发基线补充（2026-10-25）

- 用户本轮上传 `TEST-215.zip`，导出信息记录分支 `常规功能备份`、HEAD `92ac347531c3fe2f72597a60d91d24b7dd2e9aa2`，源码正式版本 `TRF-5.62.209`、测试版本 `TEST-215`。ZIP 不含 `.git`，该值来自导出记录，未在容器内执行 Git status。
- TEST-216 目标：正式 `TRF-5.62.210`、测试 `TEST-216`。成功 Transform 清除施术者旧 Disable 槽位／招式编号状态；失败 Transform 保留；之后新 Disable 正常运行。
- 新增测试场景 `$4f/$50/$51`：玩家清除、敌方清除、失败保留。测试状态只由 `BATTLE_TEST_BUILD` 注入，不改正式 AI、Disable 随机选择或 Link 规则。
- 开发阶段仅交付增量补丁和从本轮 HEAD 起的全量补丁，ZIP 仅包含这两份补丁。未编译 ROM、未生成 MAP、未执行 Commit/Push；用户需运行新场景 16–18。
