# CLEAN REF-412@ — 现行登记与地图边界防回归

- 共享INCBIN可有多个独立地图块标签；审计应逐标签解析，按原版房间身份保留独立ID，不可按文件名去重，也不可把Crystal专属房间假定为Gold地图。八房独立名字、无WATER和原版边框$00复核；注入缺标签、错共用资源及错边框必须失败。
- 地图头描述符按实际dw/db BANK ABI读取，不以Header命名后缀筛选；注入错BANK配对必须失败。现行连接审计核对58条、保留旧11条已审查裁切；不自动加宽连接条带。
- 图集新增时同步检查运行表末项及现行地图/Warp/地点牌/音乐/存档地点数量；历史原版预审数据不随现行数字覆盖。旧计数测试需更新仍适用的断言，而不是删除测试。
- 录像只覆盖实际演示路线；正式版闭墙、两地毯/两落穴逐条验收、Dig/Rope及Save/Continue仍须设备测试。旧MAP不是正式412新链接。ROM0不增加代码，版号缩短1字节；不推断实际链接余量。
- 非必要支线机关不提前做；原版墙壁条件和拼图状态分开，TEST通行不可作为正式事件完成标记。

详见[收口记录](docs/CLEAN_REF412_FINAL_ACCEPTANCE.md)。以下为历史记录。

---

# REF-412C@ — 地图计数与遗迹通行防回归

- 活动地图从232扩240时，412B遗漏 `data/johto_pilot_runtime_assets.asm` 的显式断言。修正固定数量、保留结构长度断言；后续更新所有并行表和显式断言，不删除校验。
- $41余量紧张；完整Warp登记表和同BANK读取者迁往$6E，公共入口保留，跨BANK GetJohtoActiveSlot调用必须保护源C，不使用返回A/flags。
- 道具房地毯仅DOWN；FLOOR到达坐标无出发记录；返回拼图室落于(4,1)而非(4,0)。落穴动画只允许匹配源/目标序号。TEST墙开放不代表正式机关完成。

---

# REF-412B@ — 隐藏房运行登记防回归

- 稳定ID和旧密集槽不移动；新增8房只追加，所有并行表同步扩展。历史审计的动态总数随登记更新，原始证据及历史合同保持不变。
- 独立图集73–77；离线角色编码0/1/2/3不等同通用碰撞码，运行查询只允许FLOOR及DOWN地毯，PIT、WALL、非法坐标/方向阻挡。不能用通用Warp图块识别文字房落点。
- 412B对象表无Warp/NPC/Sign，不提供测试入口；下批须先完成安全回程再开放墙入口。源码模拟并非ROM执行或存档验证。

---

# REF-412A@ — 遗迹预审防回归

- 隐藏墙与拼图地板是独立事件，不得合并为单个状态；共用图集必须覆盖四种组合，保留Gold优先与独立配色匹配。
- 文字房FLOOR事件只作到达，PIT是进入触发，DOWN地毯是方向触发。路径不能穿过会触发坠落的格子再走到另一出口；回拼图室需避开洞门立即再传送。离线角色编码及ROM预算不是链接或设备证据。

---

# CLEAN REF-411@ — 对战塔引导及地图属性防回归

- 同步移动开始前必须完成新地图NPC逻辑坐标到屏幕坐标的投影、朝向与动画初始化；不能依靠终点写回或固定等待掩盖过程错误。静态路线连通不证明逐帧渲染正确；检查真实汇编初始化、错误注入及跨图录像。
- 门格与普通地毯不是同一触发属性。横向进入门格须同时登记通行和禁止横向Warp；保留原版坐标、向下触发与墙边界。原版电梯是挑战流程而非自由交通，阶段性回程不得反向驱动正式门位调整。
- GATE与INDOOR按原版环境逐图核对，自行车许可不能按共享图集或“门房”名称批量放行；Crystal对战塔门房固定Route36音乐与骑车许可分别核验。
- 正式挑战结束事件和未接入的宝可梦/训练家数据后置；用户认可引导不等于所有设备项目通过。旧MAP不能证明新链接空间。

详见 [正式收口记录](docs/CLEAN_REF411_FINAL_ACCEPTANCE.md)。

---

# CLEAN REF-410@ — 对战塔物理地图第一阶段收口

用户反馈410E画面比410C/D明显正常，未报告新的明显问题，要求复核后清理；不视为所有通行、存读档及设备场景逐项通过。以正式409（410D导出HEAD `532ca236410e72aa9e061423dbc7366c5f09b225`）为记录基线，保留410E运行行为，仅去掉版本字母；模式A功能、工具分两笔。当前未能取回完整源码及原版参考包，已核对累计410D及410E增量补丁可读内容、完整二进制与既存原版SHA256、补丁变更范围；不宣称全工程门禁或重新编译通过。实际工作区需按交付指引再核对。

新增对战塔门房、室外、大厅三张物理图（ID226–228），活动地图229、方向Warp779。40号道路采用Crystal完整布局（34/180块差异，430水格），复用Gold普通素材和配色；碎岩(7,11)、(6,9)、(7,8)及路牌(14,10)遵循Crystal位置。对战塔独立室外图集在VBlank分发中跳过不兼容的旧动画；不影响普通道路动画。保持96图块窗口，塔身仍简化而非完整Crystal还原；大厅专用色板、剩余三张室内图待独立物理地图专项，NPC、道具及对战事件不开发。不新增WRAM/SRAM和存档结构。

后续移植遵循：选定区域先采用完整Crystal布局及物件坐标；同类图形/配色优先Gold，Crystal独有图形及专用配色优先保留Crystal；独立复核metatile、碰撞、Warp、图块动画、VRAM占用、菜单恢复及旧档坐标。不得把静态图集渲染等同于设备验证。

详见 [正式收口记录](docs/CLEAN_REF410_FINAL_ACCEPTANCE.md)。

---

# CLEAN REF-409@ — 水晶补充地图及资源准备正式收口

同数字tile ID不等于同语义素材；百货楼梯4个8×8图块虽同为GRAY，Gold/Crystal原图相差77像素，必须优先选Gold同用途图形。新布局须核对RGB5、metatile、碰撞、Warp和旧档坐标。占卜屋改8块导致13个原可站立格变墙，升级前离开改造区。

遗迹候选五套图集按(像素, palette标签)去重后42/92/93/92/95图块，仍为离线ABI；不能将离线角色编码当运行值、将FLOOR到达事件当双向Warp，不能为增加地图数绕过隐藏墙与落穴安全回程。完整参考包通过 `--reference-root` 显式传入总门禁，旧MAP不证明链接余量。

---

# CLEAN REF-408@ — 城都地点牌显示策略正式收口

- 地点牌不是每次地图切换通知；物理地图ID、Town Map/Save名称及实际弹牌身份独立。进入named房屋显示、精确返回所属室外区域时静默更新为父区域身份，不能仅按城市名单或共享运行handle判定；否则野外房屋/Switch Room会漏判。
- 标准外墙POKé/MART/GYM无需重复提示；卡吉特殊商店没有MART字样，保留独立名称。所有住宅保留专属名称，百货保留楼层。中立过渡与继承父区域不是同一语义。
- 新地图须同时审查合同角色、名称分派/楼层、父区域及方向性返回表，维持两侧区域保护和前置身份读取顺序；错误注入验证漏登记/误分派。不借清理修改用户已验收的运行指令。
- 旧Gate/Bike三项源码检查失败在407已存在，独立处理；仅修正审计的门房覆盖集合，不更改骑行或音乐代码。

详见 [正式收口记录](docs/CLEAN_REF408_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-407@ — 城都剩余固定地图登记及歌舞厅正式收口

- Gold TryStep 优先于 TryJump；HOP_DOWN为可行走地面，不能把12个原始属性格全部变成必跳。歌舞厅X=1、10下一格为FLOOR，另外十格受墙阻挡时才向下跨两格跳落。E=0普通通行直接返回；跳跃失败必须恢复E=1，起跳/落地守卫共用精确表。
- 新地图登记不等同于开放入口；浅葱废弃住宅无有效Warp，捕虫大会只注册4条外出路线，事件及比赛入口仍禁止。
- Gold map宏电话字段非Fly标志，ROUTE/TOWN才是室外环境；独立核对港口隔离与原有跨区交通。
- 总表扩展后同步现行维护测试、Town Map/Save、Warp、Gold边界及地点牌登记，稳定ID负向注入须动态选取。迁移检测器/描述符时核对真实跨BANK调用。

详见 [正式收口记录](docs/CLEAN_REF407_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-401@ — 吉花、桔梗、桧皮、满金及34号道路正式收口

- 新增建筑保持原入口序号和旧城镇专用方向分派；侧门按真实出发侧、目标侧及站位核对。
- 地图头H/W、实际碰撞DE W/H、INCBIN长度和行步长必须联审；复用图集不等于复用环境色表或剧情初始化。
- 图集头及配色表跨BANK迁移应检查调用、原表内容、返回寄存器和旧关都图集；旧MAP不能代替新链接结果。

详见 [正式收口记录](docs/CLEAN_REF401_FINAL_ACCEPTANCE.md)。

---

# CLEAN REF-397@ — 城都道馆及若叶镇正式收口

- 运行地图头db顺序H,W，碰撞DE顺序W,H；必须解析实际ASM分派、INCBIN及步长，不能只模拟原版尺寸。396A入口卡死根因及负向用例见 `docs/REF396A_GYMS.md`。
- 圆朱33个原版Warp超过128B/32条缓冲；移除无入站引用的普通地板对象，未登记落洞阻挡。
- 推石目标必须检查原生角色格与精灵占用，保持远调用坐标ABI；指定石落洞在实际移动完成后确认，图块与碰撞共享持久状态，复用事件位而不扩大存档。
- 图集复用不等于联盟场景复用；按稳定ID隔离初始化，检查实际RGB5、方向地毯及到达行为。
- 音乐登记表迁BANK后使用远调用；实际余量以新MAP为准，不能把预估当成链接结果。
- 地点牌统一待办（用户要求）：烟墨道馆1F/2F统一只显示“Blackthorn Gym”，同一建筑内部或频繁往返地图集中评估是否抑制重复弹牌；保留实际地图ID、楼层及Warp。此次不修改烟墨地点牌，主角家上下层已经共用名称。

详见 [正式收口记录](docs/CLEAN_REF397_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-395@ — 电梯、港口及交通边界

- 城都电梯必须按稳定地图ID及原版Warp序号确定动态目的地；预留存档字节用于楼层，长度不变。
- STAIRCASE自动下行、LADDER原地，方向地毯按实际Warp核对；颜色核对最终RGB5，地点牌核对独立身份。
- 新活动地图须同步汇编ASSERT、表长度、脚本及JR距离；394A五处JR和一处数量断言修正已包含。
- $42容量紧张时可迁移只读资源，但须保留BANK感知读取；实际余量必须用新MAP确认。
- 港口地图与跨区剧情解耦：浅葱登船原港返回，枯叶港暂封闭，旧渡轮站不改，不擅自开放跨区交通。

---

# CLEAN REF-393@ — 四组地图及楼梯、配色、地点牌正式收口

- 多版本累计收口按实际HEAD至最终差异划分，只提交一次功能、一次脚本；运行INCBIN/INCLUDE依赖不得随离线资料隔离。
- 核对原版STAIRCASE到达自动步与落点安全，不把LADDER、方向地毯、传送板一律作为普通楼梯。
- 颜色必须审计地图环境、tile色号、最终RGB5和共享图集的地图ID分派；地点牌必须核对实际名称指针、楼层和18格宽度，而不只是登记。
- 用户反馈不等于所有实机路径或新MAP已验证；保留后续配色和剧情边界。

详见 [正式收口记录](docs/CLEAN_REF393_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

以下开发候选及更早记录为历史。

---

# REF-393C@ — 全活动地图地点牌补漏

- 地点牌有分派不等于会弹：当前名指针与楼层相同会取消提示。独立场所需要独立物理名称指针，或经过审计的特殊身份标记；Town Map/存档地名不应因此被替换。
- 普通房间继承城市地名、过渡门房/电梯继承前一地点，保留不重复弹牌。白银山Room编号不能当作实际楼层；所有单行地点牌（含楼层后缀）须在18格内。

---

# REF-393B@ — 广播塔楼梯与城都背景配色复核

- Gold/Crystal COLL_STAIRCASE到达向下自动走一格，LADDER/方向地毯不能按名称一律套用；测试必须从原版行为提取而非自证。
- PALETTE_DAY并不等于户外：INDOOR/GATE与CAVE/DUNGEON分别取原版色组；同时审计tile标签、RGB5以及地图ID分派。共享图集不代表同一环境。
- 新配色分派放$60，$2C原有分派缩短，未增加色表长度；不侵占ROM0。

---

# REF-393A@ — 图集复用与门禁

- 图集相同不代表地图身份相同：机关房复用联盟图集，须按稳定地图ID跳过联盟入场初始化，避免污染旧联盟状态。
- 原版门、梯、方向地毯分开判定；未接通的电梯入口保持碰撞阻挡，不因原版Warp记录存在而开放。
- 动态机关采用原版回调后的开放地块预览，不能称为已实现开关或搬箱剧情。
- 新活动槽应从现行登记表推导，故障注入不能继续使用已激活的槽。

---

# REF-389@ — 浅葱灯塔六层正式收口

- 原版Warp对象不等于出发路由：40个对象中12个落地普通FLOOR仅保留到达序号，不能登记反向Warp；28个有效出发点加城市入口29条。复用烧焦塔坠落动画。
- Gold独立96 tile窗口可用，Crystal 6F超出窗口，不混用；运行2bpp须独立对照原版图像编码。
- 活动槽跨128（124–129），同步地图登记、地点牌、离塔及城镇地图合同，不能硬编码旧总数上限。
- 用户反馈没问题，不虚构逐层设备测试及正式MAP；运行逻辑仅去版号A，保留旧待办。

详见 [正式收口记录](docs/CLEAN_REF389_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# REF-388@ — 铃铛塔12图正式收口

- 入口楼梯及7F机关存在同图Warp，重定位也须按站在Warp标志抑制反触发；后门原版左/右方向地毯不套普通门向南自动移步。
- 塔楼原版角色格与跳跃边不同：116格/120方向边；跳跃起点与落点查表分派不得覆盖白银山旧分支。Gold后门独有，Crystal入口目标不同。
- $35仅余35B；完整Fly Town Map Helpers原2623B迁至$5F，保留动态远调用。新增70B浏览表/名称；音乐、地点牌、离塔为浮动ROMX段，实际布局待链接。逐固定BANK核算共享表及JR跨度，不使用旧MAP作为链接结论。
- 屋顶按现工程DAY配色及户外环境，原版AUTO昼夜未新增；九层塔内Dig/Rope统一返回圆朱市塔门外(37,8)，不实现原版动态来源回程。NPC、凤王、道具、遇敌及剧情门禁后置；不增加Fly目的地、地标、存档结构。

高层连续跳跃落点可兼作下一次起跳点；源码拓扑不能替代真实按键和Warp到达状态。原版传送板专用音效未单独接线；传统屋运行2bpp应补独立重编码/字节负例。以上作为后续事项，本次清理不改运行机制。

详见 [正式收口记录](docs/CLEAN_REF388_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

以下为历史记录。

---

# REF-387 — 塔楼物理接线、原版动画及固定BANK容量

- Gold/Crystal三层布局及角色一致；楼梯为踏入Warp，1F出口地毯为向下碰撞Warp；桔梗市原版门(23,5)由(23,6)向上进入，返回自动南移。楼梯落点站定，沿用地图进入的防重复Warp机制。
- 原版摇柱10个tile各5帧，0/1/2/3/4/3/2/1帧序，128相位/80次完整16B写入；独立调度及Gold冻结帧，不套水面/瀑布VRAM读取校验。保护地图加载、战斗、BG传输、VBK0、VBlank模式及LY范围，重载复位。源码模型不是PPU实测。
- 新图集同步头表、调色板、Warp tile、环境、角色、地图登记、音乐、地点牌、存档及既有地图审计器。复用地标6，不新增红点或Fly点。
- 旧386 MAP中$35余8B，新增浏览记录12B、索引3B、名称13B使该BANK超20B；55B Warp Destination Helpers是受挤压而非自身增长。其唯一远入口jpba使用BANK(label)，迁至$5C不需要ROM0跳板；保留长度$37断言和动态BANK ABI。新增地图须核对共享登记表所在固定BANK，而非仅检查新资源BANK。
- 用户手机修正 `JohtoPilotGateDoorWarpMatched` 中Route31分支为JP；新增Violet塔门处理后该相对分支跨度139B，超出JR范围。保留长跳转及专项负例。现行ASM预检仅对明确支持的ROMX片段计算位移，不能替代全局RGBDS链接；新MAP仍需设备确认。

以下为历史记录。

---

# REF-386 — 洞内运行与原版动画/水流合同

- 原版Gold CAVE $40 XOR=$81，Dark Cave $40=$66；图块编号一致不代表2bpp字节一致。第二洞必须同时注册水面/瀑布调度和真实字节校验，保留19阶段缓冲写回、VRAM/VBlank保护及菜单重载；不得放宽坏读守卫。漏选校验会在phase 8重复重读。
- 自然冲浪碰撞与主动Waterfall资格分离。普通Surf可纵向进入瀑布，下一步共享CURRENT_DOWN强制回落；主动HM优先UP。52瀑布格124有效方向（14底部入口、10顶部入口及反向、76内部方向），横向及陆地不可误入；北边界没有上方水面，阻挡后取消攀瀑并回落。检查真实碰撞、Target、Inject、AfterStep/Stop，不以无状态图可达性冒充状态机。
- 第一洞Flash手动资格、访问组、地图调色板及跨层亮度独立。空闲事件00E保存1→2的亮度，室外重新进入清位，联盟重置保留高两位；旧洞内存档不能推断历史亮度。保留手机修正的暗洞JP长跳转。
- 正式385已提交的外围资源不重复加入。洞内实际运行所引用的Gold地图/碰撞/图集归功能，Crystal对照及未引用的几何/图片归工具；洞口必须恢复原版掩码而不是把未激活候选当运行资源。109地图/331Warp/58连接/51地标；独立检查旧地标索引及全部Gold地图边框。

以下为历史记录。

---

# REF-385 — 外围地图原版接线与正式阶段边界

- 门房西侧#7/#8为DOWN地毯，目标Route28 #2 `(33,5)`；返回门房#7。东侧#1/#2保持封闭。DOOR返回室外自动南移，地毯不套用普通门逻辑。中心复用联盟图集不能触发联盟挑战重置。
- 原版Route28/山外是WEST -9/EAST +9块的直接连接。实际连接条带（源偏移、目的偏移、行数）为(137,0,12)/(0,335,9)，缓冲区390/624字节，原版普通地面跨界y12/13 ↔ y30/31。必须审查源/WRAM边界、真实可达入口和可见预览，禁止把短到长的连接机械加三格；错误注入覆盖源偏移、行数和原版碰撞不匹配。
- KANTO草丛tile $52（metatile $0B），原版80+84格，复用Route23时草丛遮挡标记与普通移动碰撞是独立合同。检查共享GetGrassSpritePriority、图集/调色板和自行车地形；不得把水、Cut树、跳崖变成普通地面。HOP角色描述起跳格，核对两格后的落点。
- 分阶段正式提交须同时隔离运行和专属离线资料；385原版及几何合同仅含四张外围图，洞内专属参考与审计留待386。385只启用197–200，201–204仍无活动槽、无洞内运行入口。山外原版洞口图块保留，专用运行掩码只清除(18,12)向北位，移除洞口Warp登记；候选原版掩码不直接用于当前运行。后续386恢复原版入洞方向位及双向Warp，审计必须重新执行。
- 旧版MAP $2C余222B，房屋96B调色板单独放$5C、外围运行放$5A，不挤占旧调色板表。最终链接容量只能用用户本机新MAP核实。未改存档布局。
- 现行总门禁不得只跑新增测试：Save/Continue精确槽索引、地图边界/连接计数、短到长连接合同、原暗洞自行车已有骑乘分支的JR/JP等价检查必须同步维护。错误注入必须确认源码确实变化且对应检查失败。详见 `docs/CLEAN_REF385_FINAL_ACCEPTANCE.md`。

以下为历史记录。

---

# REF-384 — 联盟物理地图、落点与持久锁门

- 大厅原版9×7、完整96图块/64 metatile，不能套用缩减共享中心；柜台后5个隔离地面保留。Route23双门UP进入，南地毯DOWN返回室外门后向南一格；二楼-1动态Warp不开放。冠军北梯Gold y=0、Crystal y=1，勿混用布局/图集/碰撞；实际引用须在96图块窗口。名人堂不继承冰洞动画。
- 同图集四天王的原版Warp编号正确仍可能沿用来源XY；`DungeonTilesets` 必须登记 JOHTO_ELITE_FOUR_ROOM，保留Continue `$ff` 守卫。逐条检查26方向Warp的真实Header、目标编号、注册路由、目标坐标、同图集加载分支；楼梯踏入与南侧方向地毯DOWN分开。不能以离线开放预览的可达性替代实际锁闸碰撞。
- 384G录像中的南闸消失是临时按DOWN主动换块，已撤回；384E预开北门也已撤回。原版初始南开北闭，四步UP、Strength、earthquake 80后关南门；前四房(2,7) block $2d→$2a、冠军(2,11) $3f→$34，北门$22/$37。四天王等音效结束、冠军不等。未胜利不开北门，本阶段锁房由用户明确接受。
- 真实WarpFound2的wd736.0及精确南侧坐标决定入场，不能用会被覆盖的wDestinationWarpID。脚本位3/4仅暂存；D7CC bits0–5复用空闲事件，关闸前记入场；块加载后首次绘图前恢复南闸，大厅仅清六位，菜单重载不得重置，关都事件不动。旧384G房内存档无历史标志，不推断旧状态。
- 物理地点牌与公共地标分离：六房独立名、Town Map/Save仍地标45。Save/Continue测试须逐一覆盖全部活动槽（新增95–100均45），不能停留在95地图旧合同。保留原版及开放预览离线合同供后续胜利开门开发，不把预览当成当前生效运行资源。

详见 `docs/CLEAN_REF384_FINAL_ACCEPTANCE.md`。

---

# REF-383 — 地图接线、离洞返回与浏览防回归

- Gold/Crystal 冠军之路同布局；#8 PIT→#9 FLOOR 只到达，#10 对接Route23，原版ordinal一基/运行索引零基；门房东西封锁不得因北侧接线解除。
- 普通DOOR/CAVE自动南移一格；方向地毯不自动走，按真实室外来源记忆，不可合并左右入口。桐树林/冠军之路内部往返不可覆盖来源；复用原闲置事件位并保留旧档默认。
- 地图底图独立于OAM锚点：20×18图块，屏幕坐标(X−8,Y−16)。仅迁移白银山 `$0d`，旧点恢复 `$14`；代理地标不代表实际连接，不加道路或图标。11×2名称区与30字节wBuffer分别审计。
- 上增下减、首尾循环；调整地标顺序须同步两个索引表和活动槽坐标。龙之祠堂物理名称与龙之穴公共地标是379精确例外，不可因此放宽其他名称检查。
- JR与JP同条件/目标均可合法；注入必须匹配当前指令并证明源码确实变化。现行门禁必须实际执行地图总表检查，历史迁移合同不等于当前合同。详见 `docs/CLEAN_REF383_FINAL_ACCEPTANCE.md`。

---

# REF-382：菜单白屏回归与 VBlank 调色板优先级

- 用户对照确认 REF-375 正常、REF-376 起出现城都菜单返回白屏；最早关联提交为 `1110cc2a`（Gold 漩涡列岛地图及海水/漩涡/瀑布动画接入）。REF-376 晚 VBlank 地图动画分派和海水颜色恢复是当前最可信的静态回归线索，但没有 PPU 跟踪或逐提交 bisect，不能把推断写成硬件级唯一根因。
- REF-382 保留两项核心时序约束：Window 自动传输期间先释放海水调色板暂存所有权；当 BG/OBJ 调色板仍待提交时，推迟可延后的地图动画分派，让既有调色板消费者优先执行。必须保留 map-load guard、`W2_DrewRowOrColumn` 互斥、LY `$97` 门槛和硬件写入后的真实 ACK；不能通过提前清零待提交标志伪造完成。
- 不要将 Flash 询问画面误判为菜单返回回归：本项目录屏 MP4 可在末尾附加 `GBPK-INPUT-LOG` UUID 数据。必须先解析按键日志的 pause/resume 时间；本次录像在视频 17.261s 暂停，墙钟 34.326s 后恢复，期间有 120 条按键事件，恢复后的询问不能证明菜单返回立即重复触发。
- Party OAM `$CC5B` 起 `$60` 字节复制范围与 `$CC95/$CC96` 符号地址重叠，是独立 WRAM 生命周期审查项；没有确认调用时序前，不要将其直接归因于白屏或 Flash 录像现象，也不要恢复未经审计的候选地址迁移补丁。

---

# REF-381 正式收口：白屏试验撤销与验收边界

- 用户报告381G补丁不能消除城都Party菜单返回白屏，按用户要求完整反向撤销其WRAM迁移、断言及相应审计。原OAM缓冲区重叠是已知风险，但不能据此断定白屏根因；保留问题并在下一轮独立定位真实返回路径，不把无超时等待或VBlank假设写成实机结论。
- 版本从正式380收口至381，保留381F运行逻辑；候选命名的ASM、冻结原始数据及专项测试仍有引用，不为整理命名或删除审计证据而改变代码。
- 旧381G MAP仅为历史证据，正式版需用户重新构建。无独立Gold/Crystal参考根时不得声称独立原版对照完成。

---

# REF-381F：相对跳转距离与Header登记顺序

- 新增分派即使没有改变旧分支，跨越的指令仍可能把JR推到-128..127字节外。381E自行车B1F分支为-138B，地面碰撞Blackthorn B2F为+143B；同Bank条件JP保留条件与目标，ROMX各增加1B。现有ASM符号检查不等于距离检查；两段直线分派增加精确指令尺寸预检，未知指令拒绝估算。其余ASM相对跳转和真实Bank布局仍由用户构建验证。
- 活动Header登记按真实dw指针/db BANK(指针)配对解析，不能按RuntimeHeader命名过滤后zip到活动槽。缺失、错误Bank或重复登记必须失败；添加连接Header后同时验证26/27边界错误注入及全部92槽身份。独立Gold和Crystal都接入，不能用跳过测试代替通过。

---

# REF-381E：活动注册必须覆盖真实公共调用与既有门禁

- 候选地图不能只替换Header；稳定槽、源/运行描述符、选择器、Warp/连接路由、地图profile、Town Map/Save/Continue、GSC音乐均须同步。门房中性地点牌与独立角色通行合同不同，不能直接套Park Gate碰撞。
- 原版门房8个对象保留ordinal，仅登记两个通向26号道路的对象；六个外部坐标保持碰撞关闭并拒绝Warp。共享ABI以E或已明确保留的carry返回，不使用callab会覆盖的A/BC/HL。
- 冻结的历史资源哈希不可重写；活动合同按真实新增图扩展。旧测试中88/264/54等现行计数更新但旧槽位逐项断言保留；Fly按独立Crystal profile确认，不能从运行flag反推原版。连接记录允许同一db行的多个字段，仍逐字段检查源/目标/长度/坐标/视图指针。
- $55原4KiB候选段保持预算，新增适配独立ROMX小段；不扩大ROM0或WRAM/SRAM。静态通过不代表实际链接/滚屏/存档/实机验收通过。

---

# REF-381D：连接Header与活动登记必须区分

- 连接预览不仅有三列条带源/目标，还要核验目标宽度、Y对齐（+90/$a6）、X对齐（0/79）、视图指针（17/86）及所有近指针同Bank；原始Route26布局不能混用梯阶重映射后的运行布局。
- 新稳定ID223不等于活动槽。候选Header、源/运行描述符、Warp/连接登记数据与实际选择器隔离，六个未实现门房出口不入候选路由。状态包装从WRAM读取地图/方向，以E返回；必须经实际匹配Warp/活动槽/共享技能调用授权，不能把候选几何结果当作最终许可。

---

# REF-381B：资源复用与短图向长图的侧边预览

- 26号道路复用380梯阶$91，Park Gate的实际图块和色号匹配冠军之路门房，不代表现成Park Gate专用运行逻辑兼容；South Gate图形相同但色号不同。原始角色/对象保留独立，未来真实注册前必须守住六个外部出口及两个内部返回地毯的原始ordinal。
- 27东→26西偏移-45，三列完整预览需12行而非9行；反向+45条带落在目的第48行起。现行保守视口模型仅证明候选完整条带不欠填，真实Header、同Bank镜像、实际通行和设备滚屏仍须激活后测试。局部profile编号不等于稳定ID，跨Bank不能直接信任A/carry结果；保持现有callab ABI。

---

# REF-380：新增地图不能只登记入口和功能标签

- Crystal 图块编号与旧 Gold 相同不代表位平面字节相同；瀑布 `$40` 原版XOR `$81` 与旧图集 `$66` 分开，错误读帧继续拒绝。检查真实动画分派、逐阶段滚动写回、菜单/重新加载重置、晚帧第二次VRAM访问及重试；源码指令模型不是PPU实测。
- 冲浪角色有普通和队伍详情返回两套恢复路径；新增静态洞穴图集须同时覆盖，手动取消Surf也要走空间靠岸判定。骑车许可按原版可站立LAND_TILE角色，不能只列普通地面，也不能放宽水、墙、浮标等碰撞。
- HOUSE原版背景色不能凭门房色号推断；对照实际RGB5及图块色号，使用独占空闲槽，保留文本框/室外工程统一风格。新增水面接缝同时验证边界、Surf与邻图预览；两个洞口分别保存回程来源。
- 真实用户ZIP优先于先前交付补丁重建；选定Worktree patch可能遗漏本地文件（本轮招式表）。正反向重放须比对完整文件内容及Git模式，不能把暂存区故障推断当成已证实的手机报错。

---

# REF-379：水晶版洞穴地图、图块窗口与 Warp 计数

- 同图两个小洞穴仍是1F；B1F 的水晶地形及独立祠堂按真实 Warp 序号、碰撞角色和到达语义接入。不能因使用室外图集就认定可 Fly/使用 Flash，BUOY/HEADBUTT_TREE 不能当 WATER 或 FLOOR。
- 水晶图块需按实际使用编号重映射到96图块载入窗口；保留源图形/色号与冻结资产指纹。Gold B1F 对照资源虽不再运行时引用，仍用于原版差异审计，不作为临时垃圾删除。
- 方向 Warp 总量257已超过8位上限，查表使用真实表尾而非8位计数；新增地图必须同步活动登记、描述符长度、碰撞分派和到达合同。BANK $42 在379C真实 MAP摘要仅余2 B；下次新增描述符必须先审查布局，勿盲目追加。ROM0安全线64 B。
- 正式收口仅去候选字母及整理维护文档；用户确认未见问题不等同于每项均有独立录像或严格 MAP 指纹。新正式 MAP 必须用户实际生成。

# REF-378：正式收口与描述符实际结构

- 版本门槛可兼容历史最小夹具，但真实工程入口不得缺失 ROM0 SECTION、GameVersionText 标签或一致 canonical。版本注入只修改真实 DB。
- 描述符 ID 数量相同不等于实际汇编记录相同；表内 IF 0、额外数据、指针/BANK 不匹配均拒绝。新增地图遵循既有7字节 ABI，同时更新稳定ID、实际分派与 Gold 验证，不要求提前为未移植家族重构。
- 增量补丁及 README/INSTALL 必须指向同一个已确认工作区；不要把上一候选当作已应用状态。现行测试应随实际功能更新，历史冻结测试保留历史合同；停止为追求全部历史 PASS 扩大治理。

# REF-378A：身份解析、实际故障注入与优化模式

- 不能只统计行首 DB 而容许其他汇编指令；条件汇编、重复/行内 DB、非法数字及重复 canonical 应拒绝。版本变更按活动匹配跨度更新，注释不参与。
- Python -O 删除普通 assert：项目自有顶层工具的运行检查改为显式抛错，pytest 断言保留；统一入口拒绝优化模式。
- 审计控制流不能以字符串存在自证：门房 BG/OBJ 身份分支和冲浪 helper 应检查实际指令顺序，注入绕过/提前返回。真实地图登记、运行时分派与既有 Warp 审查清单必须交叉核对。
- 静态 MAP 布局/容量一致不等于新构建。严格模式要求独立用户构建指纹；记录模式仅能在用户完成真实构建后执行，不代表链接已发生。

# REF-377：版本门槛不能等同于某个版本白名单

- 仅升版就导致历史功能门禁失败，甚至使已启用的 Waterfall 回落至旧禁用分支。现行功能门禁统一用 `tools/rpp_version.py` 的最低版本比较；禁止逐版本补名单。故障注入必须动态取实际 `db`，且验证确实改动了源码。保留功能检查及负向用例；新旧阶段按实际里程碑比较。
- 版本门槛和精确身份不是一回事。REF-375A..M 实际属于正式 REF-374 的开发候选，正式版晚于相应开发版；MAP/ROM/源码版本、指纹必须精确一致，历史冻结快照不得机械放宽。未来版本仅改版号的隔离测试须通过现行门禁，不允许制造新 MAP 或把历史审计冒充当前验收。

# REF-376P：不能把指令存在等同于正确执行，也不能把 MAP 符号相同等同于当前版本构建

- 楼层后缀必须验证完整控制流：地下 bit7 条件、普通空格、Mansion/Seafoam 仅地下层省空格例外、十位数/个位数及终止符。独立故障注入，保留正确运行 ASM。
- MAP 容量和新鲜度分别判定：严格门禁必须读取实际 `data/game_version.asm` db 与 RPP 版本说明中的当前版本、Red MAP 条目，三者一致才可接受；仅有相同符号、相同余量不够。没有原始编译记录不得伪造；同版本修改用用户成功构建时记录的输入及 MAP 指纹复核，指纹不是编译真实性证明。历史 O 110 B 不算 P 链接结果。

# REF-376O：楼层状态每个分支都要查，MAP 证据不能跨版

- `.newLandmark` 与 `.storeWithoutShowing` 独立保存名称和楼层；只查 `cp b` 仍可能漏掉任何一个保存。分别做删除故障注入，保持正确运行 ASM 不变。
- ROM0 实测低于64 B 不能正式封版。仅在原已选 BaseStats Bank 后搬移主体，保留 HOME 原返回 Bank 和寄存器；禁止误用 callab；新 MAP 必须有正确 Bank 符号及足够余量，历史 MAP/静态字节估算不是新链接。实际工作区中的 JR→JP 修正不得丢失。

# REF-376N：地名通过不代表楼层通过

- 新地图复用公共地名时仍要逐一登记 `wMapNameSignFloor`；同名多层不能只核对 HL 地名指针。现行 `johto_map_name_sign_audit.py` 为每个 named 活动图检查实际 B 返回值、共享零楼层路径与 name+floor 比较，防回归包含错误楼层、遗漏楼层、缺合同、旧洞退化。无明确 Gold 楼层数据的子洞必须记录推定与资料缺失，不能写成原版已证实。公共 Town Map/Save 地标保持独立，禁止为了楼层牌修改公共地名或新增存档布局。

# REF-376M：多入口暗洞不能复用错误的 Dark Cave 回程，物理对象不能随事件一起漏掉

- 同 tileset 不等于同入口或同用途。新增洞穴应逐一审查 Gold CAVE/DUNGEON、Dig/Rope 源入口、真实目标 FLOOR、存档有效标记、内部 Warp 保留、Bank ABI；不能使用共享 $FC/last-heal 推断出口。既有洞穴进入新 ROM 时未登记锚点必须 fail closed，不消耗绳。核对实际未引用存档位而非盲加 SRAM。
- Gold `object_event` 里的 Strength 物理石头属于地形机制，即使排除剧情和道具也需检查。Whirl B1F (23,26) 原版 FLOOR，推动目标是真实二格目标而非石头现坐标；保留其他 sprite 碰撞、旧 Kanto/Burned Tower/Ice/Mortar 路由及 carry ABI。固定 Bank $03 不再增长，搬迁 dispatcher 后 predef 仍只消费 WRAM 结果字节。地图回程模型应计入新物体初始占位，不能冒充全部动态状态或实机测试。

# REF-376L：洞口到达步出必须按 Gold 碰撞角色分类；B2F 瀑布要在 VBlank 预算前段更新

- 不要把 Whirl Islands 八图的 `JohtoPilotGateArrivalStep` 整体 `ret z`。Gold 17 对双向 Warp 的目的地角色不同：`CAVE` 到达要模拟一次 `D_DOWN`；`LADDER` 到达原地站立；`WARP_CARPET_DOWN` 到达也站立，玩家按 DOWN 才触发出口。四个 Route41 外口的 CAVE 步出原已存在；本轮补齐 B1F `(17,21)` 与 B2F `(7,25)` 两个 CAVE 目的地。
- B1F `(17,21)` 下方是 Gold `HOP_DOWN`，不能把角色表改成普通 FLOOR；标准 `PlayerStepOutFromDoor` 的模拟 DOWN 会继续走原版落差处理。B2F `(7,25)` 下方为 FLOOR。NW/NE/SW/SE、连接洞穴和 Lugia Chamber 的 DOWN carpets 下方是 WALL，绝不能统一自动步出；内部 LADDER 也不能被改成 CAVE。
- Whirl B2F 的 waterfall block `$2C` 使用 tileset tile `$40`。其 `JOHTO_DARK_CAVE` header 保持 `INDOOR`，由 buffered cave-water animator 专门更新 `$40`。该 VBlank hook 在大量图块/精灵传输后执行，旧 `$96` 扫描线门槛可能让相位反复延后；把 waterfall 调用放在 hook 的其他移动图块写入之前，并保留 LCD mode1、VBK0、map-load guard，安全窗口最多到 LY `$97`（LY<`$98`）。静态源码检查不能证明手机帧率，必须用连续录像确认水流确实变化，且菜单/战斗/换图不污染图块。
- 相关审计：`tools/johto_whirl_islands_stage_376f.py` 对34个 Warp 方向按 Gold 目标角色逐一 trace；`tools/johto_mortar_name_water_374m_audit.py` 与 `test_ref375k_waterfall_vblank_safety.py` 锁定 B2F 动画调度和时序边界。

# REF-376K：同洞家族最后一图的边框、出口与 ROMX 路由

- B2F #3 是 Gold CAVE 踩入型，洛奇亚洞穴 #1 是 (9,13) DOWN carpet；不得把两者统一为 STEP_ON，也不能强制到达后多走一格。
- $0F 边框属于原版水域，20×18 格边界须独立限制，不能继承 B2F 的 20×36 高度。
- 自行车入口函数已在 $2A，不是 ROM0；连续稳定 ID 52–59 使用精确范围，越界不能套用洞穴策略。
- 只移植物理资源、碰撞及回程，不引入银色羽毛门槛、洛奇亚事件或遭遇。静态通路不是实机验收。

# REF-376J：跨 Bank 角色探测与单向回程资格

- `callab`/RST $18 会覆盖 A、BC、HL，不能直接跨 Bank 调用以 B=Y、C=X 输入或 A 返回角色的函数；在目标 Bank 内读坐标并 `cp 9`，以 Z 标志返回。
- 单向跳崖恢复前要同时审计 Surf 有/无和 Waterfall 有/无的可达/可返图。无 Surf 时开放 NE (12,8)/(12,9) 会有120格不可返；本轮以徽章许可、队伍招式联合守卫，保存并恢复菜单选择临时字段。
- B2F 宽20高36格、边框 $2E，不得套用其他岛洞的宽高或边框。原始 Warp ordinal #3 对应未开放洛奇亚洞穴，不得删除而移动 #4。

# REF-376I：多层回程有向图与原始 Warp ordinal

- B1F 接入不意味着 NE 所有跳崖即可开放：封闭 B2F 时完整跳崖有 107 个静态可达但不可返回的格子。暂禁 NE (12,8)/(12,9) 的右跳，仍留原版前方 WALL；其余6个右跳恢复。连接洞穴虽登记，普通路线还不可达；不把登记数冒充完成 R2。
- 禁止删除中间的未开放 Warp 行，否则 Gold 后续目标 ordinal 错位。保留 B1F #7/#8 和 SW #5 真实编号，未注册且碰撞封闭。内部梯子 STEP_ON、下出口 carpet 站立再 DOWN；内部 Flash 调色保留，不能每层重置为暗色。
- 有向通路模型是源码层检查，不等于设备可回程。无最新 MAP 不标记真实 ROMX/BANK0 余量。详见 `docs/REF376I_WHIRL_B1F_RETURN_STAGE.md`。

# REF-376H：一向跳崖与分阶段回程

东北岛若在 B1F 尚未接通时开启 Gold HOP_RIGHT，静态有向图中存在可进入但无法返回入口的格子。本轮临时将 NE role10 和全部未启用 LADDER role8 视为 WALL；原始 .blk 和角色表不改。B1F 接入时应完整恢复原版方向跳跃、梯子、落点及过冲保护。

# REF-376E@ — Gold 潮旋踩入强制旋转

Route41 四处 $07 漩涡允许冲浪进入，真实步结束后执行 Gold 16 帧原地旋转／8 帧反向旋转退回／16 帧原地旋转及最终朝向；复用正常坐标、滚屏和 VRAM 条带更新。$36 已消除地块正常通行，浮标不变。保留376D消障与海水、接缝、存档，不新增事件或岛屿 Warp。无新 WRAM/BANK0 指令，未编译或实机验收。详见 `docs/REF376E_WHIRLPOOL_FORCED_MOVEMENT.md`。

## REF-376D｜潮旋菜单消障残影与水纹

- 菜单恢复旧 VRAM 画面不是重新提交新地图；队伍入口只登记动作，完整退栈之后才能在地图执行。禁止直接 CALL 消耗 HOME Bank 栈的 CloseTextDisplay。
- Gold 先准备地图数据，等待 SFX_SURF 结束，再提交新画面，不能只硬加视频秒数延时。
- 匿名 WRAM 不必然空闲：$CC94 与队伍 OAM 缓冲重叠。使用既有 $CD55 trade scratch 的海路专属、换图清零别名；只在 Route41 读取并校验队伍序号。
- 海水调色应经 RPP 调色板暂存及现有 VBlank 刷新，非海图、菜单、战斗和淡入淡出恢复原色；禁止直接写硬件调色或修改基础调色板。详见 `docs/REF376D_WHIRLPOOL_SHARED_PERFORMANCE.md`。

## REF-376C｜ROMX 固定段链接冲突

- ROM 总余量不能代替固定 BANK 连续余量。376B 新增 256 B 潮旋素材时 $2C 仅剩 185 B，rgblink 无法放置 Move Names；迁移名称段前需核对 BANK(符号)、指针及 packed decoder Bank ABI。
- 以前成功的 MAP 只能作为局部预算基线，不能冒充新编译结果。 详见 `docs/REF376C_MOVE_NAMES_BANK_RELOCATION.md`。

## REF-376B｜潮旋与可视条带
- 场地技能消障不等于环境动画。Gold 四 quadrant 各四帧，分时在安全 VBlank 窗更新，不能在任意 scanline 一次性写 64 字节。
- 窄图连宽图必须同时计算源起点、目标起点及长度；仅增加长度会错位/越界。可视条带与 crossing ABI 分离。不能把历史裁剪全部盲目恢复，按可见非背景地块审计。
- 审计应解析现行 Header/Object 后缀和 Gold attributes 无尾逗号格式。静态通过不代表设备时序/边界已验收。详见 `docs/REF376B_WHIRLPOOL_VISUAL_SEAMS.md`。

## REF-375｜暗洞自动 Flash：访问状态、Bank ABI 与 Window 交接
- LoadMapHeader 仅登记待询问；正常地图帧处理对话，Warp Pad 预地点牌遇 pending bit7 必须退让。`$CC95` 低六位为洞穴家族、bit6 一次性地点牌接力、bit7 待询问，不得移位或进入 SRAM。查真实四招式槽，勿改变 Party 游标。
- 不可在 Flash 回调中递归 `UpdateMapNameSign`，也不可跳过保存 ROM Bank 或 `call CloseTextDisplay`；使用 `push af` + `jp CloseTextDisplay`，标准 HOME 恢复地图和精灵。bit6 仅有效地点牌置位，并在关闭入口消耗；无有效地点牌仍正常隐藏。
- Yes 不提前隐藏 Window，也不在渐显后才画地点牌；全白时停止自动 BG 传输并执行仅解析/绘制的接力，之后渐显。No 不播放音效或改变照明。CGB `$FE` 仅 palette7 保持 UI 正常色序，DMG 全局色序不变。
- 旧静态检查曾把递归接力、提前隐藏作为合同，不能拦截相反的视觉回归。最终门禁检查真实分支、全白时序、接力位和 Bank 栈并进行负向注入。源码 PASS 不证明设备帧时序、ROM0 容量或实机效果。详细见 `docs/CLEAN_REF375_AUTO_FLASH_FINAL_REVIEW.md`。

## REF-374 审计入口修复注意（候选）
- 正式 REF-374 的 74 图和已开放 Waterfall 与早期 374K/374V 冻结合同互斥，不能靠广泛修改旧断言或删除检查制造全绿。
- 不要把导出 Worktree 中撤销 `4a4111be` 工具提交的 116 条差异再次提交；先恢复其内容，再独立修改工具。
- `test_ref375k_waterfall_vblank_safety.py` 不得依赖邻近 `REF375J_work` 临时目录。
- 详见 `docs/REF374_CURRENT_AUDIT_GATE_REPAIR_DEV.md`。
## CLEAN REF-374｜擂钵山 R2 当前维护注意
- REF-375A～M 均为未提交开发候选，正式整理后游戏标签为 `REF-374@`，最近提交基线以项目导出 `c05a4fc9...` 为准；旧记录中的 375F `call CloseTextDisplay` 属于错误中间状态，绝不能复活。
- Party Field Move 成功返回必须共用 START 的 `jp CloseTextDisplay` 非返回约定，Waterfall 成功前白屏遮蔽需与 Surf、Strength 一致；不要将菜单状态恢复搬到 ROMX helper 中。
- Gold 瀑布 `$40` 的缓冲式动态图案及 VBlank/VRAM 检查属于最终保留逻辑，不能再恢复 375I 静止图块或 375J 无扫描行保护的原地读取写回。
- 擂钵山四层地标索引33要同步保存页和 Town Map 数据；真正 Route42 仍为索引32。静态审计有历史冻结版号/地图数和运行结构的旧断言，必须分清真实缺陷与过时里程碑，不为使旧审计变绿而倒退功能。
- 用户仍计划进入暗洞自动 Flash，这是独立下一阶段，不因未开发而阻塞本轮已完成 R2 的清理。完整检查/验证边界见 `docs/CLEAN_REF374_MT_MORTAR_FINAL_ACCEPTANCE.md`。

---

## 以下为历史踩坑和开发记录（只供追溯）

## REF-375K｜Gold 动态瀑布 VRAM 访问防护（源码候选，待 ROM/设备验收）
- 用户截图 `72731.png` 反馈：375J 的瀑布区域大片退化为黑底稀疏点线，比 375H 的纹理跳变更严重。375J 禁止视为通过手机验收。
- 已查源码高危点：Red++ VBlank hook 在地图/图块/精灵图形传输之后、无 `rLY/rSTAT/rVBK` 守卫就读取 16 字节 `$9400`，可能在 mode3 读入不可用数据；之后错误写回 `$40` 破坏瀑布图案。**暂属有依据的潜在根因，非设备确认的唯一根因**。
- 375K 仅在早段 VBlank / LCD mode1 / VRAM Bank0 推进整个 Gold 19 槽动画；读取图块时 XOR 必须是本地 Gold `$40` 原素材的 `$66`，否则重试阶段 8，禁止把疑似错误的缓冲写回。普通水面 `$14`、Party/A 键攀瀑和地图碰撞不改；375I 的停动画修复不复活。
- 还未构建 ROM、未测设备 VBlank 时序，安全守卫可能引起重载帧的动画跳帧；真实回归和调试 RAM dump 需求见 `docs/REF375K_MT_MORTAR_VRAM_VBLANK_GUARD_DEV.md`。

## REF-375J：Gold 动画不等于静止图块，也不等于 VRAM 每 8 帧原地移一行

直接用本地 Gold 1.01 的 `data/tileset_anims.asm` 核对：Dark Cave 使用 19 个 tileframe 槽，`$40` 在槽 8 读入、10/12/14 在缓冲区下移、16 完整写回、18 复位。375I 禁用水流是错误方向，375H 直接改 VRAM 的写法也不是原版缓冲算法。红版的 BANK2 WRAM 只能在 `rSVBK=2` 后写；因 WRAM1 栈可能在 `$DFFF`，切换银行后绝不能在恢复原银行前执行 CALL/RET/PUSH/POP。地图图块重载必须同步放弃未提交的缓冲帧；旧的 375I“静止防变化”测试属于过时测试而非验收标准。本轮保留 375H Party 退出；未编译 ROM 或实机检查。

## REF-375G：`CloseTextDisplay` 是消耗 ROM Bank 的尾调用，不可在 ROMX helper 中 `call`

375F 的 Party Waterfall 在 ROMX helper 中 `call CloseTextDisplay` 后继续 arm/ret，导致 ROM0 `CloseTextDisplayAfterWindowHide` 的 `pop af` 把这个 CALL 的返回地址而非 START `DisplayTextID` 压入的原 ROM Bank 弹出，再 `jp UpdateSprites`，产生栈错位和 Bank 错配。这是用户 375F 实机死机的直接源码级原因。任何 START 子菜单成功返回地图，要复用原 `.goBackToMap` 的 `jp CloseTextDisplay`，不能把这个非返回例程搬进 ROMX helper；Party 只在现成菜单文本环境显示反馈，成功在完整菜单退出后开始世界输入轮询。375G 在 Bank $04 的成功分支直接落入 `.goBackToMap`，并在 helper 中只设置 armed 状态（如 Surf 已在退出前设置动作状态）。旧 375D/E 检查器错误地把 375F 的危险 CALL 设为必须，现在用负向测试阻断；脚本检查不等于 ROM/手机结果。前轮记录中的 375F “ROMX 自行 CloseTextDisplay”是**已证实错误的历史候选，不再推荐**。

## REF-375F：Party 与 A 键 Waterfall 的文本所有权不同

A 键面对地形的 Field Move 必须用 `Text2_EnterTheText` 建立野外对话框；但 START→Party 已经建立窗口/字体状态。不要在 Party 成功/失败分支再次调用 `Text2_EnterTheText`，也不要在 Party 图形仍占用 VRAM 时启动会覆盖 `hJoyHeld` 的强制攀瀑状态。当前候选在 ROMX 做菜单文本反馈→复原图形→一次 `CloseTextDisplay`→启动攀瀑。375E 视频中 Vermilion 异常仍需要新版 ROM+RAM 轨迹验证；仅排除高风险代码差异不是根因闭环。

## REF-375E：Waterfall 文本确认与 Party 双重关闭风险

`375D.mp4` 中 A 键及 Party 成功文字都没有独立按键等待；在 Party 返回后实际发生了花屏与跳往 Vermilion City。源码明确可见两条成功路径 `PrintText` 后无 `ManualTextScroll`，且 Party 辅助例程已 `Text3_DrakesDeception` 关闭窗口，外层又 `.goBackToMap -> CloseTextDisplay` 完整关闭一次。本期只消除这两个确定的路径缺陷：A 键自行确认并关闭；Party 确认后**不提前关窗**，让原有恢复流程负责一次关闭。仍缺失设备 RAM 日志，不能声称解决了任意非法 Warp 的全部机制原因；若仍跳图，应记录 `wd732/wDestinationMap/wCurMap/wCurRegion/wCurLocalMapID/wWaterfallClimbing` 在 Party 关闭前后、OverworldLoop 开头的实际值，不要用屏幕截图倒推内存状态。`wWaterfallClimbing` 复用 `wWastedByteCD3A`，受脚本控制器写入影响，后续单独核验其生命周期。本次原版 Gold 角色数据和下流代码没有修改。

## REF-375B@ 单项开发记录（2026-11-22）
REF-375B@：Waterfall 不能只把 Gold WATERFALL=9 改为 WATER=2。应单独核对 Surf 状态、上行面向、招式与 Rising Badge、脚本输入抢占、到顶解除强制状态、碰撞与其他自动运动互不覆盖。静态数据检查不等于 ROM/手机行为证明，ROM0 剩余空间需链接后确认。

## REF-374Z@｜擂钵山 1F 地点牌整体右移一格（开发候选）

- [x] 仅 1F Outside/Inside 强制起笔列 x=2；`Mt.`、`O/I` 同列且全文安全落在窗口边框内，B1F/2F 等继续原算法居中。
- [x] 修改源代码和版本号，保留 Dig／逃脱绳等其他行为；增加/更新固定列负向审计。说明见 `docs/REF374Z_MT_MORTAR_1F_SHIFT_ONE_COLUMN_DEV.md`。
- [ ] ROM/MAP、BANK0 空间、真机字体显示及旧存档待用户验收；不自行 ROM 构建、Commit 或 Push。

# REF-374Y｜共享山名不等于所有楼层都要左对齐

- 用户截图两张 1F 区域名分别为 `Mt.Mortar Outside`（17 格、中心起列 1）和 `Mt.Mortar Inside`（16 格、中心起列 2）。只需把 **Inside 的起笔列变为 1**，即可使 `Mt.` 与 `O/I` 两个起点同时对齐。
- 四层都可能共享 `.JohtoMtMortarName` 基名指针，**不能只按这个指针统一左对齐**，否则用户明确要求保持不变的 B1F/2F 也会被移位。要以 `wMapNameSignFloor` 的两个专用 1F 区域身份为限，其他楼层继续走共享居中公式，同时核对当前城都实体地图与地区句柄。
- 20 格窗口正文只有 18 格。Outside 从列 1 开始占至 17，仍留 18 列空白；文字绘制必须保持同一 `PlaceString`、窗口边框及延迟状态恢复。静态审计与故障注入不替代 ROM/MAP、BANK0 和手机像素验收。

# REF-374X｜小地点框单行区域名注意事项

1. 擂钵山 1F Outside／Inside 属于两个物理地图、同一楼层。地点框用两个稳定的 `MAP_NAME_SIGN_SPECIAL` 身份区分；**不要误删特殊身份而只使用 1F 楼层号**，否则同层切换不会展示名称变化。
2. 20×4 格提示框只容纳每行 18 个内部字符：`Mt.Mortar 1F Outside` 超宽，`Mt.Mortar Outside`（17）／`Mt.Mortar Inside`（16）能正常居中，且符合其他地点框的单行风格。不要为这两个区域复制专门的第二行 `PlaceString` 逻辑。
3. 特殊名称表下标 11/12 必须保持不变，且对应两个独立文字指针；只改展示内容，不能改真实地图 ID、路线、Warp、Dig／逃脱绳等来源记录。
4. 本轮只作源代码／结构审计。尚无 ROM/MAP/BANK0 空间证据和设备实测，不能把单行排版或出洞功能标注为最终通过。

# REF-374W｜相同 Cave Tileset 不能代替准确 MapID；洞口来源必须保存并区分

- `CanUseEscapeRope` 一旦先碰到 `JOHTO_DARK_CAVE` 图块分支就会进入 Dark Cave 专用资格检查，擂钵山和黑暗洞穴**用同一套 cave tileset** 并不意味着共用同一个出口／来源；必须先按真 Johto map ID 识别 374G 的已支持地图，再走其他地图的 tileset fallback。Dig 和 Rope 共用这条入口，不要只改 Rope 道具列表。
- 逃脱目的地不能从“当前地图／上次治疗点／最近的任意 Warp”猜出来。只在 Route42 #3/#4/#5 → 1F Outside 成功入洞时保存三态原点，内部上下楼梯保留，四层统一校验。利用事件位时独立双标记、精确三态位编码以防旧 SAV 伪装已登记；保护其他事件位。
- Game Boy 地点提示的 **20×4** 已有两行内区空间，不能把 19/20 列的 `Mt.Mortar 1F Inside/Outside` 强塞到一行；完整第一行 `Mt.Mortar 1F`，第二行 `Inside` 或 `Outside` 分别居中，兼顾地图身份与真正楼层：两张 1F 同层但不同区域，2F/B1F 才是真换层。
- 避免 BANK0 压力：新规则放在 ROMX 现有逃脱处理和地名构造例程里，静态 ASM 审计不替代 RGBDS ROM 链接和设备测试。旧档未实际从 Route42 重新入洞时缺来源应拒绝使用，不能无条件解锁。

---

# REF-374V｜洞穴 Field Move 真实可用不等于视觉有水／有石头

- Gold 场景 object 列表必须与 ROMX 运行 Header 的实际 sprite objects 对应；只引入石头图像、缺少 `TryPushingBoulder`／`CheckForCollisionWhenPushingBoulder` 动作或 START/A 两条徽章入口都不算完成怪力。MountMortar1FInside `(21,43)`、B1F `(9,10)` 两块是原版 Strength，而不是随意增加碎岩点。
- `predef GetTileTwoStepsInFrontOfPlayer` 虽读取画面二格的 tile ID，但 D/E 只推进到**石头所在的第一格**；必须根据 `$ffdb` 方向再推进到石头目标格，再检查 Gold role。仅源格 FLOOR 不能作为合法推动依据；必须另验邻近精灵、不能推入水/墙/梯/跳崖/越界。
- **关键 Bank ABI**：`callab` 的 `Bankswitch` 使用 `ld bc,.Return` 改写 BC/HL。B1F 的推石目的地跨 Bank 传参须 D=Y、E=X，目标 Bank 恢复 `ld b,d; ld c,e` 再读取 role，最后 E 返回；不得“同一个 B/C 在远调用前后都有效”。新审计必须同时检查这一传参链与故障注入，否则测试会误报 PASS 而手机出现推石空气墙。
- Gold Fog/Plain Badge 的授权要同时核对 Johto Runtime Map Handle 和 Region，复用旧 Kanto Soul/Rainbow 仅作为旧存档兼容，不能随便更改其他场景或无招式直接使用。
- 带 Gold WATER/WATERFALL 的资源并不代表 Surf 和 Waterfall 都已实现。需要证实 START/A入口、上水/回岸和 Gold WATER 逐格角色，才能在 Surf 库存列为 REGISTERED；WATERFALL(9) 有自己独立的移动机制。擂钵山现有 48 格瀑布仍不可穿越，不要把“已播放水纹动画”当成 Waterfall 已解锁。
- 旧测试固定 REF-369/70 active maps、旧 Surf 清单不能用于证明 74 图当前构建失败或成功；新源码检查、RGBDS/MAP 和手机技能交互要分别验收。

---

# REF-374U｜同一 LADDER 图案不能使用不完整的方向来源白名单

- REF-374T 视频实证：1FOutside `(17,28)` 是 Gold `UP_WALL`，南向目标 `(17,29)` 是合法 `LADDER`；旧 Outside helper 只允许 (33,12) 向下进梯子，因此会出现收到 DOWN 却不移动。另一处 `(7,12)`→`(7,13)` 同因遗漏。不能把源格为 `UP_WALL` 等同所有方向均禁行。
- 四层共有十处 `LADDER=8`，只有 Outside 三处使用原有方向来源白名单。改成先由普通地形检查确认目标是 LADDER，再按**移动方向计算目标格**并比对三处真实 Warp 坐标。其余七处已有目标格式判断，无需重写。北向离开 `UP_WALL` 的限制仍独立生效。
- 新楼梯必须同时审查全四方向、旁边 WALL、STEP_ON 匹配、DOWN 地毯和 CAVE 特例，不许仅靠正向楼梯视觉或 Gold Warp 登记宣称能通。新 374U 审计按源 ASM 分支执行 10 梯子逐方向，且故障注入必须证明缺一处必失败；静态仿真依然无法替代 ROM 手机实机。

---

# REF-374S｜长地图不得误复用短洞穴边界（`374R.mp4` 内嵌输入日志实证）

- 按键日志是视频尾部 `GBPK-INPUT-LOG` 自定义段，不是屏幕显示的 D-pad；可离线读取事件时间，再与画面／Gold 角色地图进行定位。手机录像里的方向键与地形格必须结合源码看，不能把每次不移动都认定为合法 Gold 墙。
- **新图登记 Header 的高宽、角色表长度还不够**：地图碰撞在 `JohtoPilotIsClosedOutdoorEdge` 预边界阶段可能先被拦截，再也到不了逐格 Gold 地形判断。MountMortar1FInside=20×27 区块、40×54 格，被路由到旧 Dark Cave 20×18 的 40×36 共用门禁，源 Y>=35 向下无条件被拒，造成录像中多处“透明墙”。
- 修复必须按**真实当前地图 ID**分别应用 Y 边界 53 vs 35，而不是全山洞无条件扩高或绕过 Gold 碰撞；还要检查 Y=53 的底边仍关闭。向左／右的宽度上界是 40 格，保持不动。新地图必须检验**预边界守卫 + Gold 逐格角色碰撞 + 用户真实移动输入**三者的共同结果。
- 同名 `Mt.Mortar 1F` 不等于传错楼层：1FOutside 与 1FInside 均属一层；需要拿真实 ID 和 Gold 物理楼层判别。B1F/2F 的地点牌另有不同 ID／后缀，不得因用户看到连续两张洞穴图就擅自把第二张改名 B1F。
- 本版静态审计、负向注入与 Gold FLOOR 样本不能替代 RGBDS 链接、设备方向输入测试和其他地图完整可达性；不将 1F 以外未逐路径测试的区域宣称“永久无空气墙”。

---

# REF-374R 西侧洞穴“空气墙”与地点牌调试界限

- 不能将 `Mt.Mortar 1F` 外侧→内侧的“没有弹出楼层名称”误判为地图未接入：原 `UpdateMapNameSign` 已检测地图 ID 变化，但由于地名指针和楼层均相同，主动跳过弹窗。仅当实际城都擂钵山两张 1F 地图发生物理切换时才重现 1F 提示，其他门房同名不重复的行为必须保留。
- Gold 角色网格显示西侧 42 号路进入外侧，再到 `(11,21)` 的内洞是可达的；内侧 `(11,47)` 上方一格为 FLOOR。但仅凭角色表和现有静态检查**不能证明用户报告的所有空气墙已被找出或修好**。没有坐标和方向时切勿凭猜测扩大碰撞白名单或移动 Warp 落点。
- 日后针对真实空气墙，必须同时采集地图 ID、玩家 X/Y、尝试移动方向、目标格 Gold 碰撞角色、碰撞适配器 E 返回值及是否处于 Warp 出洞保护状态，做可执行行为级回归；故障注入字符串校验不能代替运行时步进。

---

# REF-374Q｜用黑暗洞穴 REF-365C 的单格出洞动画处理擂钵山同类返程

- **踩到 Warp 会传送 != 回来能走出洞口。** 源码 `JohtoPilotGateDoorWarpMatched` 的 `E=2` 只负责踩入传送。返程到上壁洞口的站位修正发生在 `JohtoPilotGateArrivalStep`，由 `PlayerStepOutFromDoor` 在无方向图块识别时通过 `D_DOWN` 模拟一步；不能用“登记了 Warp”推断这条动作存在。
- 实测参考：REF-365C 黑暗洞穴的 `(17,1)` Gold CAVE 返回会向下走至 `(17,2)` FLOOR；DOWN 地毯绝不能执行该步，因为其下是 WALL。擂钵山三个 CAVE 为 `(17,5)/(11,21)/(29,21)`，对应安全地面分别是 `(17,6)/(11,22)/(29,22)`。单独判断这三处，不能所有梯子都迈步，也不能改写原版 warp 坐标。
- `EnterMap` 原只在 `JOHTO_UNION_CAVE` 等图块集恢复 warp-standing 状态。擂钵山实际使用 `JOHTO_DARK_CAVE`，应在精确地图身份与 Warp 对象匹配下恢复标志；同时避免与进图后洞口自动向下迈步冲突。
- 新洞穴必须完整审计：`CheckWarpsNoCollision` 入口触发、`WarpFound1` 源→目标、`ReconstructDestinationWarpPosition` 目标坐标、`JohtoPilotGateArrivalStep` 站位移动、`ExtraWarpCheck` 出口地毯碰撞、各方向地形碰撞。用真实旧场景做对照，不可只测 Warp 数目。
- 关东旧地图编号可与城都稳定 ID91～94 重号。任何早于地区／运行地图身份检查的擂钵山专用分支均可能破坏关东正常门，必须先检查 `$FC` + 城都 Region。
- 本次未编译／链接 ROM，静态通过不能保证实际按键与 VBlank 动画。用户手机确认之前 REF-374P 返程仍属失败，REF-374Q 仅为候选。

---

# REF-374P 擂钵山内层 Warp 实机失败（漏掉最后一步触发）

- 只检验 `Warp` 对象、注册表、碰撞放行**不足以证明传送有效**。`home/overworld.asm::CheckWarpsNoCollision` 的真实优先级是：精准匹配对象 → `JohtoPilotGateDoorWarpMatched` 返回 `E=2` 直接传送；否则才尝试图块通用传送和 ExtraWarpCheck。`JOHTO_DARK_CAVE` 的 `JohtoDarkCaveWarpTileIDs` 刻意是 `$ff`，因此内部梯子返回 `E=0` 会完全失效。
- 1FOutside/1FInside/2F/B1F 内部 CAVE/LADDER 必须 `E=2`，但原版 DOWN 出口地毯必须 `E=1` 并在向下碰撞时离开，绝不能全图开放通用 Warp Tile（会导致误传送）。新增专项必须审计**最终 STEP_ON 分派**及故障注入，而不是只比较 Warp 条目。
- 本轮只静态验证；实际按键、进入后是否原路返回、ROM 链接和渲染必须单独验收。

---

# REF-374O｜深层地图必须同时审查 Gold 原版出入口形态与共享分派

- 每新增活动地图需要同时补 stableID/active slot/Profile、Header/ROMX data、source descriptor、Town Map 四字节项与 BrowseIndex、音乐单字节项、地点牌和已注册 Warp 物件。B1F/2F 追加 slot72/73，**旧 72 张地图及既有路线保持编号不变**。
- Gold 2F warp#1 为朝下离开的出口地毯 `(17,33)`，不能抵达时自动回送；2F warp#2 为梯子 `(3,5)`。B1F 两个梯子 `(3,3)/(19,29)` 踏入即传送。判断应使用目标格坐标，不能把全部同类 LADDER 图案开放。
- Gold 2F 两个入口属于**不连通**的地形分区，连水都算入亦然，错误地强制两入口互通会误判原始布局。进入任一个入口都能通过同一入口安全离开，是正确的最低通行合同。
- 2F Gold 有 62 条有效方向跳崖；保护跳跃两格落点，普通地形不能继承冰面续滑；不要修改用户决定保留的共用 `_HandleMidJump` / `Delay3`。
- 同一组 Cave tileset 只能在对应稳定地图 ID 下交给擂钵山新的角色读取及 Surf 水岸；其他黑暗洞穴的 Flash/调色/水岸不要被旁路。运行时索引为 40×36 的单字节角色格，不可将 block 坐标与角色坐标混用。
- 旧 374K/374N 新地图检查不得硬锁阶段前的 72 张、仅四组内部 Warp；应随着 Gold 冻结合同扩展，但仍保持旧场景的安全断言和负向注入。静态检查不等于真实 RGBDS 分支范围、ROM bank、设备实际画面验收。

---

# REF-374N｜擂钵山追加第 72 张活动地图的跨表／Warp 安全合同

- 第 72 张活动地图不仅要更新 Header/Source/Profile/StableID，还必须追加 **Town Map 4 字节条目、Town Map BrowseIndex 1 字节和 GSC 音乐 1 字节**，否则数量预检会报 `284/288`、`71/72`。这一轮已补齐；未来每增一图同样核查。
- Gold 的 1FOutside 原 Warp 9 条、1FInside 原 Warp 6 条，原版引用序号 1 基，工程路由使用 0 基。新地图只开放四对内部出口，未做 B1F/2F 的索引保留 `$ff,$ff` 的禁用 object 占位；不得直接压缩 Warp object 个数或重排已有 Route42 三入口。
- `JohtoPilotGateDoorWarpMatched` 返回 E=1 表示站住不触发 Warp，这只适用于向下出口地毯；内侧梯子与外侧 Cave／Ladder 返回 E=0 才会踩入触发。**新增 Warp 必须审查真实门口碰撞与踩入时序**，单检查 Routes 表远远不够。
- 原版 Gold 内侧有 HOP_DOWN/LEFT/RIGHT/DOWN_LEFT/DOWN_RIGHT 多类跳崖，不能把全部 HOP 当空气墙；但模拟输入执行中必须复用 `JohtoSouthHopLandingGuard` 限定两格，避免 1F 冰之通路曾发生的额外一步。不要为了山洞而调整用户已决定保留的共用 `Delay3`。
- 新的洞穴角色读取要按 40×54 的 Gold quadrant 数组作边界检查；B1F/2F 梯子必须按**即将进入的目标格**识别（内侧有效 `(5,39)/(33,41)`，未开放 `(3,19)/(9,9)`），而不是错把当前玩家脚下格当目标。角色读取 `callab` 时不能假设 BC/HL 被保留。
- 内侧无 Gold WATER/WATERFALL，虽然共享 Dark Cave 图块集，不得误从其地图 ID 派发 Surf 或外侧 `$14/$40` VBlank 动画。新地图 Profile=0 禁飞，Town Map/Landmark 继承擂钵山而不新建飞翔目的地。Dig/Rope 尚无经过用户验证的独立入口来源，不得猜测回程点。
- 旧 374K/L/M 源码审计不能继续硬锁 71 图／只有三条外侧 Warp；应同时检查三个原外部入口稳定、四组内部 Warp 严格匹配和未开放层永不触发。四目标 ROM/MAP／手机仍未验证。

---

# REF-374M｜Map Name Sign 与洞穴水动画不是地图 Header 自动派生

- 新的城都稳定 ID 仅接入地图 profile/header/warp 并不会自动显示正确的地点牌，`engine/overworld/map_name_sign.asm` 的城都 ID 分支有 `Johto@` 兜底；新增洞穴时必须显式登记 Gold landmark。多层地图的楼层由返回的 B 标志控制（1F=1、B1F=$81、B2F=$82），不是地图名的一部分。当前 71 张激活地图新增 ID91=`Mt.Mortar 1F`；Gold 黑暗洞穴两区处于同层，不得误加楼层。
- 项目常规水纹通过 `GbcVBlankHook → UpdateMovingBgTiles` 运行（`home/vblank.asm` 注释掉的是旧调用点，现行调用在 `color/vblank.asm`）。`hTilesetType=INDOOR` 时会跳过。REF-349 为免其他 Cave 图案 `$14` 被改成水纹，把 `JOHTO_DARK_CAVE` 图块集设为 INDOOR；不能直接把全局头改回 CAVE。原 Gold Dark Cave/Mt Mortar `$14` 是水、`$40` 是瀑布；REF-374M 仅对新开放的 ID91 提供独立 VRAM 动画。
- VBlank 的 `hMapLoadVRAMSafeFlag`、`wIsInBattle`、`H_AUTOBGTRANSFERENABLED`、region+stableID 守卫不可省略；$14 水面和 $40 瀑布在 VRAM bank0 中修改，名称窗口显示在 VRAM bank1，用户实机验收前不得推断绝对帧速或四目标容量。
- Gold WATER 与 WATERFALL 是不同的 collision role；仅动画 `$40` 不表示允许攀瀑：保留既有 48 格禁通行，Waterfall Field Move 仍在未来阶段。其他洞穴静态不等于全项目水面停动，不得乱改共用动画引擎。

---

# REF-374L｜首次把 Mount Mortar Gold 外侧地图从 K 静态资源接成 R2 候选

- 42 号道路 Gold 三洞口 CAVE 是普通碰撞表里的不可穿越格，必须在前进碰撞入口**精确限定上行来源** `(10,6)/(28,10)/(46,8)`，在踩到真实 Gold CAVE 格 `(10,5)/(28,9)/(46,7)` 时再触发 Warp。不能把所有 CAVE/WALL 放行；原 42 号路门房的 Warp ordinal0/1 不可被新洞口挤掉。
- 洞内三出口 Gold role6 是可站立地毯，站在上面正常移动时不能凭附近任何障碍乱触发传送；只允许从 `(3,33)/(17,33)/(37,33)` 面向 DOWN 时走原版碰撞传送。
- **跨 ROM Bank 不可使用普通 `jp` 跳到浮动 ROMX 中的 `JohtoMtMortarOutsideDownCarpet374L`**，必须在发起调用所在 Bank 先到本 Bank 的 gateway，再 `callab`；`Bankswitch` 会破坏 A/BC/HL，返回结果通过 E 或 flags，明确保存额外参数。
- Gold `TILESET_DARK_CAVE` 仅能复用画面 blockset，不能套用两片 Dark Cave 的暗场或角色表。MountMortar1FOutside 有 268 个水面和 48 个 WATERFALL 格、6 个未开发内部 CAVE/LADDER 格，野外 Surf 只识别 WATER(2)；瀑布和内部出口暂时严格阻挡。
- 首次启用新稳定 ID 必须同步更新 **71 地图 Profile/源/Slot/Bank/地图牌/音乐/导航和完整 Warp 审查清单**；旧 Fly 审计不能写死 70，需保留原 70 张的布尔合同并检查新增 cave 槽=非室外。K 原始资源 stage contract 不因 L 激活而改动其文件 SHA。
- 实测前不能自称入口/回程、四目标 ROM/MAP 和 Bank 容量均正确；这里未经 RGBDS 链接或手机验收，没有让道具、NPC、野怪、漩涡/攀瀑或跳崖收尾机制顺带发生变化。

---

# REF-374K 擂钵山 Gold 地图预备阶段的安全提醒

- `TILESET_DARK_CAVE` 通过 Gold `cave_metatiles.bin` 共享原版区块；RPP 已保存的 `johto_dark_cave_violet_gold.bst` 与其原始字节一致。但相同图片不等于相同运行碰撞，MountMortar1FOutside 包含 WATER 与 WATERFALL；未接 `JohtoOverworldSouthLandDecision`、Surf、边缘和 Tile/Warp 合约之前不能启用。
- Route42 三个洞口的 Gold 目标序号分别是 MtMortar1FOutside 的 1/2/3；该地图返回 Route42 的 Gold 目标分别为 3/4/5。RPP 注册对象传送序号必须从 0 开始，且不得改变 Route42 现有门房的 ordinal0/1。不得只改 `db warp count` 而没有同时登记 Header、对象和地图返回路径。
- 先接外侧 1F，再接内侧 1F，B1F/2F 与 Waterfall 障碍保持未激活。新开发继续 1～3 张地图一批、只做地形/楼层/场地技能；不是补剧情/道具的信号。已有 70 图和 `REF-374J@` 版本不在这次离线资源阶段调整，静态源文件 PASS 不等于设备可进入。

---

- **REF-374J（374I.mp4 的实机回归）：** 冰之通路 1F 多走一步不能靠“跳崖后启动滑冰”修复。执行器 `HandleLedges` 在初始方向动作中已推进第一格，模拟 Joypad 队列有两输入；第二个输入必须在 Gold 的 `takeoff + 2` 落点由 `JohtoSouthHopLandingGuard` 拒绝。原落点保护只登记 B2F 烟墨侧，没有 1F，于是 1F 可能额外移动至 `takeoff + 3` 才滑冰。修复时只给落点保护增加 1F 分支并引用**同一张** `JohtoIcePath1FGoldHops368D` 表，不改两格跳崖动画、不直接写坐标、不修改 Gold ICE 角色表。REF-374I 检查仅验收“最后会滑冰”的 hook 和 ICE 落点，没有检查 1F 的 landing guard 是不是实际联通。REF-374J 用独立检查、负向删除 1F 分支以及 Gold 10 方向落点模型补上；静态通过仍不等于手机验收。
# REF-374I｜Gold 跳崖的“模拟两步”与 ICE 的“持续滑行”是不同状态机（2026-11-22）

- 两个有 HOP 的冰之通路地图是 1F 与 B2F 烟墨侧，共 10 个 Gold 指定方向；两格落点与下一滑行格均为 ICE。用户实机观察两层表现不一致，静态列表不等于视频逐帧证明。
- 不能在脚本强制移动期间撤掉 `wd730.7`／`wd736.6` 的保护：`JohtoIcePathArmAfterStep368F` 本来就必须在跳跃时拒绝滑行，否则二步跳崖会偷跑第三格、穿过边界或抢占模拟输入。
- 正确时机是 `engine/overworld/player_animations.asm::_HandleMidJump` 检测 `wWalkCounter==0` 后，清除跳跃/脚本标志和终止输入队列，再通过 ROMX `JohtoIcePathArmAfterLedge374I` 读取最终 `wPlayerMovingDirection` 和落地 Gold ICE，重新装备已有 `wIcePathSlideHeading`，由正常撞墙/精灵碰撞决定停止。只在 1F、B2F 烟墨侧开启。禁止直接改 wXCoord/wYCoord 或锁死停止坐标。
- `callab` 返回会覆盖 A；方向需 `push af` 保留，再在 `call JohtoIcePathPlayerOnIce368F` 检查 Z 后恢复 A。此路径不切换 WRAM bank，因此栈状态安全；不要在 WRAM bank 改换期间恢复栈。
- 检查器必须同时检查 hook 的位置、动态角色 ICE、最终方向、两地图隔离、Gold 源格/两格落点/下一格、旧脚步与碰撞 disarm，并用故障注入检测误移 hook、删方向保护或改角色格。无四 ROM/MAP 或手机数据时不能声称正式验收。

# REF-374H｜ROMX callab 会破坏 BC，不能用 C 传入洞来源（2026-11-22）

- **真实设备证据：** 用户安装 REF-374G 后，至少在桐树林、呆呆兽之井尝试 Escape Rope 时仍被拒绝。Dig 与 Rope 共享 `CanUseEscapeRope`，不要把失败错误归因于道具类型；在用户设备确认前，新 H 只能称开发候选。
- **根因：** `macros/asm_macros.asm::callab` 经 `rst $18` 调用 `home.asm::Bankswitch`，后者 `ld bc,.Return` 会改写 C。REF-374G 在 `JohtoPilotResolveRegisteredWarp` 中把来源稳定地图 ID 留在 C，传给远端 `JohtoEscapeRememberOutdoorSource374G` 使用，这是违反 farcall ABI 的。测试仅查 `callab` 存在、源/目标常量齐全，没实际沿着 caller→trampoline→callee 追踪寄存器生命期，所以误报 PASS。
- **REF-374H 修复规则：** 先 `push hl;push bc;push de`，再 `ld d,c;ld e,[hl]`，远调用，最后 `pop de;pop bc;pop hl`；入口记录函数只从 D 读取来源，从 E 读取目的地。DE 是 Bankswitch 保留的入参；不提前更新 `wCurLocalMapID`。任何 future farcall 若要传 C，应换到 DE 或可靠内存并在审计里显式证明。
- **保留安全措施：** 无合法入口的旧存档仍拒绝 Dig/Rope（需先正常重进洞），不能为了让道具可用而退回最近治疗中心；联合洞穴多入口和跨楼层入口保持，黑暗洞穴、冰之通路、关东既有分派不动。
- **审计改进：** 新增 `johto_escape_374h_bank_abi_audit.py`（查实际 `callab`/`Bankswitch`）及 pytest 8 个 ABI 变异测试，重构旧 374G 静态审计必须核对保存 DE 的完整调用序列，且在统一验证入口优先执行，不能只看运行入口存在。源码/pytest 不等于真正 RGBDS/手机运行。

---

# REF-374G ESCAPE-01 多入口与存档事件位防坑（2026-11-22）

- 城都所有活动地图的 `wCurMap=$FC`，`wLastMap` 不能识别具体来源。`JohtoPilotResolveRegisteredWarp` 仍拿到真实来源 `C`、目标 `[HL]` 与 `wWarpedFromWhichWarp`；必须在改写当前稳定 ID 之前保存入口。联合洞穴遗迹外部两个独立 Warp ordinal 3/4 不能合并为同一返回坐标。
- 不能只把 `JOHTO_UNION_CAVE`、`JOHTO_ILEX_FOREST` 或塔的 tileset 加入 `EscapeRopeTilesets`；原 SPECIAL Warp 否则会把 Dig/离洞绳送到上次治疗中心。许可与 `TryLoadSpecialFlyWarpData` 的真实传送分派要**同时**改。错误保存位在传送时必须失败关闭。
- 事件位使用 D84F bit6、D850 bit0、D851 bits1..7 的原空闲占位；两位签名+每群独立字段。**不能占用 D852–D855**（海双子岛／冰之通路／飞翔／急冻鸟已有所有权）。`EVENT_* / 8` 是从 `wEventFlags` 开始的相对偏移，千万不要多加 1。旧 SAV 没有入洞来源时拒绝使用。
- 桐树林来自两处非室外门房，返回目标应该分别是桧皮镇、34号道路的普通地面，不是内部地毯；联合洞穴 Route32/33/遗迹两口、井/塔外门的返回点不能设在 Warp 格本身。`FLYWARP_DATA` 参数是地图块宽、**Y、X**。
- 未经过 RGBDS 汇编、ROM/MAP 余量或手机测试前，只能标记源码候选；不擅自删除旧版历史门禁或改出洞动画。见 `docs/REF374G_EIGHT_MAP_ESCAPE_ROPE_DIG_DEV.md`。

---

## REF-374F｜Field Move 飞翔不能仅按城都 Region 一律放行

- `JOHTO_RUNTIME_MAP_HANDLE=$FC` 为 70 张活动城都地图共享的句柄，`wCurRegion=Johto` 不能判断室外；旧 `.fly` 在徽章检查后直接 `jr z,.canFly`，所以洞穴、塔内、宝可梦中心和门房均可错误呼出 Fly 目的地。
- `CheckIfInOutsideMap` 位于 ROMX Bank `$2A`，已经按 `wCurLocalMapID` 查 `JohtoPilotGetOutdoorFlag`：31 个室外 Profile=1，39 个非室外 Profile=0；地图 ID 不合法原路径 fail-closed。Gold 原生 `CheckOutdoorMap` 只接受 `ROUTE`/`TOWN`；`CAVE`/`DUNGEON`/`INDOOR` 不放行。
- 本批仅从 `.fly` 删除城都整区直接放行，统一使用现有 `callab CheckIfInOutsideMap`。保留三个关东特殊地点、徽章、原有拒绝文字、飞翔选择目的地和 Teleport 独立分支。不加新的 ROM0 数据或帮助函数。
- 过去 `johto_fly_visit_audit_280.py` 只查目的地解锁与落点，不核查 Fly **出发地** 的室内许可；旧验证入口因此未拦截此漏洞。新增 `johto_fly_environment_374f_audit.py` 在旧里程碑冻结断言之前运行：逐个冻结并比较 70 项 Profile、强制检查从徽章到公共门禁的唯一路径，以及 Kanto 特例、错误地区/地图拒绝。九种负向注入包含重添城都全放行、反向 Z、移除检查、绕徽章、改例外、改 Profile 和错误地图 ID。
- 本审计为源码及有限条件模拟，尚未 ROM 汇编／链接，不能证明运行时 FarCall 标志、实际飞翔菜单或四目标 ROM/MAP；由用户手机验收黑暗洞穴及其他非室外地图，室外保留正常使用。

## REF-374E｜Gold 暗洞必须只暗岩石 OBJ，且黄色 BG 需考虑 RPP 的 BGP 重映射

- Gold `npc_sprites.pal` 的暗色 ROCK 是 (1,1,2)+(0,0,0)×3；不能把 `FadePalJohtoDark349` 的 OBP 也改成 `$FE`，否则主角重新不可见。仅在未照亮的两张城都 Dark Cave 地图、`wMapPalOffset=12` 时修改 `PAL_OW_ROCK` 一个调色槽。Flash 后由普通 palette reload 恢复。
- Gold `bg_tiles.pal` 的暗色 Yellow 色 0 是 (30,30,11)，非黄背景近黑；RPP `BGP=$FE` 把源色 **2** 映射到可见色 0，其余色 1~3 是源色 3。因此须局部覆盖 WRAM2 的 BG 0~6 源色2，黄色写入 RGB555 `$2BDE`、其他写 `$0821`，且保留 slot7 字体／文本颜色和 `wMapPalOffset` 原值，不能简单全局提高洞口亮度。
- Sprite 和 BG palette 都在 `SetPal_Overworld` 的 ROMX loader 更新，不触碰 BANK0；必须在操作 WRAM2 之前读取稳定地图标志且保护 `rSVBK`；关东岩山隧道 `$06`、其它山洞、闪光后状态均不得污染。原版截图与源码可解释问题，但新修改仍待手机测。
- **WRAM bank 级堆栈硬约束：** 不能在 `rSVBK` 原 bank 下 `push af`，转到 bank2 后直接 `pop af`。读取原 bank 到 CPU C/D 寄存器，先在 `.done` 恢复 `rSVBK`，再 `pop bc/de`，最后 `ret`；两处 helper 均执行此顺序。
- REF-374D 用户已确认 1F 禁骑、B1F 可骑、跳崖自动越过、楼梯不骑；不要再要求重复测试。

## REF-374D｜城都骑车判定要查稳定地图 ID 与脚下 Gold 碰撞角色

1. 同一栋建筑上下楼层可能 Gold 环境不同：烧焦塔 1F 是 `DUNGEON`，B1F 是 `CAVE`。不能为了让 B1F 骑车而把 `JOHTO_BURNED_TOWER_1F` 或整套场景图块加入全局 `BikeRidingTilesets`，也不能误用用于动画的 `INDOOR` 标志判断 Gold 许可。
2. 骑车分派 `IsBikeRidingAllowed` 在 ROMX `$2A`，新增 B1F 稳定 ID 分支用 `callab` 调已有 B1F Gold `role0=FLOOR` 检查（当前地图+地区+ID 三层拒绝，Carry 返回），不占 BANK0；已骑车过图与新上车是两个不同条件。墙、跳崖、UP_WALL、楼梯必须在新上车时拒绝。
3. 新 `johto_burned_tower_bike_374d_audit.py` 校验固定 20×18 角色表、Gold CAVE／DUNGEON 环境、分派与 Carry 行为、1F 排除，并对错放 1F、脚下角色绕过等执行负向故障注入。注册在统一检查入口最前部，免于被旧 REF-369 固定版号断言挡住。
4. VIS-DARK 的截图没有同洞口同 Flash 状态对照，本轮不更改黑暗洞穴 BG/OBJ/RGB 或其他山洞色板。明确保留疑问，不能把无安全改色依据说成已经修好。

## REF-374C 文档补充｜洞穴出口亮度要先区分 OBJ / BG / Flash / Warp，再谈改色

1. 黑暗洞穴未照亮 `wMapPalOffset=12` 使用 `FadePalJohtoDark349=$FE,$E4,$E4`：BG 暗、人物和碎岩石 OBJ 亮。岩石看得见不是“暗场没生效”，直接调暗两个 OBP 会重新引入 REF-349 已修复的主角不可见问题。Kanto Rock Tunnel 独立 `wMapPalOffset=6`、`FadePal2=$FE/$FE/$FE`，不能全局改。
2. 由于洞口是 BG 地图砖，正常会随 BG 变暗；但截图 `69696.png` 有明黄、`69695.png` 有灰褐出口样颜色。仅靠无坐标截图不能断言同一 Warp 出口颜色错误或完全符合 Gold。应先记录具体 Gold/RPP 地图坐标、Flash、时段与相机，再查 CGB BG 属性与淡入帧。Dark Cave 两区 5 Warp 的 `.blk` 与 Gold 对齐、对应 tileset tile `$16/$17/$26` 都在 BROWN 类，不要为了“让门亮”改整个 tileset 或走路碰撞。
3. 目前暗 BG 特例只服务两片 Dark Cave，其他现役城都洞穴（联合洞穴、呆呆兽之井、冰之通路）和烧焦塔使用各自 Gold CAVE/NITE、TOWER/DAY、CAVE/DAY 调色；不能因外观也像洞就继承暗场例外。旧关东山洞出口也须保护原有调色分支。
4. 本轮仅在项目文档登记前一轮确认的骑车、8 张地图安全出洞、Route41 四处漩涡和 Waterfall 保留事项；不能拿静态清查当功能上线，更不能把 Dig/绳旧治疗点返回当 Gold 入洞锚点。完整现场和分批编号见 `docs/REF374C_CAVE_EXIT_VISUAL_AND_FIELD_MOVES_BACKLOG.md`。

## REF-374C — Gold 岩石对象只补实际启用范围，X/Y 和地图对象表要一起核对

- 项目 `object` 宏的输入是 X,Y，内部编码为 Y+4、X+4；绝不能因为地图 Warp 记录采用 Y,X 就反向填写。新增 Route40 三块与 Burned Tower 1F 两块的坐标直接来自用户提供的 Gold ASM，并逐格确认落在 FLOOR；月见山广场按用户要求先保留。
- 新增 `SMASHABLE_ROCK_MOVEMENT_BYTE_2` 对象必须走 `HandleBoulderInteraction` 的 Rock Smash 分支，不能误用 `BOULDER_MOVEMENT_BYTE_2` 怪力对象。各地图需要合法兜底文字 ID；既有 Route40 路牌和烧焦塔 14 个 Warp/PIT ordinal 必须保持不变。
- Route40 `(11,7)` 同 Gold 隐藏 Hyper Potion 坐标重合，当前该背景事件尚未接入；将来添加须单独考虑对象和道具事件共存，不提前“修复”不存在的道具。月见山广场 `(7,7)` 不在本轮范围。
- `tools/johto_smash_rock_additions_374c_audit.py` 已加入统一门禁，`tools/tests/test_johto_smash_rock_additions_374c.py` 注入对象丢失、类型或坐标误改、Warp 破坏、文本指针丢失、无边缘保护、地图角色格被墙化及错误版号；没有 RGBDS ROM 验收时，静态 PASS 不能冒充手机 PASS。

## REF-374B — 原版 HOP 格可正常行走，不能误当成方向空气墙

- 用户截图中的 B2F 烟墨侧 `(5,8)` 是原版 Gold `HOP_DOWN_LEFT`。原版允许指定 LEFT/DOWN 动作触发跳崖，但 Gold 的 HOP 格碰撞权限本身是 LAND；非跳崖方向仍要按目标通行格做正常行走判断。
- 历史 REF-368C 额外把当前格的 `HOP_DOWN_LEFT` 向右、`HOP_DOWN` 向上封死，引入五条错误阻挡；历史审计甚至要求存在该分支。修复只取消源格 HOP 离开限制，保留源格 `UP_WALL` 北行限制及全部原版跳崖表。
- 下次地图移植必须同时检查 **从当前特殊格离开** 与 **进入目标特殊格** 的权限，不能拿合法跳崖方向直接当作唯一可行方向。`tools/johto_ice_path_air_wall_374b_audit.py` 现列入统一入口，五图 Gold 资源 parity 与具体五处误阻挡有负向回归检查；手机实测仍必需。
- REF-374A 震动边缘和 REF-369V 撤回的 B2F 石头预刷新均不属于此次错误根因，不应顺手改动。

# REF-374A｜其他野外震动复用当前 BG 环形隐藏行（开发候选）

- 先确认真实入口：烧焦塔和 ICE 玩家 PIT **共用** `JohtoBurnedTowerFallEntryAnim`；ICE B1F 四怪力石头进坑走 `JohtoIcePathB1FCheckStoneDrop369B`；电梯和战斗 Window 不走以上路径。不能以源码中存在 helper 当作入口已覆盖。
- `RockSmashPrepareVerticalMargins373O` 仍依赖 hSCY 16px 对齐、偶数 BG 环形行、共享 VBlank 队列可消费和 wTileMap 可代表当前可见世界；在 Fade/Window/尚未完成地图加载时调用是错误的。玩家 PIT 只在 skyfall 结束、Strength 音效前调用；石头只在隐藏 + 60 帧 pause 后的 Strength 音效前调用。
- 共享准备通常至少耗费两帧，可能让原有 quake 起始略迟；**不能因此私改 ±1/±2 的 Gold 幅度、16×2帧步进及地震尾静止时间**，若视频不匹配再审条件/调用时机。旧 B2F 已落石首帧问题仍保持，不重加失败的预刷新。参见 `docs/REF374A_FALL_SHAKE_LIVE_MARGIN_DEV.md`。

---

# CLEAN REF-373｜碎岩动态边缘与清理要点（当前）

- Gold原版野外碎岩震动为±2像素，项目按用户视频修正为19×2帧，加4帧过渡，岩石交替显示10×2帧。此为视频对齐的引擎适配，勿重新使用早期一帧一拍与20帧静止等待的旧注释。
- 373J/K/L尝试在对话框生命周期修改图块、属性或共享备份导致污染；373N固定第31/18行与动态环形滚动不匹配。**正式保留373O按当前 `wMapViewVRAMPointer` 计算、等文本关闭后用现有 VBlank 两行重绘的方案**。不移植旧临时黑色Tile和 `wTileMapBackup2` 备份。
- 只有镜头16像素对齐且 BG Map 处于偶数行、共享重绘队列空闲时进行上下隐藏行准备；没有自动推广到烧焦塔、冰之通路或电梯；战斗 Window 震动也不使用此函数。
- 本轮工具专项脚本和最终资料归第二笔提交；游戏代码、原图、角色表、调色板与版号归第一笔。正式 Git HEAD `d6ddd32e...`，`7号路.patch` 是导出时明确排除的独立覆盖。
- 开发态373O迁移审计为1522/1560通过、38旧失败，与373I逐项相同；正式REF-373@清理后为1527/1560通过、33旧失败，5项旧版本条件恢复通过且没有新增失败。不能称为全量通过。无新ROM/MAP构建和全设备验收。详见 `docs/CLEAN_REF373_ROCK_SMASH_FINAL_ACCEPTANCE.md`。

---

# REF-371｜联合洞穴怪力与合并收口的注意事项

- 联合洞穴 B1F Gold 原版有且只有一块怪力石头 `(7,10)`；复用 `BOULDER_MOVEMENT_BYTE_2` 和现有 `push_boulder.asm`／`field_moves.asm`，维持原 5 个 Warp 序号。不要把暂缓的道具、训练师、遇敌混进本轮。
- REF-370 工具提交撤销后，工具与本石头共处工作区；用户要求一次合并，不应把已在 `93f5bb93` 中的 Surf/Fly 功能误算为本笔新增。
- 碎岩普通编号 `$FB` 只是待决备选；不自动覆盖 DIVE、挪动已使用的招式或接入野外动画。

---

# CLEAN REF-370｜Surf/Fly 防回归注意事项

- `CollisionCheckOnWater` 内 `callab JohtoOverworldSurfDecision` 会影响 BC/标志寄存器，返回关东旧岸边判断之前必须从 `wTileInFrontOfPlayer` 恢复 `C`；不能通过改双子岛 `.blk` 或全关东 `.tilecoll` 掩盖。
- Fly 特殊点浏览顺序不等于地理序号；关东独立锚点索引须与浏览表一起检查，且不得改动已有解锁事件位。
- 城都 Fly 标题窗口单行只有 11 格；`Lake of Rage` 长 12，需用 `Lake of_Rage` 两行控制编码。普通 Town Map 的同名项是独立表，不可假定 Fly 会自动同步。
- `REF-370@` 版号变更会让多个冻结为 `REF-369@` 的历史专项审计失败；后续需要逐步升级历史门禁，而不是删除检查或冒充全仓 PASS。

---

# CLEAN REF-369｜当前有效踩坑与验收保护

- **不要以版本／注释替代真实行为验证**：静态检查应检查实际 Save、落洞、脚本、Warp 路由和目标地图首帧。REF-369C/D 将 Save 修复放错路径或使用图块重载没有解决花屏；最终需要保留隐藏精灵的合法 Picture ID，不能用零 ID 隐藏。
- **两套 PIT 不能混写**：B1F 石头掉洞使用 D852 bits2–5 与 D853 bits4–7 的事件位；玩家踩洞只单向 Warp，不修改石头事件。迁移保持 D854/D855，REF-369A 受损旧 SAV 不自动补猜。
- **不要将前一轮无效刷新重新引入**：REF-369U 为 B2F 已落石首帧加入 `UpdateSprites`，用户设备反馈无效，REF-369V 撤销；仍存在落地后才显示的已知缺陷。
- **金版外观与项目扩展区别**：城都洞穴采用夜间 ROCK 灰紫色；关东原图块色板不因城都变更而全局替换；关东去全局闪白是用户要求，Gold 烟尘并发与当前双槽是已接受的非严格等价。
- **Surf 关东兼容风险**：`CollisionCheckOnWater` 的 `.legacySurfTile` 在 `callab JohtoOverworldSurfDecision` 后应确认 `C` 保存／恢复，当前双子岛 B4F 非法上岸已被用户发现。不要通过改 Seafoam 图块绕开通用寄存器问题；该修复不属于本次 CLEAN。
- **CLEAN 模式 A**：全部 `tools/`、测试及配套文档归第二笔；所有游戏 `.asm`、图块、版号归第一笔。三补丁两日志，先 01 或 03（二选一），再 02，先提交游戏，反向 02，再提交工具。绝不擅自 Commit/Push。
- **老记录**：以下 REF-369A～V 与更早阶段说明属于问题发生当时的历史，不可拿旧注释中“PIT 关闭”“白屏正常”“增加预刷新”等作为 REF-369 的现行要求。

---

## REF-369V@｜玩家踩洞取消门声音效，撤销无效 B2F 预刷新（源码待验收）

- 已实现 Burned Tower 与 Ice Path 玩家 PIT 复用原黑色换层但绕过 GO_INSIDE/GO_OUTSIDE 门声；保留 Gold skyfall KINESIS/STRENGTH。
- 已实现 已确认 REF-369U B2F 提前 `UpdateSprites` 在手机上无效，撤回；保留原存档石头状态同步与洞穴灰紫调色板、黑屏过渡。
- 待验收 B2F 已落石头仍晚于玩家落地显示，需要另行定位加载生命周期；Seafoam 独立 HideObject/ShowObject，不推断其首次显示正确。
- 待验收 新版本 ROM/手机、门声与落洞音轨以及 B2F 状态验收；当前保持 REF-369V@ 未提交。

## REF-369U｜不能在淡入完成后才刷新已掉落石头；洞穴颜色应按 tileset 选

不要把 `SyncLanded` 的事件位隐藏当成首次 sprite update：第一次 `UpdateSprites` 如果等到玩家坠落动画结束才运行，下层已落下石头会延迟显示。对于 B2F，在完全淡入前执行状态同步及一次正常对象更新；未落石头继续隐藏且保留合法 Picture ID。Gold 洞穴岩石的灰紫色来自 `SpritePalettesNite`，不是修改 `SPRITE_BOULDER` 的全局调色板索引，更不能改到关东 Seafoam。烧焦塔与 ICE 玩家 PIT 复用同一黑色地图过渡，保持落下动作专用选择位、无需另设 fade 状态。详见 `docs/REF369U_SHARED_PIT_FADE_CAVE_STONE_FIRST_FRAME_DEV.md`。

## REF-369T｜不要把烧焦塔白屏动画直接用于冰之通路玩家 PIT

ICE B1F 的 Gold 四洞保持已存在的玩家下落动作，但标准洞穴进出应走 `PlayMapChangeSound` 黑色通道，入场使用 `GBFadeInFromBlack`；Burned Tower 白色过渡不改。B2F 的石头状态不能等地图脚本运行后才隐藏：地图已加载、入场尚未淡入时预执行事件位迁移及落石同步，同时置隐藏石头 C1x2 `$FF` 和 C2 坐标 `$FF`，切勿把 C1x0 图片 ID 设 0。Gold ICE 使用 STEP_ICE/fast_slide_step，60 FPS 版本需沿用本项目 B_BUTTON 现有的步进加速，不能改玩家共享计时器或者跳过碰撞。详见 `docs/REF369T_ICE_PATH_PIT_FADE_SPRITE_SLIDE_DEV.md`。

## REF-369S｜玩家踩洞与石头入洞不可混用

Ice Path B1F 的 `PIT` 角色要同时支持怪力石头进洞和玩家脚踩单向 Warp，但**玩家不应更改任何石头事件位**。B2F Mahogany 的四个对应 ICE Warp 条目必须保留 Gold 真实坐标供到达，但通过模式守卫与碰撞入口双保险阻止反向传送；绝不能直接把 B2F ICE 也改为主动 STEP_IN。普通楼梯仍走普通换层，只有 B1F Gold #3–#6 才选择坠落动画。此前固定 188 Warp／玩家 PIT 封闭的历史断言要更新为本阶段 192 和仅四个 PIT 开放，不可一键删除或绕开检查。

## REF-369H@｜冰之通路 B1F 推石撞固定岩石（开发态）
用户手机截图确认 REF-369G 可推动石头能与固定岩石/墙体重叠。根因是 stock `GetTileTwoStepsInFrontOfPlayer` 的 D/E 只代表前方一格（当前石头位置），旧 Ice Path 包装误当二格目标，导致所有源石头 FLOOR 格被误判为合法推动。现在根据 `$ffdb` 朝向再推进地图坐标一格，才查 Gold WALL/FLOOR/ICE/PIT；保留 sprite 碰撞、已满坑禁止、存档位、落洞演出，玩家 PIT 仍关闭。新增 20×36 四方向逐格参考检查、墙/边界/坑专项与负向故障注入；详见 `docs/REF369H_ICE_PATH_PUSH_TARGET_COLLISION_DEV.md`。待新版 ROM 手机验收。

## REF-369G@｜冰之通路四块怪力石头落洞反馈（开发态）
以 Gold `IcePathB1F.asm` 原版石头落洞演出为依据，补上四块石头落入未填 PIT 后的 30 帧停顿、Strength 音效、80 步地震和文字提示，继续保留独立 PIT/石头事件位、源图隐藏与下层静态落石显示。REF-369E 保存花屏修复和 REF-369F 边界修复不变；玩家踩洞仍封闭，四块石头完整实机碰撞和落洞流程仍需测试。详见 `docs/REF369G_ICE_PATH_BOULDER_FALL_FEEDBACK_DEV.md`。

## REF-369F@｜修复冰之通路外围岩石边界（开发态）
按 Gold 地图属性核对，B1F 与 B2F Mahogany 地图对象边界块应为 `$19` 岩石，却被早期 REF-367K/368A 误设成 `$09` 地面。只修正两处 Border Block，保留 REF-369E 隐藏精灵修复、不动 `.blk`、Save、事件位、碰撞及 BANK0；新增五层及负向审计。详见 `docs/REF369F_ICE_PATH_GOLD_BORDER_CORRECTION_DEV.md`。用户已确认 REF-369E B2F 保存后不再花屏；本轮地图边界仍需手机验收。

## REF-369E@｜冰洞 B2F 保存返回隐藏落石精灵 ID 修复（开发态）
撤销 REF-369D 无实机效果的 Save 返回图块重载；修复 B2F 四块未落石头（及 B1F 已掉落石头）将 Sprite ID 写 0 的逻辑。由于 HOME CloseTextDisplay 后的 InitMapSprites 会读取全部对象图片 ID 并减一，零 ID 下溢到 $FF 越出 SpriteSheetPointerTable。仅用非地图坐标 $FF/$FF 隐藏，保留合法 SPRITE_BOULDER 图片 ID 与分配槽，事件位及碰撞策略不变。尚须手机复测，不能宣称花屏已修，详见 docs/REF369E_ICE_PATH_HIDDEN_SPRITE_RELOAD_DEV.md。

# REF-369D｜实际调用链陷阱：不要把 Save 修复写在 EXIT 分支

1. `StartMenu_SaveReset` 保存后直接 `jp HoldTextDisplayOpen`，**不进入** `CloseStartMenu`／`StartMenuPrepareClose`。REF-369C 把 tileset reload 放在后者，并以源码存在性门禁宣告 PASS，但用户新版视频仍然花屏。这是确定的旁路错误，切记先追真实 A/B/START/SAVE 的控制流。
2. REF-369D 在 `SaveSAV` 与 `LoadScreenTilesFromBuffer2` 之后、`jp HoldTextDisplayOpen` 前以 `wCurMapTileset` 守卫调用 `ReloadTilesetTilePatterns`；撤回旧旁路分支。只用 `call z` 控制调用，ROMX Bank $04 理论 +8B，ROM0 不增；仍需用户用原工程编译核验 Bank 空间。
3. 新门禁直接审查 Save 块的完整指令顺序，故意把修复搬回关闭 helper 必须 FAIL；单纯检测源码包含 `ReloadTilesetTilePatterns` 不能证明运行时可达。静态测试不代表手机花屏已经修好。

详见 `docs/REF369D_ICE_PATH_SAVE_LIVE_RETURN_DEV.md`。

# REF-369C｜START Save 后地图图块显示恢复（待手机验收）

1. 用户视频表明冰之通路 B2F Save 之后即时花屏，关闭并重新读档或上下楼梯切图后立即正常。这不等于存档本身损坏；也不能据此证明所有旧事件位安全。
2. `StartMenu_SaveReset` 通过 predef SaveSAV 显示保存 UI，随后走 `StartMenuPrepareClose` 的 full restore 与 HOME `CloseTextDisplayAfterWindowHide`。HOME 恢复人物和地图 tilemap，但不会重载 `vTileset` 的完整图形字节；楼梯进图会调用已有图块加载器。
3. 本轮作为受限的修复候选，仅在 Ice Path 保存后关闭菜单时调用 `ReloadTilesetTilePatterns`。START 两种菜单索引分别为含图鉴 5／不含图鉴 3；不应无条件给所有 Kanto/Johto 地图加 LCD-off 传输，也不应绕过带 Carry 的 HOME close tail。当前无手机验证能证明图形重载就是唯一根因。
4. 新增 `tools/johto_ice_path_save_return_369c_audit.py` 校验调用链、地图和菜单索引条件、源码 BANK0 安全入口，并通过负向错误注入验证；不能代替 ROM 编译、MAP、VRAM Bank 逐帧调试及设备检查。

详见 `docs/REF369C_ICE_PATH_SAVE_SCREEN_RESTORE_DEV.md`。

# REF-369B｜存档事件位分配与迁移边界

1. `wEventFlags` 从 `$D7CB` 开始；`EVENT_xxxx / 8` 是相对事件数组的字节偏移。不能把 `EVENT_9D7 / 8` 再加 1，否则从 D854 错跳到 D855。
2. D855 bits 0–7 全部有归属（Johto Fly 与 Articuno），不是空闲尾部。REF-369A 曾错误把 PIT 状态写到 D855 bits 0–3；不能从旧值推断原始 Fly/Articuno 状态，迁移不得自动清 D855。
3. REF-369B PIT occupancy 使用 D852 bits 2–5；D852 bits 0–1 是 Seafoam B2F，bits 6–7 是一次性迁移签名。源石头状态用 D853 bits 4–7；D853 bits 0–1 是 Seafoam B3F，bits 2–3 是 Ice Path 出口锚点。迁移必须分别使用 `$C3` 和 `$0F` 保留共享字节的其他所有者。
4. 每次新增存档位都要审计整段事件常量、实际引用模块、共享字节掩码和旧档迁移；仅检查“索引在 wEventFlags 长度内”不足以证明无冲突。测试必须注入错误地址/掩码，并验证其他地图事件不被修改。

详见 `docs/REF369B_SAVE_FLAG_ISOLATION_STAGE1.md`。

## REF-369A｜历史 WIP：Strength 推石和 PIT 的源码易错点（事件位分配已废弃）

1. 金银版四处 B1F PIT 编号和原版楼梯序号不能压缩；B2F PIT 是到达槽，不可当作主动踩入 Warp。当前**仅石头可入坑**，玩家仍封闭。
2. 石头从初始格推走后不可保留初始位置的硬编码墙。落下石头或尚未出现的 B2F 石头除了清绘图 ID，还要同时使 SpriteStateData2 的地图 Y/X 离图，避免出现透明碰撞体。
3. `CheckBoulderCoords` 必须配合正确的 1-based sprite index，保存时区分源石头索引与目标洞索引。持久 event 位避开 Ice Path 出口锚点和 Dark Cave 出口锚点。
4. ROM Bank3 几乎没有空闲。跨 Bank 对 Sprite 碰撞返回 A 会被切 Bank 覆盖；原 `CheckForBoulderCollisionWithSprites` 阻挡时改为等长 `scf; sbc a; ret`，使 Carry 可靠但保持 A=$ff；无需扩大 Bank3。`SFX_STRENGTH` 并非本工程定义，须使用已有 `GSSFX_BURNED_TOWER_STRENGTH`。
5. 静态测试无法证明实际 ROM 汇编、声音、落下帧和手机状态。项目规定开发阶段只交单 ZIP/两互斥补丁，用户进行 ROM/MAP 和实机验证。详见 `docs/REF369A_ICE_PATH_STRENGTH_BOULDER_PIT_DEV.md`。

# CLEAN REF-368｜冰之通路五层及冰面滑行动画正式收口（Git 双提交材料）

- 基线：`常规功能备份`／`cd88452a05e9399b469f12fe2c6c89dd532dfcfb`（正式 REF-367）；最新用户上传 `REF-368G.patch` 工作区，目标正式游戏版本 **REF-368@**。
- 五层 Gold 冰之通路、70 张活动图、188 条方向 Warp；保留楼梯、跳崖、洞穴逃离、合法地面自行车、自动滑行以及步行滑行固定脚步帧。额外保留用户手机工作区五处 `jr`→`jp` 跳转修正，绝不回退到上轮 AI 版本。
- **骑车边界明确保留**：ICE 上不能新上车；已骑车从 FLOOR 进入 ICE 仍保持骑行，不会自动下车（当前自定义策略，不等于 Gold 原版严格 DUNGEON 下车规则）。用户观察到骑车动画并表示可接受；如需强制下车应另起运行代码开发与手机复测。
- **尚未完成**：Strength 推四石头、PIT 四落洞、碎岩、道具、NPC 等；无本轮四版本 ROM/MAP 和 ROM0 空间证据，不宣称冰洞所有玩法或全量历史审计已经完成。
- 累计未提交变更既有游戏功能又有 `tools/` 审计/测试，按最新规范 **模式 A**：单一 ZIP 内三份补丁、两份日志；01（已安装用户 REF-368G → CLEAN）与 03（干净 REF-367 HEAD → CLEAN）互斥；再用 02 暂时撤回工具/文档进行功能提交，反向恢复 02 后提交工具/文档。Git Commit/Push 由用户自己执行。
- 详细基线、测试命令、历史失败、实测边界与交付步骤见 `docs/CLEAN_REF368_ICE_PATH_SLIDE_FINAL_ACCEPTANCE.md`。

## REF-368G｜冰面滑行不是普通走路动画
Gold/Silver 冰面滑行时角色仍沿格移动，但脚部不交替迈步；不要把 `AdvancePlayerSprite` 的移动动画直接当成冰面视觉规范。此工程仍复用正常 `AdvancePlayerSprite` 推进坐标和滚屏，只在 `UpdatePlayerSprite` 里、已更新 facing 后且 `wWalkBikeSurfState == 0 && wIcePathSlideHeading != 0` 时把 `wSpriteStateData1+7/+8` 清零并跳过 walk-frame counter；这样固定脚步姿势但保留方向。不能对骑车状态套用此分支，否则会冻结自行车动画。碰撞停下会清滑行头，随后普通站立/步行动画自然恢复。参考 Gold/Silver 冰面动画对照：`docs/REF368G_ICE_PATH_SLIDE_FIXED_POSE_DEV.md`。

# REF-368F｜原生 ICE 滑行跨 Bank ABI 与输入时序
**易错**：`callab` 把 B 写为目标 Bank、HL 写为入口；不能先以 B=Y/C=X 再跨 Bank 调 Gold role，必须在目标包装函数中重新装载坐标。Bank 恢复会覆盖 A，但 Z 标志可保留，所以以 `cp 2` 的 Z 标志区分 ICE。滑冰不能在读图/落洞 Warp 到达即发射，必须在实际一步动画结束后记录上一移动方向；在下一帧 Joypad 和脚本处理后、常规碰撞前注入方向。普通碰撞失败要清状态，否则会对墙无限自动撞击。使用已有地图进入清零的 `$D67C` 不增 WRAM，不借用 `$D7A3`，不直接改玩家坐标。当前无最新 ROM/MAP/手机证据，不以静态通过冒充运行可玩。

## REF-368D｜看见楼梯却撞墙：别只查 Warp 表
B1F 第八个 Gold 梯在 `(11,27)`，先前误复制第七个 `(5,25)`，导致第七/八 Warp 同格，真正第八梯又被角色碰撞拒绝。修正对象必须同步放行地形、路由源/目标序数与 `johto_warp_field_entry_contracts.json` 的预期落点，否则新源码也会被旧审计误报。Gold 1F 有四个方向跳崖，B2F Blackthorn 有六个；**地形存在不是可跳**，`HandleLedges` 必须挂到玩家 LAND 网关并检查跳跃状态。新增山洞还要查自行车公共入口、Dig/离洞绳、两端出口和已读存档来源，不能仅在内部写一个 helper。冰洞 Dig/绳首次使用要有从室外进入记录，旧存档无合法来源时拒绝，不得送去旧治疗中心。详见 `docs/REF368D_ICE_PATH_STAIR_HOPS_FIELD_FIX.md`。

## REF-368C｜最后一块 B2F 烟墨侧避免串图／Warp 错位
ID97 本图只有 10 列 18 行，Gold role 读取必须 y*10+x，不可沿用 ID96 的 y*20+x。两处 Gold LADDER `(3,15)/(3,3)` 分别回 B1F #8 和 B3F #2；不要压缩 Warp ordinal。五个 Gold HOP 格的方向有一格 DOWN_LEFT；跳台必须使用实际源坐标并安全落到两格外，不能将 ICE 当成固体或自动滑行。已接地图不代表 Strength/PIT/ICE 真正完成；同样不能把旧迁移冻结规则失败说成运行 BUG 或把纯静态 PASS 当 ROM 通过。见 `docs/REF368C_ICE_PATH_B2F_BLACKTHORN_FINAL_MAP_DEV.md`。

## REF-368B｜B3F 第四层两梯一开的保护边界
Gold B3F #1 `(3,5)`↔Mahogany B2F #2 `(9,11)`，且 B3F #2 `(15,5)` 必须封闭至 B2F Blackthorn ID97 真正开放；两个 Gold B3F LADDER 不能全部走通。没有 Rock Smash 不应提前放出岩石或永冻冰道具对象；旧 MAP 属 REF-368A，不能验 REF-368B 的 ROM0。详见 `docs/REF368B_ICE_PATH_B3F_FOURTH_FLOOR_DEV.md`。

## REF-368A｜冰之通路 B2F Mahogany 单区开发候选
B2F 四格 ICE `warp_event` 是 B1F PIT 的**到达目标**，不能当主动 STEP_IN 源 Warp；B2F Gold #2 是未开放 B3F 的梯子，需保留 ordinal 并封闭。不能把过去的“B2F 全封闭”冻结审计直接放开；应明确允许 Mahogany ID96 并保持 Blackthorn ID97、B3F ID98 关闭。旧存档 WRAM 对象不因换 ROM 自动刷新。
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

## REF-367L：不允许把没有对象精灵的硬阻挡作为临时替代
- REF-367K 在 Gold B1F 四个固定石头坐标 (11,7)/(7,8)/(8,9)/(17,7) 提前实施硬阻挡，未生成对应可见对象，导致手机上看到无遮挡地面却撞墙。
- REF-367L 仅新增四个原版 SPRITE_BOULDER 静止对象，保持原版坐标及已有硬阻挡；未启用 Strength 推动/落洞和滑冰。专项审计增加对象数、坐标与阻挡一致性反向测试。
- ROM 编译、MAP ROM0≥64 B、手机显示与楼梯返回仍必须由用户验收。

## REF-367K｜B1F 双楼梯、洞口与未启用机关的防回归
- Ice Path ID95 B1F（10×18 block／20×36 8x8 格）开放 Gold 资源、独立碰撞、Ice Path B1F 地点牌，1F ↔ B1F 两组 Gold LADDER 双向传送（1F #3/#4；B1F #1/#7），保持 Gold ordinal。
- B1F 四个 PIT、两处 B2F 楼梯保持封闭；四处 Gold Strength 石头坐标作为固定阻挡，暂不生成可推动对象。ICE 仍普通行走。ROCK SMASH、剧情、NPC、野怪未启用。
- 待用户 RGBDS 0.5.2 四版本编译、MAP ROM0≥64 B 与手机双方向楼梯/阻挡验收，不 Commit/Push。

## REF-367J 开发记录：Ice Path 1F 楼层与自行车（非正式 CLEAN）
- 城都活动地图全用共享 `$FC` 句柄，旧关东 `.ResolveKnownFloor` 无法直接按 ID70 生效；原 `.johtoIcePath` 经过 `.johtoResolved` 将 `B=0` 清空，导致缺少楼层。现在同一 Johto ID 分支返回 `B=1`，复用既有地点牌后缀绘制，不额外写存档字段；其他 Johto 多层地点留在 TODO。
- 1F 新地图的 Tileset ID41 没有列入 Kanto `BikeRidingTilesets`，公共 `IsBikeRidingAllowed` 未分派 ID70；现在从公开入口转向 ROMX 的单图 Gold 角色判定，只有 role0 FLOOR / role5 DOWN 地毯允许新上车，role2 ICE 不能从此处新上车。不要直接把 `JOHTO_ICE_PATH` 加入全局 BikeRidingTilesets（会绕过地形权限，也可能提前影响未开放地下层）。
- 保留 1F 的普通冰面行走、两处室外进出口、封闭 B1F 楼梯、现有 Palette 与地图资源。不修改 ROM0、关东楼层与骑车表、黑暗洞穴已通过的逻辑；静态门禁不等于 RGBDS/手机实测。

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

## REF-367F 警示：Ice Path 1F 刻意普通行走
- 1F 激活不意味着 B1F 自动开放；冰面暂时按地面、两处楼梯封闭。新增地图时必须同步 Town Map、music、bike/warp 检查及真实外门自动迈步。禁止借用本次 Gold 资源强行启用滑冰。

## REF-367E 新防回归：分层冰洞资源/门口错误
- 原项目 Makefile `clean` 删除 `*.2bpp`，固定 Gold 1F 图像资源不能只做无备份的预生成 `.2bpp`。本次使用持久 `.bin`（96 tiles × 16 字节），在 1F 审计内强制长度与 SHA-256，避免包里字节丢失或错误调色。
- Gold Ice Path 1F 四个 Warp 的**序号顺序**必须保留。未开放 B1F 时，两个 LADDER 位置使用 `$ff,$ff` 封闭而保留 ordinal2/3；提前打开会进入未登记地图并产生 SoftReset/卡图风险。
- 1F Route44 与 Blackthorn 地表区域不直接相通；不能为了让单层贯穿而造一条虚假地形捷径。新的 `tools/johto_ice_path_1f_367e_audit.py` 强制检查两端、存储、文件哈希、封闭楼梯及真实 Gold 图的受限路径模型。

## REF-367D｜滑冰惯性状态的调用时序与存储冲突
- 单纯判断 ICE 前方可走不会自动带来滑行：必须在一步动画完成后捕获真实运动方向，并在下一次键盘处理前用**旧**朝向覆盖新输入。撞墙应解除状态并允许正常转向，不能每帧发出碰撞声。
- `wUnusedD71F` 实际由 `engine/items/items.asm` 写入，不能因为变量名称含 `Unused` 就借用；当前实现采用调用者传入 E 的纯寄存器状态，尚未选用 WRAM。B2F 的四个 ICE 落点来自掉洞，不是下一步自动滑行的触发源。
- 静态 ASM 解释器与 Gold 数据一致不等于玩家输入/动画实际经过该代码；后续必须检查公共入口分派与 ROM 构建，否则可能重现早期自行车“底层函数存在但不能使用”的问题。

## REF-367C｜ICE 静态角色、惯性与 ROM 移动入口必须分开验收
- Gold ICE 不等于“下一格可以走”：冰上连续方向由上一步运动决定，前方墙体/UP_WALL 必须停止并允许新方向。不能在每帧重新读取玩家 Joystick 方向而打断滑动，也不能遇墙后持续强行移动。阶段原生 ASM 只返回可走/ICE/PIT 角色，不移动玩家，后续连接 `home/overworld.asm` 时必须另查实际入口、状态与动画。
- 冰洞的 B1F `PIT` 是单向掉落，而 B2F 目标 ICE 仅是落点；不允许把 B2F ICE 的 Gold `warp_event` 当成主动返回楼梯。Strength 对象碰撞必须额外处理，不可仅以地形前一步 PASS 宣称能推动石头。所有地图未完成前禁止提前 INCLUDE 或开放入口。
- REF-367C 的 ASM 有限指令解释器可捕捉分支和 JR 范围、局部标签/非法指令，但并未执行目标 CPU 上的图形/动画/Bank/WRAM。必须由用户 Termux 的 RGBDS 0.5.2 与手机 ROM 验证最终通路；详见 `docs/REF367C_ICE_PATH_NATIVE_STEP_DEV.md`。

## REF-367B Ice Path：不可先开图后补滑冰/掉洞
- Gold ICE 上持续滑动与普通地面/地毯不同，B2F 四个 ICE `warp_event` 仅为 PIT 到达点。误把所有 Warp 设成 STEP_IN 会在玩家掉落后立即逆向传送；误将 `ICE_CAVERN` 的块/碰撞直接套给 Gold ice_path，会出错画面或地形。必须用专用 64 块源 art 和 3,060 格角色表，并在真实输入链实现滑动。
- Gold B1F 四个 Strength 可推石头是谜题本体，不得因 Rock Smash 技能延期而一并不做。模型的动作审计只验证状态规则，不能代替 RGBDS、ROM0/MAP 或玩家实机测试。

## REF-367A Ice Path 地形暂存与防误启用（2026-11-10）
- **源图块错配**：RPP `ICE_CAVERN` 与 Gold `TILESET_ICE_PATH` 不能按相同块 ID 使用。五图保留独立 Gold 原始图片、64 metatile 二进制、碰撞索引；未建立正确 RPP tileset loader 前不能注册地图。
- **目的地当源 Warp**：Gold B2F 圆朱侧的四个 `ICE` warp_event 是 B1F 的 `PIT` 落点，本身不可踩入返回；新增审计把这四格锁为 arrival-only，故意把其触发改为 STEP_IN 必须报错。
- **Rock Smash 与 Strength 混淆**：本批不做 B3F 可碎岩石，但 B1F 四个 Strength 石头和四个落洞是地图基本机制，不得以延期 Rock Smash 为由跳过。未实现独立滑冰、落洞、力量推石时保持 65 图、172 Warp 不变。

## CLEAN REF-366｜联合洞穴遗迹侧口的到达动作与验证边界
- Gold 遗迹两个 CAVE 口位于不直接连通的外围片区：Ruins (6,19) 与 (6,27) 不能合并。B1F 的 (3,3)/(3,11) 是独立 DOWN 地毯，RPP 源 ordinal 0/1 对应 Ruins 外 ordinal 3/4。双端不同触发语义，离洞落在 CAVE 后只在室外安全自动下走，不能让 B1F 的地毯自动走入障碍。
- 本批新工具约束了 Warp 对象编号、公共入口分派、到达动作以及错误方向；故意改错路由/落点应触发负向审计。工具检查通过仍不等于模拟器中的自动动画、洞穴实际可达路径和存读档通过。
- 用户表示“现在能进去了”，同时确认需要从联合洞穴 1F 的合适楼梯入 B1F；这不等于所有侧口及其它场地动作完整验收。此轮不改动已确认能够进洞的运行逻辑，提交前仍需新 ROM/MAP 和设备复测。

## REF-366A：同一 B1F 两个不同区域侧洞口防漏检
- Gold Ruins 外部两个 CAVE 格属于两片分隔区域；不能把外侧 #7/#8 合并或把 RPP ordinal3/4 错当 0/1。
- 进洞是遗迹室外 UP→STEP_IN，出洞是 B1F DOWN 方向地毯→室外 CAVE 落点，并必须自动走到室外下方 FLOOR；B1F 地毯到达不可自动走进墙。每次补 Warp 都检查从游戏公共入口到后续自动迈步的整链。
- 本批保留已有地图与洞穴移动，禁加 Rock Smash；四版 ROM+MAP 由用户执行，静态门禁不是 ROM 运行验收。

## CLEAN REF-365｜洞口落点与 Bike 入口审计失败模式（2026-11-10）
- REF-365C 用户设备反馈揭示：低层洞穴角色地形已支持自行车，但公开 `IsBikeRidingAllowed` 未路由新 ID99；注册 Warp 成功但到达 `JohtoPilotGateArrivalStep` 未执行洞内 CAVE 格的安全自动迈步。
- 不能只静态搜叶子 helper，也不能对所有 WARP_CARPET_DOWN 统一下走。ID190 `(17,1)` 踩入洞口从 ID99 返回后必须下走到 FLOOR `(17,2)`；ID99 `(3,25)` 目的地下面 `(3,26)` 是墙，必须保持站位。
- 已在 `tools/johto_warp_field_entry_gate.py`、`tools/tests/test_johto_warp_field_entry_gate.py` 中补入口实际分支追踪与故障注入，统一验证入口优先运行新门禁。旧 168 路的冻结库存 ≠ 168 路均已深度模拟/手机验收。独立留存主迁移审计过期断言，不为凑绿修改游戏 ASM；检查细节与剩余风险见 `docs/CLEAN_REF365_DARK_CAVE_FINAL_ACCEPTANCE.md`。
## REF-365C｜门口卡住与骑车漏接的审计教训（2026-11-10）
- **功能存在 ≠ 公开入口可达。** 新增 cave stable ID 时必须从 `IsBikeRidingAllowed` 等玩家实际调用入口追到地图专用 helper；只看到 Gold FLOOR/Bike 函数里有 ID99 仍可能无法上车。
- **Warp 登记成功 ≠ 出口动作完成。** 源 Objects ordinal、目标 Objects ordinal、目标角色格、`JohtoPilotGateArrivalStep`、自动 DOWN 的安全下一格及邻格负向都必须同查。Gold CAVE `(17,1)` 必须下走；Gold DOWN 地毯 `(3,25)` 下面是墙，必须停留。
- 禁止为每张图统一强制 DOWN、禁止只增冻结测试里的地图计数或用静态关键词冒充 RGBDS；使用 `tools/johto_warp_field_entry_gate.py` 与负向用例，新增地图扩充可执行覆盖而不靠假绿。
- **边界**：历史 168 Warp 仅冻结改动库存，其中黑暗洞穴 8 条有新增深入审计；其余历史路线、模拟器动画及旧存档不可被推定通过。完整记录 `docs/REF365C_WARP_FIELD_ENTRY_GUARD_DEV.md`。

## REF-365C@ 设备反馈修复｜洞内返程自动迈步与烟墨侧自行车（开发测试）
- 用户在 REF-365B 实机确认室外 Route45 进出正常，但同层洞内返程落点不会自动迈步；源码根因是 `JohtoPilotGateArrivalStep` 对 ID190/ID99 一律直接返回，漏判洞内返回目标。现在仅 **ID99 `(3,25)` → ID190 `(17,1)`** 的到达格在 Gold `CAVE` 上自动向下走到安全 `FLOOR (17,2)`；ID190 的 Route31/46 室外入口地毯和 ID99 的 `(3,25)` / `(23,3)` 都不额外移动（ID99 `(3,26)` 是墙，不能照搬）。保留方向限定和不连环 Warp。
- 用户反馈 ID99 无法使用自行车；根因是 `IsBikeRidingAllowed` 外层只分派 ID190，尽管 ROMX `JohtoDarkCaveBikeFloorAllowed349` 已兼容两张地图。已将 **ID99** 加到相同分派；仍仅 Gold FLOOR/合法地毯能上车，水、墙、跳崖和洞口不放行。ROM0/Bank0 未修改；场景走现有洞穴动画保护。
- 维护 `tools/johto_dark_cave_365_audit.py` 的两条实际调用链检查和错误注入测试，原 `test_rom0_relief_349.py` 的旧哈希比对通过剥离两张图专用新增分派恢复历史不变体，避免旧合同误报。使用 `jp z, .gateTop` 避免到达函数增长后潜在 JR 跳转过长。
- **保持不变**：65 张地图／168 条 Warp、31/46/45 室外路由、两个洞内方向触发、Surf/Flash/跳崖/Dig/离洞绳、Rock Smash 技能与碎岩物件延期；无遭遇、NPC、剧情。需要手机重新构建四版、审查 MAP、实测洞内返程和骑车，才可验收。未自行 ROM 编译／Commit／Push。

## REF-364 工具审计：不要把历史版本快照当成当前功能合同
- 可复用审计应验证当前源码之间的关系，不应无理由固定 `REF-343@`、60 张地图或 142 条 Warp。当前 roster 是 64 张活动地图、164 条注册 Warp；主迁移审计负责逐条验证完整路由。
- 负向故障注入必须锚定具体字段/分支，不应假设某个 token 永远紧邻 `$FF` 或两个地图分支相邻。先定位唯一语义位置，再只修改该处。
- Union Cave 现行模型是 1F、B1F、B2F 三层：到达不自动迈步；LADDER 与 DOWN 地毯按准确地图/槽位区分；B1F/B2F 内部楼梯不得通过碰撞触发。
- `johto_union_cave_collision_340_audit.py` 需要外部 Gold 源码，并覆盖主迁移审计没有覆盖的逐格陆地/Surf 移动图；缺少 Gold 输入时应标记未执行，不要因工具无法运行就删除。
- 上传快照若缺少 `data/wild_mons.asm` 所引用的 `data/wildPokemon/*.asm`，图鉴地点测试不可验证；不要用空文件或 skip 把缺失源数据伪装成通过。

## REF-364 TOOL-CLEANUP-1｜保持工具单一入口并正确归档历史测试
- 同一预检查器不得在项目根目录和 `tools/` 同时保留副本；双份内容相同也会造成入口与维护责任分叉。当前唯一命令是 `python tools/johto_table_assert_preflight.py --root .`，回归测试锁定模块路径。
- 仅有 `from *_305 import ...` 的 `_304.py` 六行 shim 不再作为当前入口；历史阶段说明保留，当前实现与测试应指向 `_305.py`。
- 整类无条件 `@unittest.skip` 的旧快照不应留在活跃测试发现目录；归档时保留原文，并使用 `.py.disabled` 等非测试扩展名。先确认被测试的工具是否仍由总审计调用，不能连工具模块一起误删。
- 没有静态调用不等于没有维护者手工调用；B1F-339、Collision-340 在完成断言覆盖和依赖对照前继续保留。

## REF-364｜图鉴栖息地 buffer 写入与地区形态 AREA 区分
- `ZeroOutDuplicatesInList` 在写入完成之后才去重，不能替代 `FindWildLocationsOfMon` 写入之前的容量保障。#054 在 `CheckMapForMon` 每组匹配到首个物种后直接跳过其余槽位，保留陆地／水面两组独立检查；预算按新记录数+两个逻辑节点+终止符 ≤30B，负向例子为 31B 越界拒绝。
- `wPokedexViewForm` 只参与形态图鉴详情；栖息地 AREA 仍按 `wd11e` Species 查询 `WildDataTable`，没有读取 `RegionalFormWildEncounters` 的精确槽位映射。**不能把 #054 去重误认作地区形态地点解耦。** 相同地图能出现两种形态，未来必须按 `MapID + 来源 + 槽位 + Species + Form` 核对。
- 详见 `docs/CLEAN_REF364_POKEDEX_HABITAT_ACCEPTANCE.md`；静态数据检查不代表所有 ROM/MAP 或设备验证。

## REF-363｜玩家与对方训练师退场必须共用 palette-safe 7 行 tile-only 刷新
- **最终合并状态**：用户撤回 REF-362 独立提交，本次 REF-361～363 由 REF-360 一次合并；不能把中间 REF-361 的普通属性复制路径当作最后正确实现。录像 `363.mp4` 覆盖三次敌方右退场，未见绿色/粉红跳色；这不替代未归档的四 ROM/MAP。
- REF-362 只修了玩家 A=9 向左退场；对方 A=8 向右退场仍走 AutoBG 的旧分批路径。若目标是双方退场都不撕裂，不能只改玩家分支或留下 `.enemyNormalTransfer` 回退；两条方向都必须在每一步把更新后的 7 行提交到同一次 VBlank。
- 玩家训练师占 BG row 5..11：源 `coord(0,5)`，目标 low offset `5 * BG_MAP_WIDTH`；对方训练师占 row 0..6：源 `coord(0,0)`，目标 low offset `0`。两者均使用 `$87`（7 rows + bit7 tile-only），只写 VBK 0，保留战斗已经建立的屏幕坐标 CGB 属性图。
- 两条路径都必须在开始循环前保存 `H_AUTOBGTRANSFERENABLED` 原值并关闭自动分批刷新，所有 9/8 步完成后原样恢复（包括原值为 0）。不能只在玩家路径保存，也不能返回时无条件设为 1。每步继续 `DelayFrame` + `DelayFrames 1`，即原 2 帧节奏。
- `H_VBCOPYBGSRC` low byte 是 VBlank copy 的 enable flag：先清零，写 source high、destination low/high、row count，最后才写 source low。不要让 VBlank 在参数未完整时消费队列。
- tile-only 每行复制 20 列，VRAM row stride 为 32。敌方 row0..6 不跨 `$xxFF`；玩家 row5..11 会在 row8 跨页，必须保留 `inc h` 进位。旧 HP row2/9/10 tile-only 调用也必须保持地址序列不变。
- 仍不得使用 `WindowTransferBgRowsAndColors` 覆盖 VBK 1；双方颜色正确性与头身完整性均需在真实战斗画面验收。静态测试不能代替四种 ROM/MAP 和设备录像。

## REF-361→REF-362｜玩家训练师左退场颜色回归的原因与防止方式
- **这次回归是 REF-361 引入的，不是中文版调色板移植造成的。** REF-361 为了让玩家 7 行训练师图在同一次 VBlank 完整更新，错误地选用了普通 `WindowTransferBgRowsAndColors` 属性复制路径；该路径与 REF 战斗实际使用的屏幕坐标 palette map 不兼容。
- `color/color.asm::SetPal_Battle_Common` 将 `W2_TileBasedPalettes=0`，此时 `W2_TilesetPaletteMap` 是按屏幕坐标建立的 20×18 palette map；`color/refreshmaps.asm::WindowTransferBgRowsAndColors` 却把源 Tile ID 当索引读取该表。REF-361 通过该 helper 把无关 palette index 写入 VBK 1，因而在玩家开始左退场时可能造成披风/头部和对方 Pokémon 局部绿色、粉红色跳变。
- **修复原则**：玩家退场只改变 `wTileMap` 中的 Tile ID，不改变屏幕区域的 palette 归属。REF-362 改用 `H_VBCOPYBGNUMROWS` bit7 tile-only 分支，只写 VBK 0、保留已经正确建立的 VBK 1 属性图。不能因 helper 名称带 `AndColors` 就假设其属性索引语义适用于所有 palette map。
- 不直接移植中文工程的 Palette ID、颜色表、缓存同步或 loader；必须沿用当前 REF RGB555 与 `W2_BgPaletteData` / `W2_SprPaletteData` 管线。
- tile-only 分支每行复制20列，VRAM row stride 为32；跨 `$xxFF->$xx00` 时必须把目标高字节 `H` 加一。玩家从 row5 复制7行会跨页，缺少进位会破坏后续行；既有 HP row2/9/10 调用虽不跨页，也必须保持原行为。
- 颜色回归至少覆盖男/女玩家、退场前/逐步移动/完全离场后，以及对方 Pokémon 同时显示的帧。静态检查能证明不再改属性图和地址进位，但不能替代 CGB 实机颜色观察、Red/Blue/TEST 链接与 MAP 空间验证。

## REF-361｜跨 Bank 退场 ABI 与全高度 BG 原子复制
- 战斗 `$0F` Bank 几乎满载，不能把中文的 7 行原子复制直接粘到 `engine/battle/core.asm`。仅保留原 `SlideTrainerPicOffScreen` 入口，在浮动 ROMX 放实现；通过 `hSlideAmount` 保存 A，DE 保存调用方 HL。普通 `jpab` 会覆盖 A/BC/HL，若无桥接会把训练师图片指针当函数地址，导致错误移动甚至内存损坏。
- 玩家图高 7 tile rows，而 AutoBgMapTransfer 每帧只上传 6 行，所以图块更新先后帧会造成头身撕裂。玩家左移必须停掉自动分三份刷新，排队 `VBlankCopyBgMap` 复制 `coord(0,5)` 的全部7行，设置源 LOW 字节为最后使能动作；必须补足最后一行且每步保持2帧。敌人右移不走该保护。 该条描述 REF-361/362 的历史范围；REF-363 已把同样的 7 行 tile-only 原子刷新扩展到敌人 row0..6。
- REF-361 初版曾使用普通 `WindowTransferBgRowsAndColors`，并错误地认为 bit7 tile-only 路径不能用于7行。REF-362 已纠正：战斗使用屏幕坐标 palette map，普通 helper 的 tile-ID 属性查找不兼容；tile-only 分支现已补齐跨页进位，退场只复制图块并保留 CGB 属性。不要再按本历史条目使用普通属性复制路径。
- 在 `SlideTrainerPicOffScreen` 返回时成对恢复原 `H_AUTOBGTRANSFERENABLED`（包括0），不能强制设置为1；来自用户/训练家两种 A=9/8 调用合同不允许改。静态 pytest 不替代 ROM/MAP 与逐帧视频。详见 `docs/REF361_PLAYER_TRAINER_LEFT_EXIT_DEV.md`。

## REF-360｜菜单下方文本框与地图精灵 OAM 裁剪的时序约束
- `UpdateSprites` 会通过 `CheckSpriteAvailability` 读取当前 `wTileMap` 判断地图人物是否被菜单/文本框遮挡。因此，多框菜单若先绘制上方列表并调用 `UpdateSprites`，随后才创建下方提示框，遮挡判断读取的是不完整 TileMap，人物 OAM 可能残留在后画文本框边缘。
- 对这种布局，精灵裁剪必须在**所有会遮挡地图人物的 BG/Window 文本框与文字均绘制完成后**、重新开启 BG 自动传输前执行。优先移动已有的一次刷新，不盲目新增第二次调用，也不要全局关闭地图精灵更新。
- 回归测试应锁定顺序：上方框/菜单 → 下方框/提示文字 → `UpdateSprites` → BG transfer enable；并检查首次打开、B 返回、退出后地图人物恢复。仅检查 `UpdateSprites` 存在或菜单文字正确，不足以覆盖该时序缺陷。

## REF-353｜已暗洞穴转场与倒序淡出表注意事项
- 原来的特殊洞穴以 `wMapPalOffset` 选择 LCD-off，能造成黑→白→黑；正常房门和洞口 Warp 统一使用 `PlayMapChangeSound` 的安全 LCD-on 加载，不可因 Flash 状态再恢复旧门控。但特殊 Warp、战斗、启动仍须保留原 loader。
- 旧洞穴已暗（`rBGP=$FE`）时直接调用普通从 E4 开始的渐暗会反向照亮；DarkBG与AlreadyDark两条专用表均依赖 `GBFadeDecCommon` 每次倒序读取3字节、4阶段，因此地址必须指向第4行末尾 `FadePal...+11`，不能写成 `+2`。否则最后不全黑，会泄漏 LCD-on 正在写入的新地图及玩家剪影。
- 静态测试必须同时核对入口地址、逐阶段读取结果、单调变暗、最终 FF 全黑和 `hMapLoadVRAMSafeFlag` 的装载保护范围；仅测试调色板表内容不能阻止错指针。含 `Flash` 技能动画的全白帧不能误判为进出洞白闪，需按真实 Warp 时间窗逐帧核查。
- 用户这次仅复测 Route10 ↔ Rock Tunnel，城都 Dark Cave、DMG/CGB、不同出口、音频、旧档、ROM 链接和新 MAP 仍须单独验收。正式清理的功能/工具/文档一笔 Commit 仅是本用户特批，不自动改变其它项目规范。

## REF-352｜普通房门图形上传提速的防回归边界
- `CopyVideoData` 不是单纯的显存 memcpy：原路径依赖每帧8块的 VBlank 队列；只有 `hMapLoadVRAMSafeFlag != 0` 且 LCDC.7=1 的普通门口，才能转到已通过 REF-351A 合同的 `FarCopyData2`/`CopyData` 安全窗口。必须换算 `C tiles ×16 -> BC bytes`，保留原始 BC/DE/HL 与 ROM Bank；不能以为调用方永远只传固定32块。
- `LoadMapData` 的 guard 必须覆盖 `LoadPlayerSpriteGraphics` 并在其完成后清理，否则旧 BG/OAM 上传可能与新图形竞争。不能因单一录像无异常就删掉菜单、战斗或特殊 Warp 的旧 VBlank 回退。严禁再次加第二套地图 HDMA 或恢复历史双格四写路径。
- 一段录像黑屏帧数下降不等于全部场景显存时序安全。已上传 351C 视频 5 进/5 出测得 16/19–20 黑帧，汉化版 23/27；RPP 参考虽只有进/出13/14黑色帧，但中间夹有白闪，总过渡并不更短。统一按“连续纯黑”及“首次黑到首帧地图”分别计数，保持相同路线/设备/帧率。
- REF-352 不新增地图数据或 SRAM 修改；仍要以新 Red/Blue/TEST MAP 和设备确认 ROM0≥64B、图形、色彩、音效与特殊路径。用户说满意是本次视频可见范围的认可，不能冒充未执行的 RGBDS/设备全覆盖验证。本轮用户最新指示全部改动一次提交：功能、3份 tools/tests 脚本及文档全部同批；不可沿用旧包的任何隔离补丁。

## REF-351B｜CGB 普通门 RGB555 渐暗边界
- 仅普通 `wMapPalOffset == 0` 的 `PlayMapChangeSound` 路径置位门控；Rock Tunnel offset 6、Johto Dark Cave offset 12、Flash、Warp Pad、战斗回图不得继承该状态。
- CGB RGB555 内存按低字节 R[0..4]+G[0..2]、高字节 G[3..4]+B[0..4] 解包；缩放 R/G/B 三通道分别查表后再打包，不能把16位整体右移或缩放字节，否则会跨通道串色。F9/FE还必须临时使用E4身份索引，不能保留原BGP/OBP的灰度重映射，否则会把重映射和RGB缩放叠加成二次变暗。
- F9 与 FE 必须使用不同 WRAM2 输出缓冲区。准备 FE 缓冲时，当前 rBGP 仍为 F9，VBlank 会继续读取2/3缓冲；禁止原地覆盖当前显示缓冲。
- `GBFadeDecCommon` 必须先保存目标 BGP，再准备对应缓冲，最后用短暂 DI/EI 原子提交 OBP1/OBP0/BGP，避免 STAT/VBlank 看到混合阶段；调用 Bank2C helper 时保留 BC/DE/HL，并让 helper 在返回前恢复原 SVBK，避免 BANK2 栈与返回地址错位。
- 普通门渐暗时 BG/OBJ 两个 modified 标志必须同时就绪；只做一次 scanline 检查，再连续写 BG/OBJ 两个64字节缓冲，完成后一起清标志。不要在中间重新检查并拆成两帧。
- 原始 `W2_BgPaletteData` / `W2_SprPaletteData` 不得被缩放或覆盖；渐暗门控必须在 Fade 返回后清零。RGB555静态穷举不能代替目标CGB设备上的颜色观感、VBlank时序和视频复验。
- RGBDS 0.5.2 的 `ALIGN n` 参数是对齐指数，但本项目的 `color/vblank.asm` 被包含在单体 `SECTION "bank2C"` 中；用户实测当前 section 偏移 `$1f6c` 时，即使 `ALIGN 8` 仍报 `Section's alignment fails required alignment`。不要继续调整 ALIGN 数字；两张32项表改为保存完整16位基址到 WRAM2 `$D089-$D08A`，通过 `add hl,de` 索引，不再依赖页对齐。

## REF-351A｜LCD-on VRAM 双字节安全窗口边界
- 只对 `hMapLoadVRAMSafeFlag` 生效且目标起始地址在 `$8000-$9fff` 的 `CopyData` 调用启用双字节窗口；其他内存目标和 LCD-off 继续原快速路径。
- 奇数长度先单独复制一个字节，再将剩余 BC 右移为 pair 计数；不要对原始字节数直接成对读取，否则奇数尾部会越界。
- 两个相邻字节必须在同一次 STAT mode 0/1 观察后、同一 DI 区间内完成；写完再 EI。不得把属性+Tile 两平面四次写入塞进同一 HBlank。
- 该预算依赖 `InitGbcMode` 已切换 CGB double speed；若安全标志未来扩展到初始化、DMG 或未切双速路径，必须回退为单字节安全写。
- 当前 REF-350 行 DMA 仍按每行16字节 HDMA + 末尾4字节逐次安全写；不要与 350E 的双格四写方案混淆。
- 350G历史视频仅是旧基线的观测；REF-351A 必须重新构建和同条件录屏。新 Red/Blue/TEST MAP、ROM0≥64B、ROMX空间、音乐连续性和屋顶/旧档回归均待用户验收。

## CLEAN REF-349｜版本号收口注意事项（2026-11-06）
- 游戏显示短标签仅在 `data/game_version.asm:GameVersionText` 中统一更新为 `REF-349@`；Red/Blue/TEST共享，不恢复独立 TEST-NNN；短标签等长，不能因此冒称新ROM链接和Bank空间已经验证。
- 版号修订时必须同步修正仍在执行的Pokémon Center、Burned Tower版本审计及历史测试夹具；历史阶段标题可以保留，但不能拿旧 `REF-348@` 断言作为当前游戏版本合同。
- 正式清理双提交中版号归第一笔功能提交；两份提交日志只列真实修改。所有静态审计、pytest、MAP和设备剩余项统一写到 `docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md`。

## CLEAN REF-349｜新地图收尾与旧阶段审计合同（2026-11-06）
- 使用用户最新 `REF-348.patch` 重建准确 Worktree（BASE `3a53f2d3`），不再以窗口开发包作为已经提交的源码。64图/164条 Warp；原中心阶段的四个独立审计仍锁定总数162，会令Gold主审计出现1711/1715的假性失败。本轮仅将总量断言升到164，保留原中心具体Warp、护士与旧门房检查，并增加删除Route46一条路由必失败的负向测试；不得直接删除旧审计来换全绿。
- 用户上传的同版 Red/Blue MAP：ROM0均386B、Bank`$01`各4B、Bank`$04`各23B、Bank`$2A`各15,001B；这不是TEST构建/手机全覆盖证据。用户Surf和HOP已明确复测正常；Route46往返、自行车SELECT与禁骑格、Dig/Escape Rope安全回程以及R3/R4的Gold物件/遭遇仍单独跟踪。
- 三件套按模式A功能一笔、工具文档一笔，清理只动工具/文档，不把未提交代码当HEAD，不代编ROM/Commit/Push，详见 `docs/CLEAN_REF349_DARK_CAVE_FINAL_ACCEPTANCE.md`。

## REF-349｜Dark Cave 新地点通用功能审查：Gold 骑车（开发候选）
- 当前基线：用户已确认跳崖/冲浪正常，最新 Route46 双向出口开发补丁已交付；正式 Git HEAD 无新证据，仍为 `3a53f2d3`。本次在双出口工作区之后增加**一项独立的骑车修正**，不更改活动64地图、164 Warp、显示版本 REF-348。
- Gold `data/maps/maps.asm:148` 指定 `DarkCaveVioletEntrance` 的环境是 `CAVE`；Gold `engine/events/overworld.asm:BikeFunction.CheckEnvironment` 允许 `CAVE`，但上车时要求脚下为 `FLOOR_TILE`。Gold `FLOOR` ($00) 与 `WARP_CARPET_DOWN` ($70) 均属于 FLOOR 权限；`WATER/WALL/HOP/UP_WALL/CAVE` 不是。
- RPP 特有的 `JOHTO_DARK_CAVE` 保持 `INDOOR` 图块动画标志防止洞内图像被通用 CAVE 动画写坏，但只对**现役稳定 ID190** 在 `IsBikeRidingAllowed` 里开放骑车：从步行上车时调用 Gold 40x36 角色表检查当前地面（0/6）；已在骑车状态跨图抵达时允许继续骑，符合 Gold 保留 CAVE 骑车状态的行为。未激活 ID99、其他室内、门房、关都规则及通用 BikeRidingTilesets 白名单不变；同一调用点覆盖背包自行车、SELECT 和骑车精灵重载。全程不改 Surf 状态与 Hop 规则。
- **常规功能对照**：31/46双向出口、暗场/Flash、Surf及合法上岸、26处定向HOP、地名和音乐已经有运行接线；Fly/Teleport在本洞不可用，Gold不要求 Cut/Strength；4块可碎岩、3个道具球、隐藏 Elixer 仍属R3；野生遭遇/FISHGROUP_LAKE 及后续事件属R4，不因R2地图通行自动开放；Gold `TilesetDarkCaveAnim` 仍待独立移植。
- **明确阻断**：Gold 的 Dig/Escape Rope 可从 CAVE 返回入口，但当前 RPP `CanUseEscapeRope` 白名单不含该洞，旧 `SpecialWarpIn` 的 bit6 走上次治愈中心（黑屏／Fly 表），不具备按31/46入口来源安全返回的城都实现。禁止仅追加 `EscapeRopeTilesets` 后宣布开放；未来需独立设计路线来源、两洞口回程、旧档及实机验收。
- 开发期按 `docs/JOHTO_CONTENT_BACKLOG.md` 第5节逐项检查：地图/资源/音乐/骑车/场地技能、完整负向审计、ROM0≥64B，Red/Blue/TEST 新链接 MAP、My OldBoy 从两入口骑车、禁骑格、SELECT、Flash、Surf、跳崖、Save/Continue 及旧档仍须用户验证。AI不编ROM、不Commit/Push；交付为一个ZIP内两份互斥的增量与HEAD累计正向补丁。

## REF-349 Dark Cave Surf/HOP 运行陷阱（2026-11-06）
- 仅看 Gold role 表正确/静态 pytest 全绿并不足以验收：`HOP_*` 是实际起跳格而不是前一格；RPP 的 `HandleLedges` 一次模拟两步，必须检查 `HOP→WALL→非墙落点`。Surf 从 WATER 上岸到 HOP 是第一步，下一次朝崖移动才跳；严禁把 WATER 注册为起跳点。
- `hTilesetType=INDOOR` 为避免旧洞穴图块动画，但原 `LoadPlayerSpriteGraphics` 和 `Summary_LoadPlayerSpriteGraphicsLCDOff` 都会撤销室内 Surf。要在两处同时为 Dark Cave 的状态2放行，不把所有室内地图改成 CAVE。
- `ItemUseSurfboard` 主动上岸走独立旧的 tile 白名单，不能只修方向键 Surf；Dark Cave 的白名单是 `$ff`，须使用空间 `JohtoDarkCaveSurfDecision`。徽章入口至少有按 A 与队伍菜单两条路径；Gold Fog，当前暂兼容旧存档 Soul。
- 仅靠静态测试不等于 RGBDS bank 容量、Game Boy 运行时序及用户设备验收。Bank `$04` 旧 MAP 空间紧张，任何新增字节必须通过新 MAP 检查。

## REF-349 Dark Cave：源级表一致不代表出口、颜色、Flash、Surf 实机一致
- Gold Dark Cave 是 `CAVE / PALETTE_DARK`：暗态=Darkness，Flash 后=Night。只把 Dark CAVE 建在新 Tileset 并写 `OUTDOOR_*` DAY 调色会使照亮后的 GBC 颜色不一致。RPP `wMapPalOffset` 通过 `rBGP` 和 `color/vblank.asm` 的转换**同样影响 GBC**，先理解这条路径，再修正基色为洞穴 `CAVE_*`，不能误断「只影响 DMG」。
- RPP `PlayerStepOutFromDoor` 的门砖通用判定只接受 `$39`，Route31 `(34,5)` 洞口为 `$56`。Warp 表 ID、坐标正确也会在出口原地停住。准确返回坐标指定 `D_DOWN`，洞内方向地毯不能同样自动迈步。
- Gold 中 `HOP_*`、方向允许的 `UP_WALL` 属可下水上岸的 LAND；仅认可 FLOOR/CARPET 会制造水边空气墙。采用 Gold 角色+面向方向判定，必须有地图稳定 ID 守卫，避免未来同 Tileset 15×18 烟墨洞使用桔梗侧 40×36 表。
- Bank `$04` 原 MAP 余 11B：切勿在 `StartMenu_Pokemon.flash` 内直接堆积 Zephyr、地图身份、暗态及失败文字；移入浮动 ROMX，仅在原 Caller 保留 `callab` 和状态判定。静态增量预算仅供参考；用户须用 Red/Blue/TEST 新 MAP 证明 Bank 容量。
- 扩新洞前将相同 Tileset 加入 `DungeonTilesets`，否则相同 Tileset 的注册 Warp 可能跳过目标落点坐标重建。Gold 动画尚需专用移植，不能随便把 INDOOR 改成 CAVERN。

## 2026-11-06｜REF-350 ROM0 已验收空间与移出 HOME 的限制
- REF-349 的 5 组 HOME helper 和 REF-350 的 `ResetPlayerSpriteData` 主体已经迁入 ROMX `$2A`；最新用户 Red/Blue MAP 的 ROM0 剩余 421B，项目 ZIP 自带 Red MAP 同为421B；`$2A` 余 15,020B。旧 67B/393B/静态预计421B均是历史阶段证据。
- Bank `$01` 只有 4B 空间，故保留 `ResetPlayerSpriteData` 的 ROM0 `callab` 小入口和 Bank1 两处原近调用。不要为了腾 HOME 而让 Bank1 调用点改成更长的 far-call。
- `GetItemPrice`、`LoadStartupMusicOption`、`GetTrainerInformation` 涉及 ROM/SRAM Bank 模式切换，不做直接移出 HOME 的低风险迁移。任何未来跨 Bank 修改须审查 A/BC/HL、DE、Carry/Z 返回合同并重新进行 ROM/MAP 和手机回归。
- 用户反馈指定六项功能及三项 Sprite 回归实机通过；TEST 与烧焦塔所有路线的穷尽设备测试仍不可宣称完成。

## CLEAN-REF348｜旧阶段断言与现役 Gold 地牢不可混跑
- REF-345/346 的“烧焦塔必须关闭”阶段负向测试有其历史价值，但在63活动图的REF-348上直接调用会失败；应将旧门禁仅用于临时历史快照，同时用现役专项检查验证已开放的11 PIT、5只接收落点、楼梯/怪力。不能靠直接跳过或放宽Gold规则伪造PASS。
- 每增加活动地图都要同步 `tools/johto_surf_active_water_manifest_296.json`：即使 Gold 无水格，也需冻结真实源SHA256和空 `water_yx`；烧焦塔1F/B1F经 Gold 校验均无水格。
- MAP空间须以同版本的 Red/Blue/TEST 新MAP为准。仓内历史 `patches/rppred.map` 并不自动对应最新导出的 REF-348。用户独立审查指出 ROM0=59B 的预算缺口，应独立解决，清理不静默更改输入/跳崖/ROM指令。

## CLEAN-REF344｜旧固定数量审计不能冒充新版本强制门禁
- 已确认 Gold B2F 共享 Cave 专项与故障注入通过，但历史主审计里固定REF-338版57图/134Warp、旧Union单层等断言对REF-344误报。修正ROM0 Cave collision表长度旧13→现21，旧综合检查的剩余错误必须如实列出并按当前登记顺序升级；在此之前不得宣称综合审计全绿。
- 用户实测确认B1F怪力石头可推动；不代替Red/Blue/TEST MAP/ROM0与B2F楼梯Surf/旧档验收。

## REF-343｜标准 Cave 的运行语义必须数据驱动，未开放楼梯不要登记
- `SlowpokeWellB1F` 验证了普通 `TILESET_CAVE + PALETTE_NITE` 可以复用联合洞穴已验收的图块/调色，不需要按山洞名称复制整套引擎。25种 Gold metatile 已被现有洞穴 blockset 覆盖，新增层只需要自己的 `.blk`、尺寸、WATER/UP_WALL 和 Warp 语义。
- 标准 Cave 的方向碰撞必须按 stable-ID 选择 **地图尺寸 + WATER 表 + UP_WALL 表 + 可选 HOP 表**。不要把联合洞穴20×36 cell写死后拿去跑20×18的呆呆兽之井；没有 HOP 的地图必须走安全空分支，不能伪造坐标。
- Warp 触发仍按 Gold collision role：`LADDER/CAVE/PIT` 是踏入即触发，`WARP_CARPET_*` 是方向触发。**可见楼梯不等于已开放 Warp**；本批 B1F `(7,11)` 的 B2F 楼梯故意不登记 source trigger 和 route，所以必须 fail-closed。
- Surf 审计必须允许“同一标准 Cave helper 服务多张地图”，但每张地图仍要冻结独立 Gold WATER 坐标、尺寸、源 `.blk` SHA-256；共享 helper 不能成为跳过逐图 Gold 对照的理由。
- 新 Cave 层验收顺序固定为：地牢 preflight → Gold像素/块映射 → 逐方向碰撞 → Warp触发/落点 → Surf/岸边 → border/palette → 负向故障 → 用户 Red/Blue/TEST+MAP+手机。静态全绿不能替代实机。

## REF-342｜城都地牢不能从联合洞穴硬复制：批量转换前先做 Gold 语义预检
- 已横向核对 Union Cave、Slowpoke Well、Mount Mortar、Ice Path、Whirl Islands、Dark Cave、Dragon's Den、Burned Tower 共8组28张：普通 Cave/NITE 只是其中一类；另有 `PALETTE_DARK`+Flash、ICE/PIT、WATERFALL/WHIRLPOOL、混合 tileset/边框及 DAY 例外。
- Gold `TILESET_DARK_CAVE` 与 `TILESET_CAVE` 共用 `cave_metatiles.bin` / `cave_collision.asm`；工具禁止再按 tileset 名猜文件路径，统一解析 `gfx/tilesets.asm` 的真实 Meta/Coll 别名。
- 批量导入前必须按坐标保留 Warp trigger（LADDER/PIT/CAVE immediate vs carpet directional）、same-tileset 目标 XY 重建、UP_WALL 边语义、HOP 落点、逐地图 border/palette；Warp event 在 FLOOR/HOP 上可能仅是 arrival-only，不能自动生成源触发。
- 新增 `tools/johto_dungeon_batch_preflight.py` 并挂入 `johto_rpp_batch.py` / 主迁移审计；详细清单与施工顺序见 `docs/REF342_JOHTO_DUNGEON_BATCH_HANDOFF.md`。

## 联合洞穴楼梯不是方向地毯：Warp 坐标正确也可能触发时机错误（REF-342）
- Gold `CAVE` 的 `LADDER` 与 `WARP_CARPET_DOWN` 是两种不同事件语义。LADDER 在**走入该格后**由 tile event 立即 Warp；方向地毯则是**站在该格上再按指定方向**才 Warp。
- RPP `CheckWarpsCollision` 使用“当前站立 Warp 坐标 + 碰撞”路径；若不额外拒绝 LADDER，人物落在角落楼梯后只要撞墙就会错误换层。不能因为地图坐标/目标 Warp ID 正确就认为楼梯行为已还原。
- 联合洞穴逐格 Gold 角色：1F `(5,19)/(3,33)`、B1F `(7,19)/(3,33)/(17,31)`、B2F `(5,3)` 是 LADDER；1F `(17,3)/(17,31)` 是 `WARP_CARPET_DOWN`。B1F `(3,3)/(3,11)` 也是方向地毯，但当前遗迹路由关闭，必须 fail-closed。


## 联合洞穴同 Tileset 跨楼层 Warp：不要只核对 Warp 坐标（REF-341）
- `LoadTilesetHeader` 在前后地图 Tileset 相同且当前 Tileset 不在 `DungeonTilesets` 时，会跳过 `LoadDestinationWarpPosition`。因此即使 RuntimeObjects 的目标 Warp ID、注册路由和 Gold 坐标全部正确，人物仍可能把来源地图 `(Y,X)` 原样带进目标楼层。
- 联合洞穴 1F/B1F/B2F 共用 `JOHTO_UNION_CAVE`。旧 REF-340 从 B1F `(17,31)` 进入 B2F 时，正因为没有重建目标坐标，人物落在 B2F `(17,31)` 水池边，而不是 Gold 唯一楼梯 `(5,3)`。
- 处理多层洞穴时必须同时检查：源 Warp ordinal、事件第三字节的目标 Warp ID、目标地图实际 Warp 顺序，以及同 Tileset 时是否进入目标坐标重建路径。不能只检查注册路由表。
- Continue/旧档路径会临时把 `wDestinationWarpID=$ff`，不得为了楼层 Warp 修复而破坏存档原地恢复。

## CLEAN-REF338｜Gold 边框映射、洞穴例外及负向错误 ID
- `RuntimeObjects` 首字节为地图外背景块，错误的 `$05` 会把海岸边界填成树林，即使 `.blk` 字节与 Gold 原版完全一致；对共用原版块集应审核边框像素，不要按单棵树修。
- 特殊图块集不能全局替换编号：`UnionCave1F` 当前 `$21` 是 NPC-243 提供的专用不透明边框，Gold 原版是 `$09`；两者外观不同，但直接换成类似岩壁的图块可能引入碰撞风险。注释已明确此设计差异，保持逻辑不动。
- 烟墨市启用 Center 后原“无任何已开放事件”的旧测试不再适用；故障注入应以当前 `only_gold_center_door_open` 审计合同断言，不要误把命名变化当作运行时故障，更不能删掉负向测试。
- `REF-338` 正式收口使用模式A：第一笔运行时中心＋边框功能，第二笔工具审计＋文档及联合洞穴注释。清理期间不编译/链接 ROM，不修改版本号、不自行 Commit/Push。完整边界见 `docs/CLEAN_REF338_ACCEPTANCE_AND_HANDOFF.md`。

## REF-338 海岸边框错误：正确 `.blk` 也会在图外显示错误树林
- `CherrygroveCity.runtime.blk` 与 Gold 原始 `.blk` 完全一致，但 RuntimeObjects 第一个字节是**独立的图外填充边框**。Gold `data/maps/attributes.asm` 吉花市是海水 `$35`，旧运行时错误设为树林 `$05`，同类错误还在浅葱、Route40/41、湛蓝；卡吉镇应为岩石 `$71`。
- 全量查 57张地图并分 tileset 判断：共享原版 `JOHTO_PILOT` 块集应对齐 Gold border；门房、中心、洞穴与成熟桐树林使用重映射，不可照抄原版数值。动态闪烁需要实机帧级证据，不能从两张截图推断 VRAM 根因。
- 新增 `tools/johto_gold_outdoor_border_audit_339.py` 及故障注入，避免仅校验 Gold `.blk`/Surf 碰撞而遗漏对象边框。

## REF-338｜烟墨市 Gold 宝可梦中心（开发测试阶段）
- 以用户最新正式 HEAD `3345afba3ff541e04a73bbf56c8d688786842910` 的干净 `REF-337.zip` 为基线，保留其全部已验收功能、地图顺序和 Git 状态。
- Gold 烟墨市宝可梦中心门口 `(21,29)` 是原版第5个门，新增为烟墨市运行时第0号来源 Warp；门的 **destination Warp ID=0**，主角落在室内左地毯 `(3,7)`。两格出口 `(3,7)`／`(4,7)` 分别独立登记，均返回烟墨市原门口。
- 室内稳定 ID85、活动槽56，复用 Gold 5×4 中心资产、护士 Yes/No 与治疗动画。活动地图 56→57，已登记 Warp 131→134；其余地图稳定 ID/槽位不重排。修正的 Gold 20B ASSERT 紧邻资源，避免 REF-336 汇编尺寸故障。
- 治疗成功时记实际 ID85，START 对应已存在的 Blackthorn City Fly 第10行，仍要求解锁；**不**新增 Fly 目的地。二楼、PC 存储、黑屏返回、Teleport、周边其它建筑及白银山/石英高原继续关闭。
- 额外独立审计 Gold 第5门/室内地毯回城、目标 Warp ID、精准朝上开门、DOWN-only 两格地毯、治疗和 Fly 解锁；对越界落点/右侧落点/误回别的城镇等做负向故障注入。
- 本轮未编译或链接 ROM，也不执行 Git Commit/Push。用户安装后需分别构建 Red/Blue/TEST 与 MAP，检查 ROM0≥64B、相关 ROMX Bank 余量，并实机验收进门、左右出口、护士治疗和 START；静态审计不代表已实机通过。

## CLEAN-REF337｜新中心清理时必须区分游戏运行数据与历史工具合同
- 用户实际导出的 Git patch 中完整哈希及文件模式 metadata 可与窗口精简补丁不同；用同一干净 HEAD **实际应用**后按文件 SHA-256 比对，才能判断有没有实质差异。本轮3200个文件一致。
- 不能因全局主审计通过，就忽略旧时代独立测试的硬编码。老室内登记工具仍按107条计算，`tools/` 某些测试仍要求48图、浅葱中心封闭；CLEAN-REF337 已恢复新增八家中心24条有序路由检查，锁定总131，并调整旧测试且保留故障注入。
- 根目录和 `tools/` 下均有 `johto_table_assert_preflight.py`；两者之前的缺失 ASSERT 检查范围不同，会导致同一测试因导入路径而有不同结论。本轮统一检查音乐、Town Map Entries、BrowseIndex 三表，避免漏检。
- 实机已通过的修复应保留来源 ordinal≠目标 Warp ID 的区别；编译 MAP／空间与用户旧档测试仍不能用纯静态审计替代。

## REF-337｜Registered Warp 来源序号与目标地图 Warp ID 是两个不同字段
- `wWarpedFromWhichWarp` 是**来源地图**的 Warp event 序号，供 `JohtoRegisteredWarpRoutes` 匹配；不要把它改成目标地图的落点编号。
- Runtime map `db y, x, destination_warp_id, JOHTO_REGISTERED_WARP_SELECTOR` 的第三字节写入 `wDestinationWarpID`，用于目标地图选择实际落点。它必须落在目标地图的 Warp event 范围内，并与 Gold 原版 `destination_warp_number - 1` 对应。
- 反例：Ecruteak City 来源 ordinal 4 正确，但目标 EcruteakPokecenter1F 只有两个 1F Warp，目标 ID 写4会越界并造成黑屏；Mahogany 来源 ordinal 1 正确，但目标 ID 写1会落在右侧地毯。两家 Gold 城镇入口都指向中心第1个 Warp，故 runtime 目标 ID 均为0。
- 新中心审计必须分别核对：①来源地图 RuntimeObjects 中事件的列表序号；②第三字节目标 Warp ID；③注册路由表的来源 ordinal 与目标 stable ID；④目标地图实际 Warp 数量和坐标。仅检查注册路由表“源地图→目标地图”不能发现黑屏或落点偏移。

## DEV-335｜Gold 室内复用要同时移植 tile 像素、BLOCK、collision 和 palette

- 只换 `.blk` 或把 `POKECENTER` 直接复制到 Johto 会产生视觉/碰撞不一致。Gold/NPC-243 的实际行走 tile `$09/$2e` 与 RPP `Pokecenter_Coll` 不同；新 tileset 将三个 tile-ID pair 无损交换（图像、blockset、palette 统一改编号），只复用已有常驻碰撞表，**不占用 ROM0 额外字节**，新运行资产和治疗函数放 ROMX。
- 护士 Yes 治疗点写入不能只查护士对话出现：DEV-334 在治疗动画前由 `SetLastBlackoutMapRegional` 条件登记，用户报告未生效。DEV-335 把 Johto 记录移动到 `AnimateHealingMachine` 完成出口，并避开可能暂时过时的地区标志；条件仍要求共享 `$FC` handle + Center stable ID123。Kanto 原保存字节和 Safari 行为不可动；No、无效 Johto ID、Teleport/战败都不能覆盖恢复记录。
- 旧 DEV-334 审计不能永久强制 Kanto 7×4 模板，新合同应锁 Gold 5×4 与共享 CENTER tileset ID37，并在主审计内执行像素级及全图碰撞等价检查，负向测试故意改坏调用/资源应失败。无实机时不能说 START 修复已被手机验收。

## DEV-334｜共享中心入口不等于复制全部 Kanto 传送功能

- `Cherrygrove City` 的 Gold Center 位于 `(Y3,X29)`，原 `Guide Gent's House` 在 `(Y9,X25)`；两者门口必须各自经过精准朝UP碰撞和RegisteredWarp判定，前者返回STEP_ON `E=2`，不能误给Carpet `E=1`（会不入门）。室内双出口均返回城市中心门，不复用房屋的出口索引0。
- 复用 `maps/Pokecenter.blk` (7×4) + 护士脚本是**RPP/Kanto共用模板**；Gold `CherrygrovePokecenter1F` 本身是5×4，Gold原始blk必须独立留存，不可把模板宣称为Gold原样。未来其它中心先核对Gold门坐标与真实出口，再登记，不能无差别复用入口坐标。
- Kanto `wLastBlackoutMap` 不能写入Johto `$FC` 共享运行地图句柄；用存档区原空闲字节 magic/允许列表保证旧档退回当前地标，且只有当前地图真实是已开放中心且护士Yes治愈后才更新。Teleport/战败返回仍关闭，待安全恢复入口和存档兼容后再开；Johto START并不会传送玩家。
- 严守蓝版旧MAP Bank`$17`只剩29B及ROM0下限64B，新源码的浮动ROMX Section并不能证明会链接成功；本机Red/Blue/TEST MAP才能验收。

## DEV-333｜Town Map移植必须用真实地区状态，不能复制关东地图ID

- Kanto `wLastBlackoutMap` 表示Kanto最近治疗点，不包含城都本地稳定ID。Johto当前没有可验证的Gold医疗恢复/Teleport登记；普通地图START只能快速回到玩家当前Gold地标，Fly START只能在当前位置确为已解锁Fly落点时定位，不能谎称已经移植最近治疗点。
- Johto Fly候选十一项中，`Lake of Rage`目前是唯一可注册的非城镇地点。LEFT/RIGHT特殊轴只能经`.isUnlocked`双门禁进入；UP/DOWN返回城市轴亦必须跳过未开放地点。`wFlyLocationsAxis=2`是Johto特殊轴，非0仍必须加载Johto素材。不可把Kanto特殊洞穴ID、未开放Gold地标或45项浏览列表混成可飞地点。
- Johto野生遭遇尚为`NoMons`；Nest没有可定位到城都的真实分布。保持Kanto-only Nest并锁定审计；未来接入野生资料后再增加新Nest入口。
- Town Map代码Bank `$1C`旧MAP余量16B，Blue REF-326 Bank `$17`余量29B；任何新代码必须通过用户本机Red/Blue/TEST最新MAP确认ROM0≥64B与相关ROMX空间，不能按整个ROM剩余1.01MB推断可以链接。

## DEV-332｜Town Map 三种菜单不能混用地标、到访与栖息地

- **给用户说游戏里的英文地名**：测试定位用 `New Bark Town`、`Ecruteak City`、`Olivine City`、`Blackthorn City`、`Lake of Rage` 等游戏实际文本。中文只是背景解释，不能要求玩家根据汉译去找 ROM 里不存在的中文 UI；更不能误解成要求汉化。
- 城都 Item Town Map 的 **45地标**可浏览、活动世界 **47地图槽**与 Fly 的 **11登记候选**是不同数据。Fly 每一步必须依次检查真实活动稳定 ID、到访位；最终动画结束时重验，避免未开放地图被空降进入。
- Kanto START 最近恢复地、Kanto Fly LEFT/RIGHT 特殊轴与 Kanto-only Pokédex Nest 是既有独立行为。Johto START 回 New Bark、Fly START/SELECT 到首已开放地点、Nest 仍显示 Kanto 都有实际源码证据，暂不是批准的需求变更。
- DEV-332 只增加15项只读源码审计及反向故障注入，未改游戏ASM/ROM；在 `tools/johto_pilot_migration_audit.py` 内挂载后应报告 `town_map_menu_332_*`，独立运行入口为 `python tools/johto_town_map_menu_audit_332.py --project .`。它不模拟 CPU、Bank 切换或玩家按键帧。
- 用户蓝版 REF-326 MAP 摘要只证实用户所报 ROMX `$17` 空间余量从39B变成29B；**不是新的 ROM0 链接 MAP**。DEV-332 工具-only 不动代码容量。

## DEV-331｜仅靠 Town Map 地标字面量审计挡不住运行时指针损坏

- DEV-330 已守住 45 个 Gold 地标名称不超过 30B，但 `LoadJohtoBrowseEntry.copyName` 原来没有运行时长度上限；即使当前常量都有效，后续名称指针/内容被意外破坏也可能跨越共享 `wBuffer`。新实现每次最多复制 29 个字符，把 `@` 写在缓冲区最后合法位置以内；正常短名逐字节相同。
- 注意旧函数通过 `push de` 保留坐标后，`BC` 用来索引 45 行表；新增计数器要用 `push bc`/`pop bc` 保持旧寄存器副作用，再 `pop de` 恢复坐标，否则 Save/Continue 可能有调用时序回归。审计负例不得只校验源码存在任意 `dec b`，还必须约束 `@` 预检查、递减、跳转、最后写入与栈恢复的顺序。
- 本次仅修改 Bank `$35`（RGBDS 输出的十进制 Bank #53）内的运行时函数和等长 ROM0 版本字面量；REF-325 旧 MAP 不是 REF-326 的构建空间证据。产品未选定前，不把 START、Fly 横轴和 Nest 的现有行为当作缺陷直接改。

## DEV-330｜Town Map 的跨 Bank 名称容量和阶段审计不可只验旧指令拼写

- **阶段源指令变更不能靠放宽断言糊弄**：DEV-324 Route44 源码检查还要求 `jr`，而 DEV-328 真正运行分支已经是 `jp`。修复时应核对当前受影响 `.route44SeamY/.route44East/.route44North` 的**标签边界和出口动作**，并以东侧误封、北/南侧误开放负向故障注入验证，而不是删掉检查或让只出现任意一种指令就算通过。搜索局部标签必须按行首锚定；`jr z, .route44East` 的引用文本不能被误判为 `.route44East` 标签定义。
- **历史 Surf 快照也要跟随已批准的扩图**：旧 `test_johto_live_surf_entry_audit_295.py` 把 role-backed WATER 地图名单锁定在 DEV-326 之前，遗漏 DEV-328 已开放且有 16 个 Gold WATER 格的 Route45。保持快照清单与最新活动图一致，同时专门注入 Route45 从 `.eastRoute42` 误回落到 `.legacy` 的故障，验证真实 Surf 分派仍被守住。
- **WRAM30B 不等于有界拷贝**：`LoadJohtoBrowseEntry` 的 E 索引有界（45 项），但 `.copyName` 仍复制到 `@` 才停。当前地标名字最长 17 字节（含 `@`），主审计 `johto_town_map_name_buffer_capacity` 约束名称 30B 内、合法终止、复制目标 `wBuffer` 与循环终止条件。若将来改成动态字符串或跨 Bank 拼接，仅靠字面字符串检查不再足够，必须引入真正运行时长度上限和相应测试，且遵守共享 WRAM 的生命周期。
- **Town Map 产品语义应先定后改**：城都 START 跳若叶镇、Fly 不使用关都左右特殊目的地轴、图鉴 Nest 仍用关都底图是当前真实源码差异；这三点**不能仅凭不同就认定为 Bug**。先记录产品目标与最小设备测试，再单独设计 ROMX 运行修复，避免挤占 ROM0（REF-325 随包红版 MAP 仅余 64B）。

## DEV-329｜纵向门房不能只验 Warp 表：入口阈值和双格门毯换道是独立行为

- **Route46 外部门毯**：Gold `(7,33)/(8,33)` 两格均是 `WARP_CARPET_DOWN`。从上向下进入已有 DOWN 规则，不代表两格间可以左右换道。横向换道必须有成对 BeforeStep（当前格+方向）与 AfterStep（目标格+方向）记录；AfterStep 必须是 `E=3`，而 collision-only 出口只接受 `E=1`。把角色网格整体改为可走会错误放开周围墙格。
- **Route29 南侧门口**：Gold `(27,1)` 是 `DOOR`，从 `(27,2)` 朝 UP 进入。只登记七条 Warp 和 `JohtoPilotIsVerticalGatePairMap314` allowlist，不足以让门真正可走；还必须有 Route29 的 BeforeStep 精确门口阈值与 AfterStep `E=2` STEP_ON 记录。
- **必须检查真实调用链**：`CollisionCheckOnLand` → `JohtoPilotGateDoorApproachAllowed`；`CheckWarpsNoCollisionLoop` → `JohtoPilotGateDoorWarpMatched`；`CheckWarpsCollision` → `JohtoPilotGateCollisionExitAllowed`；`ExtraWarpCheck` → `JohtoPilotGateExteriorCollisionAllowed`；`PlayerStepOutFromDoor` → `JohtoPilotGateArrivalStep`。只检查配置表存在会产生“脚本全绿、设备空气墙”。
- **跳崖完整性**：对有 Gold role-grid 的地图逐个 HOP 格计算合法方向和安全落点；坐标表必须与 Gold 精确相等，且 `JohtoSouthHopLandingGuard` 必须将该地图分派到同一张 HOP 表。静态全量覆盖可以减少用户逐个手测，但不能声称完成设备帧级验证。

## REF-319｜愤怒之湖：连续跳崖与精确 role-grid 分派不能只看图块（2026-11-02）

- **同一视觉 tile 不等于同一碰撞角色**：LakeOfRage 需要按坐标读取 40×36 Gold role grid；地图已经登记 role 数据仍不够，stable ID68 还必须真正进入 `JohtoEastSpatialStep`/精确陆地分派。漏掉地图 ID 时会退回通用 tile passability，表现为局部空气墙、崖边手感不一致或同图不同位置行为矛盾。
- **连续跳崖不是“原地跳”**：Gold 的 `(4,28)`→`(4,30)` 与 `(6,28)`→`(6,30)` 第一次落点本身仍是 `HOP_DOWN`；正确检查是第一次输入后坐标实际向下两格并停在第二层崖边，第二次输入才继续跳。不能仅因落地仍站在跳崖格就把该格改成 FLOOR。
- **高低宽度接缝必须逐格双向验证**：Route43 10 宽接 Lake 20 宽时，预览复制正确不代表物理边界正确。最终只开放 Gold 实际五条通行线 `x=0,8,9,10,11`，每条都要求 Route43→Lake 与 Lake→Route43 均可通过；其它十五条预览边缘必须保持 fail-closed，Surf 也复用相同边界策略。
- **门毯与接缝审计必须模拟连续移动**：ID66 曾因审计把错误的“地毯不可 BeforeStep”写成正确合同，导致出门落毯后不能横移/回踩。后续门房不能只核对 Warp 表，要覆盖“出门落地→横移→离开→反向回踩→正确方向触发 Warp”的状态序列，并用错误注入证明门禁会 FAIL。
- **资料来源纪律**：本项目地图/剧情只使用用户提供的当前源码、Gold 原版和参考分支；缺文件直接向用户索取，不再用网络片段补全，以免版本/资源不完整。

## REF-5.62.317 / DEV-320｜Route43 北侧 ID66 与南侧 ID65 门毯必须分开处理
- DEV-320：Route43 北侧 ID66 `(17/18,31)` 和南侧 ID65 `(9/10,51)` 虽然都是 `WARP_CARPET_DOWN`，但不能用同一个 BeforeStep 规则。北侧精确允许从 y30 向下回踩、两格之间横向换道；南侧不新增 BeforeStep 放行，必须保留 y52 碰撞返回。北侧角色网格继续 fail-closed，不可为图省事把两格全局改为可走。
- AfterStep E=3 只代表横向换道，`CheckWarpsNoCollision` 用它跳过通用 step-on Warp；`CollisionExit` 仍只接受 E=1。审计必须同时检查 BeforeStep hook 在角色网格碰撞前执行、E=3 不会成为出口，以及视觉 tile `$40` 不在通用 step-on Warp ID 列表中。
- 历史误区：仅断言三个 Route43 Warp 角色格是 solid 并不能证明门毯行为正确；必须把 Gold `LAND_TILE` 语义、角色网格 fallback、精确方向覆盖和 AfterStep/CollisionExit 分开核对。反过来，把北侧角色格全局改为 0 也过度放行，不是正确修复。
- REF-5.62.312 / DEV-314：相同 5×4 纵向门房只应增加 stable-ID、方向/坐标/落点配置；不得复制每座门房的 BeforeStep/AfterStep/CollisionExit/Arrival/ClosedEdge 五套 ASM。共享函数通过单一地图 ID allowlist 分派，事件/NPC/Warp 仍独立。
## REF-5.62.310 / DEV-312｜未来 Route43 门房必须复用通用 Gate_Coll，剧情不能并入碰撞

- Gold ID65 `Route43MahoganyGate` 与 ID66 `Route43Gate` 都用 `NorthSouthGate.blk`，5×4，80 个 8×8 格；门口为上方 DOOR/STEP_ON/UP 与下方 WARP_CARPET_DOWN/COLLISION_ONLY/DOWN。
- 二者可复用 ID19 已验收的紧凑 5×4 JOHTO_GATE 运行布局，以及 `JohtoOverworldSouthLandDecision` E=2 → `CheckTilePassable` → `Gate_Coll`；不能误用 ID23/62 横向门毯 helper，也不能使用 Park 专用 mask。
- ID65 只有 Officer + hideout-clear 条件文本；ID66 有 Rocket toll scene/callback/1000 元处理及 event flags。碰撞共享不等于剧情/NPC/文本共享。
- DEV-312 将 legacy Gate_Coll 源级执行器改为 stable-ID agnostic，但调用前必须显式登记 profile；未来新增兼容门房只需补 Gold profile/warp contract，不需再改执行器。候选 ID65/66 仍保持 inactive。
- DEV-311 未更新 REF 号是工具-only 的正确行为；DEV-312 也不改 ROM，REF-310 保持。真正激活 Route43 门房运行代码时再升 REF-311。

## REF-5.62.310 / DEV-311｜三个 legacy Gate_Coll 门房不是三套独立碰撞代码

- ID6 Route31VioletGate、ID19 Route36RuinsOfAlphGate、ID102 Route32RuinsOfAlphGate 不使用 REF-303 的圆朱横向门毯 helper，也不走 South Gold role-grid；但它们都走同一份原生通用路径：`JohtoOverworldSouthLandDecision` 返回 E=2 → `CollisionCheckOnLand` → `CheckForJumpingAndTilePairCollisions` → `CheckTilePassable` → `wTilesetCollisionPtr` 指向的 `Gate_Coll`。不是每张门房复制一套代码。
- DEV-311 在既有 `johto_gatehouse_step_trace_308.py` 增加受限源码执行：对三个 stable ID 真实跑通 E=2 分派和 `CheckTilePassable` 指令循环；目标 tile 来自各自 `.runtime.blk`、`johto_gate.bst`，并按 `GetTileAndCoordsInFrontOfPlayer` 四方向 aCoord 实际采样。Gold 对照步数 ID6=172、ID19=218、ID102=172；故障注入覆盖比较寄存器、错误 South 分派和前向采样偏移。
- **为什么不把这三座改成 South role-grid**：原生 `Gate_Coll` 已经是共用的底层实现；替换它不会消除三份重复 ASM，因为根本不存在三份。迁移还需要每图 role 数据和额外分派，可能增加 ROM 占用，并改变 ID19 顶部 DOOR 与 ID6／102 碰撞型门毯的成熟触发链。没有可证明的空间收益或用户报告的行为缺陷时，保持原后端更安全。
- 本轮仅工具／测试／文档修改，游戏运行 ASM、碰撞表、地图、Warp、NPC、颜色、版本号和 Bank 空间均不改。源级追踪不是 CPU/ROM 仿真：角色碰撞、移动帧、银行切换、碰撞音效、DOOR/Warp 执行、存档及自行车／音乐仍需用户本机验证。
- 全套 527 个 pytest 项在单一进程中两次于约 79% 处达到 180／300 秒工具时限；将 67 个测试文件分为五批、每批启动新 pytest 进程后，全部得到 506 passed、21 skipped、100 子测试通过。慢测试 `test_manifest_generated_from_gold_is_exact` 和 `test_unregistered_fake_route35_headers_are_rejected` 单独执行均快速通过，因此当前证据更指向整套单进程的顺序／状态累积或执行环境问题，**根因尚未定位**；不要把超时伪报为测试失败，也不要删减历史回归测试。

## REF-5.62.310 / DEV-310｜公园门房图块标签正确仍可能因 palette-set 选错而颜色偏差

- 两座公园门房的 PNG 和全部96项 `tilepal` 与 Gold 原图一致，不等于颜色正确：`JOHTO_PARK_GATE` 在 `color/data/map_palette_sets.asm` 取了通用 `INDOOR_GREEN`/`INDOOR_BROWN`，其背景色第0项为(30,28,26)，Gold Gate 室内绿色应为(18,24,9)、棕色应为(26,24,17)。普通 `JOHTO_GATE` 已有专用 `JOHTO_GATE_GOLD_*` 正确颜色。
- **正确修复层级**是替换 park tileset 8B palette-set 的2个引用，不能批量改 Kanto 通用 INDOOR 颜色，也不能为此统一两座公园房间布局或碰撞策略。配色标签、图块像素、真实 RGB 需三层联合审计；偏色不必然是图案错或碰撞错。
- REF-309 新 MAP 证实 Bank `$4E` 由旧143B 增至162B、ROM0 Red/Blue 都69B；这只证明上轮 Bank 节省和新 MAP 安全，不是 REF-310 的链接结果。用户已实测四座门房的通行/公园禁骑；未证明新配色设备结果。详见 `docs/JOHTO_GATEHOUSE_PALETTE_310.md`。

## REF-5.62.309 / DEV-309｜只共用同尺寸初始化，不把特殊门房并入同一碰撞后端

- **实际已共享的基础设施**：普通 ID6／19／102 使用原生 `Gate_Coll`；South 常规门房通过 `JohtoSouthSpatialRoleAhead` 选自己的 Gold role grid；圆朱 ID23／62 的额外入毯修正通过 `JohtoGateHorizontalCarpetInbound303` 共用。重复机制比“十套完全独立程序”少得多。不要为了抽象而改变地图形状、NPC、Warp、闭门策略或公园禁骑车。
- **本轮安全整理**：仅将角色查询函数中 ID11／13／18／23／105 的 5 组重复 `ld b,10` / `ld c,8` 归并到同一 `.gate10x8`；不同 `HL` 指针仍各自加载，公园南 ID104 保留 `8×8`；公园东 ID105 **实际碰撞仍通过独立 mature mask**，只在未作为实际碰撞后端的角色查询分支使用公共尺寸。静态按 RGBDS 指令长度推算 Bank `$4E` 少 19B，需用户本机 RGBDS 和新 MAP 确认。
- **防回归**：`tools/tests/test_johto_gatehouse_carpet_302.py` 新增共享尾段结构与宽度 9 的故障注入，必须使 ASM 源级模拟识别误将墙格当越界；历史版本常量断言同步升级 `REF-309`，保留反向故障注入。全量静态通过不能等同于 Red/Blue 链接、Warp 实机或存档回归。

## REF-5.62.306 / DEV-308｜原始 ASM 分支可以做受限步进，但不能冒充完整 ROM 执行

- DEV-307 的全图比对仅验证数据后端，不会抓到“向下误取向上”、“公园东 x9 地毯误判”等**实际 ASM 指令**错误。DEV-308 以只读 `tools/johto_gatehouse_step_trace_308.py` 对 ID11／13／18／104 的 South `SpatialRoleAhead` 和 ID105 的 Park East 成熟掩码做有限指令执行（1,019 条室内相邻移动），并在现有审计统一报告 `asm_traced_moves`；任何未知操作码／分支应主动报错而非静默跳过。
- South 源级轨迹唯一抽象的调用是 `JohtoSouthMatureDoorFence`：对这四座门房从 ASM 中读取现有 `.closedDoorTargets`，建模其非森林分支。门房 ID6／19／102 仍属 `Gate_Coll` 原生图块路径的数据与结构审计；ID23／62 仍按 REF-303 共享引擎各 172 步。**不得将新 1,019 步包装成“其余八座已完整 ASM 模拟”**。
- Gold 原始地图与公园南北／东西两座的形状保持各自不变；没有修改 `.blk`、角色二进制、图块碰撞、Warp、ROM0、人物或事件。源级仿真不覆盖真实调用栈、ROMX Bank、物理角色与移动帧、出门 Warp、存档或 Red／Blue 构建；需用户本机继续验收。

## REF-5.62.306 / DEV-307｜不要把“门房机制推广”误解成十张地图/房型统一

- Gold 原版已有不同形状的门房：普通东西向 / 南北向，国家公园南门（8×8）和东门（10×8）尤其不同；**共享应限定为行为或审计，不应改相貌、.blk、Warp 方向或贴图**。
- 城都活动门房存在三种有效碰撞数据后端：`Gate_Coll`（目标 16×16 格左下 8×8 探测 tile）、South Gold role grid（0 可走）和公园东独立成熟 blocked mask。曾有旧 Gold 转换数据将公园东 `(1,5)` 等合法地面封死；不可把旧 roles.bin 强行替换成熟掩码。
- 单检 32 个登记地毯可能漏掉室内过道被封住或隔墙穿越。`johto_gatehouse_behavior_audit.py` 从 DEV-307 起对其余八座做全地图 624 格 + 1,581 室内相邻目标的 Gold 数据对照；故障注入须验证非地毯地面和特殊门房墙壁。**数据级审计不等同于 ASM 路径逐步模拟**，后续实际控制流与 Warp 实机还需分别检查。
- ID23/62 仍由 REF-303 源级 ASM 模拟每图 172 步；现阶段不要再额外接入人物/剧情、改变骑车许可或在 ROM0 添加指令。Gold 原始图块和已有专用屏障保持不动。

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

## FIX-302｜门房 Warp 合同通过，不代表普通地面能进入门毯

- **失误模式**：只验证 Gold 地毯坐标、Warp 表、方向守卫和双向连接，甚至只模拟“站在上／下地毯后换道”，没有验证普通地面一步进入门毯。成熟碰撞掩码可能把登记地毯标为阻挡；如果例外只检查玩家当前位置是否已经在地毯，就会漏掉从 Y3 向 DOWN、Y6 向 UP 或室内侧方进入地毯的合法移动。
- **正确判定**：门毯通行例外必须按**下一步目标格**判断，而不是只看当前位置。只允许当前地图 ID、登记地毯坐标、相邻来源位置和移动方向全部匹配的动作；所有其它目标格继续走原成熟角色／阻挡掩码。Warp 的触发方向仍由独立出口守卫控制，不能因为允许踏入门毯而放宽外向碰撞。
- **强制覆盖**：所有活动门房必须登记碰撞策略，并逐一覆盖 Gate_Coll 实际探测图块、Gold role grid、专用成熟掩码例外；横向门房至少模拟上方普通地面进入、下方普通地面进入、左右侧向进入、上下门毯换道、从门毯返回普通地面及墙格阻挡。步行／自行车共用移动入口时还须确认没有分叉。
- **本轮实例**：ID62 圆朱东门房在 FIX-301 只放开地毯上下换道，漏掉从普通地面进入；ID23 圆朱西门房也有相同的上下入毯缺口。FIX-302 只在这两座门房开放精确的目标格例外，不修改角色掩码或其它八座门房策略。
- **防回归入口**：`tools/johto_gatehouse_behavior_audit.py` 对 ID23／62 的实际 ASM 分支做有限指令模拟，每座枚举 172 条地图内相邻移动；`tools/johto_east_runtime_gate_300.py` 与 `tools/tests/test_johto_gatehouse_carpet_302.py` 必须通过上方、下方、侧方入口的负向故障注入。新门房未登记策略、合法入毯遗漏或非门毯墙格被放宽时必须 FAIL。
- **边界**：源码模拟与静态审计不等于 RGBDS 编译／链接、最新 MAP 容量或手机验收。用户本机仍需重新编译 Red／Blue／TEST，并按交接文档完成两座受影响门房实测。

### FIX-301 历史缺口（已由 FIX-302 纠正）

## FIX-301｜门房 Warp 合同通过，不代表地毯之间可移动

- **失误模式**：只检查 Gold 地毯坐标、Warp 表、方向守卫和双向连接，没有模拟玩家站在地毯上按垂直／横向方向移动。成熟碰撞掩码可能把地毯本身标成阻挡；如果运行时没有与地图 ID、地毯坐标和方向严格绑定的换道例外，玩家就会卡在上下两格门毯之间，即使所有 Warp 静态检查都 PASS。
- **强制检查**：每座已激活门房都必须登记自己的碰撞策略，并逐个地毯格验证真实执行路径：legacy `Gate_Coll` 探测图块、Gold role grid、或专用 mature-mask helper。对于上下双格横向门房，必须模拟 X=0/9 的 Y=4 DOWN→Y=5 与 Y=5 UP→Y=4；同时验证从内部其他行进入地毯仍被正确阻挡、向外只触发匹配方向 Warp。步行与自行车共用同一移动判定时也要确认分派未分叉。
- **本轮实例**：MAP-300 的 ID62 East Gate 使用成熟阻挡掩码，但漏接上下地毯换道例外；ID23 West Gate 已有专用处理。修复仅开放 ID62 的四种精确换道，不放宽其他墙格或 Warp 方向。
- **防回归入口**：`tools/johto_gatehouse_behavior_audit.py` 的 `active_gatehouse_carpet_walkability` 必须覆盖所有活动门房；新增稳定 ID 时如果未登记碰撞策略必须 FAIL。MAP-300 专项门禁还要对 ID62 的四种移动及错误方向做负向故障注入。静态通过不等于 ROM 链接或手机实测。

- **已确认 Git 基线**：分支 `常规功能备份`，干净 HEAD `c7acd823340b298637acec9042f5524cec1e014e`，基线游戏版本 `FIX-5.62.298`。本轮累计差异同时包含游戏运行代码/地图资源与独立工具、测试和维护文档，因此按项目要求使用**模式 A 双提交**。
- **用户实机反馈**：用户已从浅葱方向实际走过新增水路，未发现明显通行问题；Surf 可正常下水/上岸，音乐正确，湛蓝 Fly 能解锁，普通 Town Map 能看到新增区域。该反馈可作为本轮主水路与地图菜单的正向设备观察，但不扩大为 Red/Blue 两版全部边界、所有旧存档或所有封闭入口都逐项验证。
- **功能提交范围**：活动地图 32→35，新增稳定 ID 27–29 的 Route40、Route41、Cianwood City 室外；接通浅葱 WEST↔Route40 EAST、Route40 SOUTH↔Route41 NORTH、Route41 WEST↔湛蓝 EAST；三图采用 Gold 原始 `.blk` 与成熟参考碰撞/水域角色，新增 WATER 466/1699/519 格；接入 Surf、湛蓝 Fly、Town Map/地点名、GSC 音乐和湛蓝屋顶。Route41 漩涡岛洞口/Whirlpool、湛蓝室内及未审计剧情继续 fail-closed。
- **Bank 与 MAP**：新增西海运行层单独放在 ROMX Bank `$52`，避免继续挤 ROM0。用户提供的 `.299` Red/Blue MAP 均标记 `MAP-5.62.299 / TEST-231`；两版 ROM0 都剩 **64 B**，Bank `$4E` 剩 **74 B**，Bank `$51` 剩 **11,578 B**，Bank `$52` 剩 **8,695 B**。因此达到项目 ROM0 `>=64 B` 下限，但 ROM0 仍无额外余量，后续继续优先使用 ROMX。
- **工具提交范围**：把活动地图/水图/连接/Field Moves/Surf/Fly/地点名等累计合同升级到 35 图；新增 `tools/johto_west_sea_runtime_gate_299.py`，锁定 Gold/成熟资源、三组互逆连接、Surf 边界、封闭入口和 Bank `$52`；升级历史阶段测试，使其继续保护原能力而不把旧的 32 图状态误当永久常量。开发者审计仍不挂入用户 Makefile/RGBDS 构建链。
- **清理前复核**：`.299` 专项门禁 68 项 `PASS_STATIC_ONLY`，3 项负向故障注入通过；Surf 门禁 35 张活动图 / 17 张含 WATER 图通过；Field Moves 为 35 图 / 4240 WATER / 9 Cut / 165 HOP 通过；ASM 局部符号 2091 文件通过；Gold 综合迁移审计 `934/934 PASS_STATIC_ONLY`；完整 Python 回归 `469 passed, 18 skipped, 82 subtests passed, 0 failed`。
- **三件套/双提交顺序**：①当前已应用 `.299` 开发候选→最终清理状态；②最终清理状态→仅保留第一笔游戏功能的工具/审计反向隔离；③`c7acd823...`→最终完整清理状态。①与③互斥；先应用②提交功能，再 `git apply -R` ②恢复工具/文档并提交第二笔。Git Commit/Push 仍由用户自行执行。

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

## FIX-5.62.295｜圆朱市Gold水格注册却无法完整冲浪（重复漏接运行入口）

- 症状：用户实机报告 `.294` 圆朱市“冲浪下不了”，其它位置暂未见明显问题；尚不能将其表述为已实机修复。
- 根因：`JohtoSouthSpatialRoleAhead` 能读取圆朱市20格Gold水域，`IsSurfTile` / Surfboard 道具入口借 `JohtoVioletWaterAhead` 已经访问通用探针；**`JohtoOverworldSurfDecision` 的 `JOHTO_PILOT` 地图分派却没有圆朱市ID**，冲浪后的逐步移动／上岸走进旧关都 `$14` 图块处理，既不能保证水上移动也不能保证正确登陆。
- 旧 `johto_field_move_coverage_audit.py` 和 `johto_surf_coverage_audit.py` 只因地图角色数组中有20个值2、水探针函数名称存在，就将圆朱市标记为已注册，没检查分派控制流是否真的可达，属于曾在35号路栏杆犯过的同类审计漏洞。
- 修复：只在 ROMX Bank `$48` 的 Surf 运行分派中增加圆朱市ID，跳入原本已验收的 `.southModern` Gold水／成熟岸边探针；不扩大公用 tilecoll，不改Gold数据，不改ROM0，`TEST-231`不变。
- 强制门禁：以后所有活动 `JOHTO_PILOT`、有Gold水格且使用共享空间角色表的地图，必须同时证明 A键和道具入口→共享Gold水探针、水中步进→`JohtoOverworldSurfDecision`的正确ID分支、水→安全陆地→`JohtoSouthGoldShoreProbe`；新增地图缺入口、丢`jp z, .southModern`、丢上岸分支，综合Gold审计须FAIL，含负向故障注入。静态通过不代表ROM链接/手机确认。

## MAP-5.62.294｜再次证明：主审计全绿不代表全部活动地图场地技能已接入

- 第一次 .294 候选主审计803/803，但完整 Gold 环境测试发现旧 Surf 审计固定26图，新圆朱市20格 WATER 和37号路6处、圆朱6条方向性跳台没有进入全量场地技能门禁；若只用环境不足的57跳过结果，会延迟发现。
- 已对照 Gold 与成熟 NPC 分支补全两张地图的坐标／方向跳台、两格跳跃落点保护、圆朱市数值角色2的 Surf 识别。Gold 物理阻挡与成熟阻挡掩码继续分别保存，不用只按图形猜可行走格。
- 修改跳台分派后，旧 Route29/30/31/32/Violet 到执行器的 `jr` 可能超出 +/-128B，改为 `jp` 并保留旧地图测试；不能只靠“ASM局部标签存在”认定可链接。
- 将**所有活动地图的 Gold WATER/CUT/HOP 总覆盖审计**纳入综合Gold审计，缺少新增地图跳台或水域必须失败；新增专项负向测试也检测错误跳台分派、错误角色水域。全绿仍须用户 RGBDS 链接、新 MAP ROM0>=64B 和手机回归。

## MAP-5.62.294｜新增道路防回归：不能只登记地图、必须验证真实调用

- 在已检验的 MAP-293 Gold 资源基础上，接入 Route37 与 EcruteakCity 运行 Header、双向 NORTH/SOUTH 邻图镜像、稳定 ID/28 活动槽、ROMX $51 同 Bank 脚本、陆地空间角色、边界分派、音乐／Town Map／地点名。保留 Route38 和圆朱西门房为尚未开放的来源候选。
- 新增 `tools/johto_corridor_runtime_gate_294.py` 并挂入综合审计，针对连接源偏移、显示宽度、碰撞实际分派、同 Bank 脚本和封闭入口设负向检查，不以资料来源检查替代真实运行层验证。
- 项目版本 `MAP-5.62.294`、`TEST-231`。此处为待链接与设备确认的运行候选；缺少用户最新 MAP，不证明 ROM0 剩余 ≥64B 或新 Bank 实际可以链接，也不声称手机验收。

## MAP-5.62.293｜避免先激活地图再补检查的重复失误（游戏版本仍 FIX-5.62.290）

- 源字节与旧NPC成熟碰撞不同：圆朱市2格、38号路4格；不许覆盖旧成熟差异或在未经审核的运行代码里直接使用候选Gold掩码。
- 圆朱西门房Gold地图实际复用EastWestGate.blk，且原NPC旧分支记录Route38门房入口不在地图真正外边界，必须从真实ExtraWarpCheck连接内部门毯方向判断；否则会复现只能出去不能回来。
- 新增地图先过独立source-gate和Gold/NPC核验，再接Bank/Script/碰撞/边界/Warp/Fly/音乐/颜色/可视接缝的运行时审计；仅原图、注册、文件存在都不能作为运行通过的证据。详情见`docs/JOHTO_NEXT_CORRIDOR_293_SOURCE_GATE.md`。

## FIX-5.62.290｜CLEAN 收口复盘：282→290 的实际失误与强制准入（2026-10-31）

> 本章是后续接手者必须阅读的**失败案例与拦截规则**，不是一次性修补坐标表。用户已确认 `.290` 的 Route35→Route36 右上残树消失、当前所走通路未再发现异常；这不代表所有26张地图、所有音乐/场地技能均在设备上逐项验收。最近确认的 Git HEAD 是 `.282` 的 `2b171bcdcfa8a08570d19af136f9ee6d02f5cb0b`，当前 `.290` 仍是未提交工作区；本章不得虚构中间提交或最新MAP。

### 为什么曾经“几百项全绿”，设备却发现黑屏、空气墙、缺图

| 故障/修复范围 | 真正漏检的系统 | 以后必须强制拦截的条件 |
| --- | --- | --- |
| `.283→.284` 满金北门房Warp错落点、35号路南缘树墙 | 使用源Warp号代替目标0-based槽、只校验对象存在、未绘制未开放邻图 | 对每条双向Warp核源/目标/目的槽/抵达步进；显示边框与可通行通道独立审计，故意错槽必须失败 |
| `.284→.285` 35号路左侧栏杆可横穿 | 只往门槛黑名单加 `(3,5)`，没有检查碰撞总入口是否调用新地图分派 | 从ROM0→ROMX→地图特例真实执行路径验证；新增ID17/18入组且ID16不误入，故意删分派必须失败 |
| `.286→.287` 自然公园门房一进就死机 | 新地图Header在Bank `$50`，脚本却指向Bank `$4C` | 所有活动Header、Script、Object与实际切Bank调用逐项核银行；故意跨Bank必须失败 |
| `.287→.288` 门房返程黑区、骑车越界、东门房空气墙、Park草不遮脚 | 只注册地图和Warp，未注册真实图外边界防护、成熟阻挡掩码/OAM特殊草 | 各方向图外移动必须阻断或进入合法Warp；步行与骑车共规则；NPC成熟掩码和Park四个长草tile `$3A/$3B/$4A/$4B` 的OAM遮挡均强制检查 |
| `.288→.289` 36号路南/东两侧不通 | 活动地图已在表内，但双向Header、合法边界白名单、同Bank邻图镜像不同步 | 从所有真实连接登记推导双向Header/方向/唯一合法穿越列行；邻图指针不得跨Bank直接读取；北侧Route37继续封闭 |
| `.289→.290` 35北→36右上角残留树林 | 仅复制10列物理重叠，屏幕右侧仍需要3列预览；旧`.223`成熟经验未完整移植 | Route35北向预览为3×13而**实际放行仍只x17**；检查 Gold源行、目标列、WRAM容量16列；故意改回10/12或过宽14必须失败 |

### 不再按单个地点补丁凑绿灯：新地图统一准入清单

1. **来源**：必须有完整Gold/NPC参考源，缺少必需文件立刻向用户索取，不使用屏幕预览推断完整地图。
2. **注册与执行**：活动ID、Header、bank、脚本、对象、图块指针、ROM0→ROMX碰撞与Warp分派、音乐来源、骑车许可、场地技能、地名/Fly各自存在并且实际可达；不是“文件存在”即通过。
3. **门房/边界**：正反向每条Warp的目标0-based槽、抵达自动步进、两格地毯横移、出门方向、室内成熟掩码、未开放区域精确封闭和邻图预览严格分开验；步行和骑车都应检查。
4. **连接**：从 `data/johto_pilot_source_resources.asm` 的真实有向连接表枚举全部活动连接；新增连接未进入独立显示合同就 **FAIL**。每个方向核Gold源行/列偏移、同Bank指针、目标WRAM条带长度和容量、可走/可见范围分离，不能全局机械加3列。
5. **专项与负例**：`tools/johto_active_seam_coverage_gate_291.py`（含`.292`东西方向增强）覆盖20条有向连接及7处宽高差高风险接缝；旧Route30南、Route32北残留错误已做失败注入。任何新增N/S窄接宽、E/W矮接高且未登记审查合同，或缺任一方向，必须拒绝交付；静态检查仍不能直接模拟VRAM画面。
6. **发布边界**：Gold完整审计/所有Python测试/ASM标签、映射表断言与补丁基线回放全部通过才可交开发补丁；必须取得用户本机Red/Blue MAP并核ROM0≥64B、相关ROMX容量，以及手机进出/往返/骑车/滚屏/角落实测后才记录对应设备验收。禁提交 `.2bpp`、ROM、MAP产物；不代用户Git Commit/Push。

### 清理时识别的静态测试假阳性（必须避免复发）

- 用户工作区里Route34北边界已把尾部 `jr .closed` 修成有效的 `jp .closed`，而旧 `johto_route34_goldenrod_audit_278.py` 正则把这个分支**强制写死为 `jr`**。因此用户真实源码初跑时Gold总审计为 **703/704通过、1项误报**，连带多项继承的测试失败；错误在审计器，不是用户的 `jp`。
- 清理时令正则只对这个终止分支接受 `(?:jr|jp)`，保留原有四列数字、方向与目的标签核验；新增正向变体用例，并保留故意缩窄4列的负向用例。禁止为追求绿灯把碰撞审计直接删除。

### 本轮清理的工作区差异注意

用户 `FIX-5.62.290.patch` 已经同时含 `TOOL-291` 和 `TOOL-292` 的强制审计。与窗口旧 `.290 + 291 + 292` 候选相比仅有3个ASM文件14处 `jr→jp`，全部属于用户工作区，必须原样保留；不可从旧候选回退短跳转。正式游戏版本仍是 `FIX-5.62.290`，测试版本 `TEST-231`。本次清理只更新记录、项目要求与交接，不重写游戏运行代码。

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

## FIX-5.62.288｜仅注册地图/碰撞角色仍会跑进黑区

- `.286/.287` Park三个地图没有加入 `JohtoPilotIsClosedOutdoorEdge`：可被角色规则放行后尝试越过MAP_BORDER，骑车同样触发。边界归属与门毯传送必须分别判定；只有注册Portal的向外碰撞能Warp。
- Park东门房Gold原角色→实际行走阻挡未恢复NPC成熟掩码，出现x1/y5等空气墙；直接复用错误role表会继续失败。
- Park LONG_GRASS是`$3A/$3B/$4A/$4B`四个tile，不能只使用`wGrassTile`单个常规草标记。

## FIX-5.62.287｜公园脚本Bank必须与地图Header同Bank

地图Header（Bank `$50`）指向 Bank `$4C` 的脚本在静态源审计时可“看上去正确”，实际 `RunMapScript` 在当前地图Bank直接 `jp hl`，因此跳入错误内容死机；所有新地图必须强制审计脚本与Header同Bank。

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

## FIX-5.62.282｜CLEAN｜已验收反馈及今后门房防漏检

- 以用户手机结论为准：.281 的34号路北门房两格合法Warp地毯横移/骑车误挡已解决；.282 的续播漏洞在**骑行且关闭 Bike Song**时出现并已由用户确认解决；普通步行原本正常，后续报告不得泛化成步行音乐重启。
- 门房审核必须同时检查：来源地图选曲、Warp 调用是否强制重开同曲、`CompareMapMusicBankWithCurrentBank` 返回 Carry、安全地毯 Warp 与封锁表不能重叠、两格横向骑行许可、合法向下进门、黑边/邻图预览、未开放边界。工具审计要有故障注入，真实音轨进度仍需设备验证。
- 2026-10-31 用户提供的 .282 Red/Blue MAP 显示 ROM0 各余84B；未来新增游戏 ROM0 内容后必须重新按新MAP确认余量≥64B。下一批从 Goldenrod 北门房/Route35 开始，不擅自提前开放。

## FIX-5.62.282｜城都五门房音乐继承与骑行不重播防回归

- `MUS-259` 已检查5座门房的有效来源及骑行，但仅核对比较指令的存在，无法发现桔梗市来源落入桐树林南门房分支；现新增实际分支流向的正反向检查。
- `home/audio.asm` 的空 `CompareMapMusicBankWithCurrentBank` 曾泄漏 Bike Song Off 时 `cp $2` 的 Carry，导致相同歌曲仍重新请求；此函数必须无条件清除 Carry，且保留 `wLastMusicSoundID` 同曲直接返回的缓存。
- 每新增一座活动门房，必须登记两侧源 ID 并经 `johto_gate_music_bike_audit.py` 逐一检查 RBY/GSC 最终选择、普通 Warp 不强制重播、Bike Song Off Carry 及骑车许可；不能只对照素材和歌号。
- 本版本仍需用户本机新 ROM/MAP 和播放进度实测，不能把离线审计记为音频设备验收。

## FIX-5.62.281｜34号路门房地毯横向通行与骑行回归

修复两格已注册 Warp 误列入未开放门槛黑名单；增加活动南线Warp与封锁坐标不相交的自动审计。待新Red/Blue ROM、MAP和手机左右横穿／骑行／出入门房验收。

## FIX-5.62.280｜合并工作区的全项目静态复核及正式版本校正（开发候选）

- **版本实际生效**：`data/game_version.asm` 普通版从 `FIX-5.62.276` 修正为 `FIX-5.62.280`，覆盖已经累积的 `.278` 工具及 `.279` 游戏修复；测试 ROM 专用 `TEST-231` 不变。字符串字节长度不变、无新 ROM0 指令，不以旧 MAP 宣称新构建验收。
- **完整开发候选**：以 `.276` 用户实际 Worktree ＋ `.278` ＋ `.279` 已交付内容逐层合并；森林成熟碰撞/Cut/Surf/昼夜配色、跳崖输入清理、桧皮镇西侧补图、34号路四列通行及满金市北部预览均保持原状。
- **飞行解锁防回归**：新增 `tools/johto_fly_visit_audit_280.py` 并接入原城都迁移总审计；交叉核对11个稳定飞行目的地的独立事件、实际地图注册、已访问事件位、飞行切换二次检查和 Gold 原始安全落点。当前五座活动城镇对应真实可走落点；另六座仍预留，不因为地名可浏览而自动解锁。加入错误注入和实际版本/项目标题一致性测试。
- **复核范围**：按 Gold 原图执行全部活动地图的 Surf/Cut/跳崖、南线空间水格、森林成熟模块和昼夜图色、门房音乐/骑车、地点名牌及 Town Map、Route34/Goldenrod 边界、原始编译前符号和三条表长 ASSERT。此处均为**离线审计**，不是模拟器执行或设备验证；未开放室内/Route35 不擅自解锁。
- **交付边界**：开发阶段只给两份互斥 `.patch`，增量以用户本轮上传的 `.276` **实际未提交 Worktree** 为前置，已累计包含 `.278`、`.279` 和本轮 `.280`（无需另外打旧补丁）；累计全量以导出记录确认且通过历史补丁逆推的 `b4148ccb783bdf734d621d0b8e8419f24ffe72da` 为前置。不得叠加；无 ROM 编译、链接、新 MAP 或 Git Commit/Push。ROM0 的 `.276` MAP 只作旧证据，本地正式新构建必须确认不少于64B。

## FIX-279｜有原版资源、静态连通不代表地图边缘正确显示／通行

- `Route34.runtime.blk` 与 Gold 逐字节相同仍可能缺树：地图**Object border** 写错 `$00`（原版 `$05`）会让屏外树墙空白，必须把对象边界块与 Gold map attributes 纳入审计。
- `BFS` 证明地图内路径存在，不等于真实过图通道开放：Route34→Goldenrod 旧边界仅放行2列，成熟版是相邻4列，双侧必须同步对照成熟分支及角色网格。
- 城市北端尚未开放 Route35，仍需三行 Gold 底部渲染**缓冲图**，边框修复必须走 `LoadTileBlockMap` 后置钩子，不可把预览图块当成新可走地图/连接；严禁为了新增补图再挤 ROM0 第二个远调用。
- 当前用户实机图片比 TOOL-278 的静态通过优先级更高；修好源码并补负例仍需用户 ROM/手机再次验收。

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

## FIX-275｜不要用 Gold 角色网格代替成熟森林运行状态机

- 旧NPC分支的地图与当前稳定ID相同，`JohtoIlexForestCanStepAhead`＋216字节掩码可以移植；但当前旧 Gold role table 的 0/1/2 只是地图数据证明，不能替代成熟碰撞引擎。
- `cp $2d / ret nz` 对原始 `$0f` 保留Carry=1，导致“未砍树”误判为清除状态；负向返回必须显式 `and a` 清除Carry。
- Surf 水格判断不等于能上岸；森林 `.tilecoll` 只有 `$ff`，安全岸线要复用森林真实陆地碰撞的 Carry 语义。若只开水格，不开放合法陆地，玩家会被困水面。
- 桧皮镇西侧房屋缺图属于地图外围3区块缓冲区，不是门房室内PNG。旧 GATE-202 直接提供 `PatchJohtoAzaleaWestGateBorder` 两个室外补图块，必须在 `LoadTileBlockMap` 完成之后调用。
- 不准将 `.2bpp` 生成物纳入补丁；无新 MAP 不能宣称ROM0≥64B。多批回归必须以成熟运行代码、用户已验收画面作为行为基线，而不只是转换脚本输出。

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

## FIX-272｜Home Copy Data 没有变坏，ROM0 总预算才是问题

- `.269` 两次新增 `callba` 挤爆 ROM0，`.270` 减12B后链接成功但随包 MAP 只余26B；`.271` 又把森林跳崖 B 键保护加回ROM0，用户再度报告 `Home Copy Data` 无法放置。以后不能只算某次修复的净增量。
- `.272` 保留全部通用ROM0关键例程，把城都私有的陆地碰撞分派合并为25B网关（旧124B），Bank `$4F` 嵌套调用原有 `HandleLedges` 和精确地形函数。所有外部返回只以 E=0/1/2 判断（BankSwitch 会改A）；先拦精灵与开放边缘，再走地区分派，最后保留关都回退。
- `tools/johto_land_rom0_preflight_272.py` 只是源码尺寸与ABI门禁；真正的可链接性、连续ROM0空间和安全余量必须以用户本机**新** MAP 为准。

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

## CLEAN-267｜切勿把图形中间文件当作缺失源码、或回退用户 JP

- 前版累计补丁多带了本地生成的 `gfx/tilesets/johto_modern.2bpp`，但实际用户工作区导出仅有 PNG，这是正确的：`Makefile` 会从 PNG 自动产出 `.2bpp`，而 `.gitignore` 忽略生成文件。收口必须以 Git 可追踪源资源为准，不用 `git add -f` 强行提交编译中间物。
- 正式清理还修正旧 `johto_route33_266_audit.py` 的过度依赖：旧审计直接读取被忽略的 `.2bpp`，干净 Git 检出后会 FAIL。现改为读取 PNG 源，经已有 `strict_2bpp` 仅在内存中转换后与 Gold 源作比较，配套测试改为复制 PNG 并注入 PNG 图像改动。运行时 ASM、Makefile 和资源内容均不变。
- 用户工作区有针对 `home/overworld.asm` 的 `jp nz,.noCollision` 长跳修复；以前窗口的旧 `jr` 作为清理源会造成编译范围回归。对有 `JR` 距离限制的情况须依据实际源码与用户构建反馈审查，避免凭静态符号预检就称能够链接。
- 用户反馈进出洞、Route33 显示、骑车、Fly 正常；后续未说明完整的“出去的时候……”仍需确认。不得把静态 PASS 冒充其它地图、地下层、与桧皮镇连接已验收。

## FIX-5.62.267｜33号道路图块集加载溢出修复（开发候选）

- 症状：联合洞窟南出口进入 Route33 后整屏花屏；并非 Gold 33号路 `.blk`、PNG 或落点写反。
- 根因：`engine/overworld/tileset_header.asm` 原先以8位移位/加法拼出 `tileset * 12`，`JOHTO_MODERN=32` 时中间进位丢失，实际 `$0080` 而非 `$0180`；读取到错误的 ROM Bank/图块指针。`color/loadpalettes.asm` 又以8位 `sla e`×3 求 `tileset * 8`，ID32 时 `$0000` 而非 `$0100`。**旧回归检查没有把新 Tileset ID 32 送过这两段运行时地址计算。**
- 修复：仅将两处索引改用16位 HL 算术，保留 `.266` 地图资源、Gold碰撞、双向 Warp 和 `.265` 朝向。无新 Bank、新 SRAM、无大范围图形替换。
- 防回归：新增 `tools/tileset_index_preflight_267.py`、`tools/tests/test_tileset_index_267.py`，检查 ID 0–32 及故障注入；注意该检查不模拟 ROM VRAM，不能代替手机验收。
- 交付：增量严格从 `.266` 实际开发候选生成，累计全量从 `.266` 原来声明的干净 HEAD `438046a6ae6a709b656b8f712eeeecefc6259dda` 生成，两份互斥；不编译 ROM、不提交 Git、不更新 `TEST-231`。须由用户本机编译并检查新 MAP／南北口和 Route33 显示。

## FIX-265：不能把 Warp 出口朝向误当作进入后的朝向

- `.264` 为了让 `WARP_CARPET_DOWN` 的出口“面向内部”，在到达 `.caveFacing` 中强写 DOWN；但北侧进入是 Route32 朝 UP，且洞内 Gold `(17,2)` 为 FLOOR、`(17,4)` 为 WALL。普通引擎已经保有按键方向，进入洞穴应不额外改朝向。
- `PlayerStepOutFromDoor` 的洞内 E=0 不模拟步进；出洞的 DOWN 仅由 `ExtraWarpCheck`＋最终碰撞 guard 在玩家主动朝南碰撞时判断。避免让静态测试硬编码错误的 DOWN 覆盖。
- 待用户本机正式 ROM/TEST ROM、最新 MAP 及手机走出／再次进入、存读档验证；静态审计不等于实机验收。

## FIX-264｜静态全绿但 Union Cave 1F 始终出不了：漏了 ExtraWarpCheck 的前置 Warp 资格

- `.263` 将 Gold `UnionCave1F (17,3)` 的最终 `JohtoPilotGateCollisionExitAllowed` 改成 DOWN，却未给更早运行的 `JohtoPilotGateExteriorCollisionAllowed` 登记该洞穴。玩家碰撞墙面时 `ExtraWarpCheck` 询问前置函数返回0，退回旧 `IsPlayerFacingEdgeOfMap`；洞穴入口在图内，不是地图边缘，所以 Carry=0，根本不会调用最后的 Warp 匹配。
- 旧 NPC 分支的门房踩坑文档已明确记载过类似“非地图边界入口未接入 ExtraWarpCheck”问题，这次没有沿完整调用链检查，重复了同类错误。
- 还有更上游的门槛：`EnterMap` 原只为 HOUSE/GATE 调用 `IsPlayerStandingOnWarp`；CAVE 到达格本身是 Warp，必须重建 `wd736 bit2` 才可能进入 collision path。
- 此外，新增前置资格后必须同步隔离 `CheckWarpsNoCollision` 的 fallback；否则洞穴 `WARP_CARPET_DOWN` 会在无碰撞踩格时被立即触发。只从碰撞路径回程，仍保留 warp 标志 bit2。
- 正确修复不是改第三遍 `PLAYER_DIR_UP/DOWN`：在 ROMX 前置函数按洞穴 ID 转发到同一个最终 guard，保留 `(17,3,DOWN)` 唯一放行、`(17,4)` 阻挡、未开放楼梯/南洞口继续关闭。
- `johto_union_cave_portal_audit.py` 必须解释执行 ROMX 两个关联谓词，并静态验证 ROM0 前置 Carry 与碰撞调用链；测试须在故意删除前置地图登记、断开调用、颠倒 Carry 跳转时 FAIL。ROM 编译与设备验收仍由用户完成。

## FIX-263｜联合洞穴 WARP_CARPET_DOWN 不等于 DOOR（Gold／旧 NPC 参考）

- **用户实测故障**：新 `.260`～`.262` 洞口虽然静态 Warp 表互通，但进洞后角色朝墙，不能回 Route32，且洞内不能骑车。不能把地图“有 Warp”视为双向可用。
- **来源核实**：Gold UnionCave1F `(17,3)` 是 `WARP_CARPET_DOWN`，下面 `(17,4)` 是 `WALL`；旧 NPC-5.62.243 已实现“进入洞内保持原 Warp 格、朝下撞墙才出洞；只有出洞至 Route32 `(6,79)` 需要自动往南一步”。
- **根因**：新代码把洞内 carpet 当 DOOR 设置 `D_DOWN` 自动步，把回程碰撞方向反设为 `PLAYER_DIR_UP`，还错误允许从 `(17,4)` 朝上进入 Warp。修法是删掉洞内 STEP_ON／DOOR 例外，只保留精确站位+朝下碰壁的 COLLISION_ONLY 出口；别修改已经验收的横向／竖向门房。
- **骑车**：旧分支 `BikeRidingTilesets` 显式包含 `JOHTO_UNION_CAVE`，新 Tileset 注册时遗漏了这项；只有洞穴专属 Tileset 恢复骑车，不靠名字含 CAVE/GATE 全局开放，不碰普通室内许可。
- **防回归**：`tools/johto_union_cave_portal_audit.py` 与 `tools/tests/test_johto_union_cave_portal_263.py` 被总迁移审计发现；故意把出口方向改上、把洞内 D_DOWN 自动步加回、放宽 STEP_ON、删骑车或反向 Warp，必须 FAIL。静态审计不能取代 ROM/手机验收。

## ROM0-262｜旧 NPC 已完成更多地图，为什么本工程先链接溢出？

- 旧 NPC-5.62.243 的 MAP：ROM0 15,916字节、剩余468字节，Main `$3C21`；当前旧 MAP：ROM0 16,353字节、剩余31字节，Main `$3DAE`。不能以地图数量推断 ROM0 空间，两个工程还有其它功能差异。
- 两边的联合洞穴碰撞都是 ROM0 可读，**切忌**为了腾空间将 `JohtoUnionCave_Coll` 放在裸 ROMX：移动、NPC、Surf 上岸使用 unbanked 的 `wTilesetCollisionPtr`。
- 旧分支把 Gold 水格和原生碰撞判定外迁 ROMX，也曾将菜单主循环迁 Bank `$01`；当前 Bank `$01` 几乎满，只借鉴前者的短入口/远谓词模式。
- 本批把行内逐图 Surf 判定转到 Bank `$48`，Carry/Zero 双标志编码 Gold WATER、吉花市 FLOOR、非水岸、关都兜底。Bankswitch 恢复 Bank 会污染 A，但不改 C/Z；岸线上岸前须恢复 `C=wTileInFrontOfPlayer`。
- 旧 MAP `$001F` 余量是**旧链接结果**，不是 `.262` 编译结果。预检输出23字节入口、估计减少173字节只是预算；新 ROM 必须用户重新 rgblink，且 `--require-fresh-map` 不得接受旧地图。

## FIX-261｜ASM 标签预检通过仍可能被 RGBDS 数据表长度 ASSERT 阻断

- CAV-260 将城都活动地图从13扩至14，但 `engine/menu/options_menu.asm::JohtoActiveGSCMusic` 仍只有13条 `db`。`ASSERT ... == NUM_JOHTO_ACTIVE_MAPS` 正确阻止了汇编，不能通过删除 ASSERT 或降低活动数绕过。
- 以后新增地图槽位时，地图注册、Town Map项目表（4字节/槽）、浏览索引（1字节/槽）及 GSC音乐表（1字节/槽）必须同步；缺一项也要阻止交付。
- 独立预检现在是 `python tools/johto_table_assert_preflight.py --root .`，同时已经作为 `johto_pilot_migration_audit.py` 的强制检查执行。测试还会注入漏项、重复项和 ASSERT 被删除，不能仅靠 ASM 局部标签检查宣称可编译。
- Gold原版 `UnionCave1F` 是 `MUSIC_UNION_CAVE`；主工程第14条选 `MUSIC_GBP_GSC_UNION_CAVE`，与现有 `MUSIC_DUNGEON2`运行场景对应。工具仍不取代 ROM/MAP/手机验证。

## UNION-260：洞穴与野外共享逻辑时的易漏项

1. `Gold UnionCave1F.blk` 和 NPC compact `JohtoUnionCave1F.blk` 含义不同；必须保存、单独验证，不能互相覆盖。
2. 新 Tileset 编号必须同时扩展 `data/tileset_headers.asm`、`data/warp_tile_ids.asm`、`color/data/map_palette_sets.asm` 和 `color/data/map_palette_assignments.asm`，遗漏会令颜色或指针错位。
3. 洞穴 Surf 不能只在 A 键或道具入口接水格判断；游泳中续行和岸边上岸也必须单独识别 `JOHTO_UNION_CAVE`，并恢复 `wTileInFrontOfPlayer` 到 `C`。
4. Gold DOOR 需要目标落点安全自动走一步，不能照搬门房地毯；B1F/B2F/Route33 的其它 Warp 必须关闭。
5. 历史脚本固定13张图时应保留真实回归意图，升级活动地图合同并加新地点名、田野能力、Gold逐格碰撞负向测试。

## MUS-259 验收经验｜门房与首次洞穴前的检查

- 活动门房不能仅有 Warp、音乐 profile 或 neutral 地名之一：新增 stable ID 后，必须分别登记方向与到达步进、Gold GATE/INDOOR 骑车、真实进入侧曲目、同曲缓存、地点弹窗、Town Map/Save 名称；运行 `johto_gate_music_bike_audit.py` 与 `johto_map_name_sign_audit.py` 故障注入，不能仅凭单元测试 PASS 宣称 ROM 音轨连续。
- Gold `GATE` 可以骑车但需 FLOOR；`INDOOR` 不因门房名称或图块开放。门房 Continue 无可信来源必须回退原版默认曲，不继承陈旧 WRAM。
- 联合洞穴是新 Tileset＋ROM Bank＋层间 Warp 场景：`maps/johto_staged/JohtoUnionCave1F.blk` 不是活动地图。旧 NPC 的洞穴图块、碰撞、1F参考实现需先逐块匹配 Gold，再加入 ROM0 可读取的碰撞和独立 Tileset；必须防止玩家从已开放1F进入未开放 B1F/Route33。不能把道路入口、Field Moves 或音乐检查的户外规则直接套入洞穴。

## MUS-259：新门房必须分别核查 BGM 来源、音乐缓存、Gold 骑车环境

- 北门房首次接入时只把新门房加入 Warp/地图表，遗留固定 GSC ROUTE36 曲目且忘记将稳定 ID19 加入 Bike 谓词。单独验证 Warp、地点栏和 ASM 标签都发现不了。
- 今后每个新活动门房都要在 `johto_gate_music_bike_contracts.json` 中提供 Gold 环境、双向来源、继承音乐和骑车许可，并运行 `johto_gate_music_bike_audit.py`；此审计已被总迁移审计调用。不能简单 `cp JOHTO_GATE` 全局放行，也不能把名字带 Gate 的 INDOOR 门房当作 GATE。
- GSC/RND 必须用进入侧稳定 ID，不是门房固定主题；同一曲维持缓存，不重复抽 RND。来源 WRAM 未知时回退自身 Gold 默认曲，不能使用非相邻地图的音乐。

## FIX-258｜新地图必须登记 map-name sign 的独立 neutral/landmark 路径

- 故障重现：`.257` 北门房 `Route36RuinsOfAlphGate` 已有 Town Map/Save 名字，但 `engine/overworld/map_name_sign.asm::.IsNeutralMap` 漏加此稳定 ID，转而走 `.JohtoUnknownName` 显示 `Johto`；Warp 和移动完全可以正常，这类缺项无法靠门房／Town Map 条目数量测试发现。
- 解决：按活跃资源描述表逐张检查 `map-name sign` 独立名称路径；Gate 必须用 `wCurMap=$FC` + Johto region + stable local ID 判断 neutral；户外图必须有非默认分支和真实名字，并与 Town Map/Save 对齐。故障注入覆盖旧门房丢失、未来新地图缺合同及错误文本。执行 `python tools/johto_map_name_sign_audit.py --project .` 或包含它的迁移总审计。
- 不要把整张 `$FC` 都当中立地图；不要通过让所有 unknown Johto 不显示来掩盖缺少道路名字的 bug。

## ALPH-NORTH-001｜竖向遗迹门房必须按目标落点处理自动迈步（下一阶段门禁）

- 当前已验收的 Route32 遗迹南门房是横向 EastWestGate：左右地毯均为 `WARP_CARPET_LEFT/RIGHT`，按 LEFT/RIGHT 碰撞触发，到达地毯没有自动迈步。它的 `JohtoPilotGateCollisionExitAllowed` 只检查 `x=0/9`、`y=4/5` 与 LEFT/RIGHT。
- Gold `Route36RuinsOfAlphGate` 是竖向门房，不能复制南门房守卫：上端 `(4/5,0)` 是 `DOOR`，STEP_ON/UP；下端 `(4/5,7)` 是 `WARP_CARPET_DOWN`，COLLISION_ONLY/DOWN。Route36 的入口 `(47/48,13)` 是 DOWN 地毯；遗迹外围北门 `(7,5)` 是 DOOR。
- **关键：到达自动迈步取决于目标落点角色，而非源地毯。** Route36 → 门房上端 DOOR、门房下端 → 遗迹北侧 DOOR 都需要 Gold `D_DOWN` 一步；门房上端 → Route36 地毯、遗迹北门 → 门房下端地毯则没有自动迈步。不得对所有 Warp 统一自动下行，也不得遗漏 DOOR 到达后的单步。
- 新合同须同时记录源触发类型／方向、Gold 源 Warp 编号、压缩 runtime ordinal、目标 Warp 编号／落点碰撞角色、arrival step 和最终落点。特别注意 Route36 的 Gold Warp #1/#2 属于 National Park Gate，遗迹门房入口是 Route36 Gold Warp #3/#4；Ruins 北门是 Gold Warp #9，不能将 Gold ordinal 直接当 runtime ordinal。
- 测试必须覆盖上下两条车道、四个进出方向、自动 D_DOWN 仅执行一次、最终格可走、不会立即二次 Warp、到达后第一按键、存档 Continue、侧向碰撞负例、骑车进出，以及 National Park/Route35/37 未完成出口 fail-closed。

## ROUTES-253｜活动地图 Field Moves 全覆盖与地点栏收口

- 新增活动地图时，不能只看已登记 Surf 合同的预检 PASS；必须同时跑 `johto_surf_coverage_audit.py` 与 `johto_field_move_coverage_audit.py --gold <Gold源码根目录>`，分别发现漏登水域及 Cut/HOP 缺口。当前已启用 9 张地图共 644 WATER、7 CUT_TREE、78 HOP；这不是 Gold 全 222 张地图均已适配。
- 若叶镇 Surf 通过恢复 runtime `.blk` 偏移39的 Gold 水面块 `$54` 接回，不要把显示图块或共享 tilecoll 当成水域真值。水域按 Gold 碰撞坐标限定，三个 Surf 入口与上岸陆地通行分支必须一起核对。
- Route32 的跳崖要按稳定 ID 7 独立派发；不能因复用 Route31 的 tile-pair 表就把 Route31 的地图身份判断删掉。地图地点栏也必须为稳定 ID 7 显式返回 `Route 32`，避免解析失败回退到通用 `Johto`。
- 当前用户已反馈正式／测试红蓝构建、新 MAP 与手机回归均通过；这属于用户验收。静态工具仍只证明源码合同与参考数据，后续新增地图必须重新做本地构建、MAP 和实机验收。

## GATE-ROUTES-252｜Gold 门房骑车不能按建筑名称或图块集“一刀切”

- Gold `BikeFunction.CheckEnvironment` 允许 `GATE`，地图切换不强制 `GATE` 下车；但 `Route35NationalParkGate` 与 `Route36NationalParkGate` 的环境恰是 `INDOOR`。别见 Gate 就开车，更不能把 `JOHTO_GATE` 塞进所有骑车图块集白名单。按 `wCurMap=$FC/region=Johto/稳定 local ID` 明确登记当前开放门房，继续让关都逻辑走原分支。
- 新路线 Surf 不光有 Gold WATER 还要逐岸 Gold FLOOR / compact 视觉 tile 预检，防止能下水不能上岸；Bank `$03` 没有空间时使用已有银行内 Surf 路由。城都 Field Skills 原自动 Bank 余量紧张，.252 改为显式未占用扩展 Bank `$48`，用户必须检查最新 MAP，不以静态通过代替 RGBDS。
- Cut 必须同时确认 Gold 碰撞象限与当前 runtime block，删除后只替换对应2×2 tile，邻近摇树不可抹掉；可复用既有 `$8D/$8F` 克隆而不新增 Bank `$03` Cut 映射。详见 `docs/JOHTO_GATE_ROUTE29_ROUTE32_252.md`。

## ROUTES-251：新地图 Surf/Cut 要守住 Bank `$03`、逐图作用域和单象限替换

- 道具 Surfboard 与 Cut 使用所在 Bank `$03` 在 `.250` MAP 只有6B剩余；新增道路时不能在 Bank `$03` 多加一组组 `callab`。已用现有 `JohtoVioletWaterAhead` 做同 ROMX Bank 的 Route30/31 carry 逐图转发，Cut 则用 `JohtoPilotCutTreeAhead` 保留原调用数，Bank03 只添三组2B Cut block swap。`.251` 实际剩余量须用户重新链接看新 MAP，不能用旧 MAP 代替。
- 水中 `CollisionCheckOnWater` 的分图链：原吉花市 helper 返回后 A 可能已被修改，因此 Route30/31 分支必须重新加载 `wCurLocalMapID`，并在目标非水时 `wTileInFrontOfPlayer → C`，否则会重现无法上岸／误地图的隐患。必须同时测试道具、招式、水中续行及上岸。
- Route30 `(8,6)` 对应 Block `$67` 左上 Cut；Route31 `(13,5)` 对应 `$5F` 右下、`(25,10)` 对应 `$5B` 右上。不能整块换为地面，会删除旁边 Gold HEADBUTT_TREE；原 `$63→$8D` 必须保留给桔梗市。
- 两图 Gold FLOOR 岸线无已知额外例外，但只属静态查表结论，用户要在手机验多个岸线。详见 `docs/JOHTO_ROUTE30_ROUTE31_FIELD_251.md`。

## CHERRY-250 收口要点：冲浪成功不等于所有 Gold FLOOR 可以上岸

- Gold WATER 几何合同即使完整，紧凑图块 `$3C` 同时被 WALL 与 FLOOR 复用，也可能让原版8个可登陆 FLOOR 被运行时白名单误判为墙。不可全局放行共享图块 ID；使用当前地图稳定 ID 和 Gold 精确地面格解决 Surf 上岸与陆地移动两条分支。
- 从 CHERRY-249 到 CHERRY-250，`johto_surf_preflight.py` 的 `MISSING_SHORE_PASSABILITY` 负例属于必须保留的回归关卡。新地图注册 Surf 时要让水面、可登陆岸线、上岸后步行及来源地图隔离同时通过，不能只验证水格计数和上岸寄存器。
- 用户已申请本轮清理提交，正式 Git 基线为 `.248 / d1d833b6`。功能运行源码与 Python/JSON/维护文档须拆两笔；历史 `.249`／`.250` 开发补丁不能伪称中间独立 Git Commit。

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

## ACC-248｜同一 ASM 涉及两笔提交时必须拆分补丁而非按文件名分类

- 真实 `.248` 工作区里，`home/overworld.asm` 既有 SAV-244 读档后指针刷新，也有 VIOLET-248 的 Surf 上岸修复；`data/game_version.asm` 同时承担 `.244`、`.248` 两个阶段版本变化。直接 `git add home/overworld.asm` 会把两类功能捆成一笔，违反三提交要求。
- 正确方式：以已核验的 `.243` HEAD 及工作区完整 Patch 重建 `BASE → SAV → GAME → TOOLS/DOC` 四个精确文件树，分别生成三份可 `git apply --cached` 的暂存补丁。每笔提交后再应用下一笔，不能把这三份暂存补丁当作工作区功能补丁重复执行。
- 旧存档具体故障样本、地图手机实测、静态回放和 ROM/MAP 构建证据需要明确区分；本轮用户仅确认所测场景正常。

## VIOLET-248 / PAL-5.62.248 — 修复桔梗市冲浪无法上岸（待本机编译与实测）

- **故障原因**：`home/overworld.asm::CollisionCheckOnWater` 对桔梗市先调用 `JohtoVioletWaterAhead`。当目标不是 Gold WATER 时，旧分支直接进入 `.checkIfNextTileIsPassable`，没有把 `wTileInFrontOfPlayer` 重新装入 `C`；该扫描因此可能使用旧的/无效的 C 值，将岸上可走图块判成碰撞。用户实测确认可以下水但无法上岸。
- **参考逻辑**：旧 NPC 金银分支在 `CollisionCheckOnWater` 的城都水面查询返回非水后，明确执行 `ld a, [wTileInFrontOfPlayer]` / `ld c, a`，再进入原通行表扫描。本修复补回这一步；继续复用现有通用上岸/恢复步行状态代码，不另造 Surf 状态机。
- **范围**：只改桔梗市地图专用非水分支，保留 140 格 Gold 水面表、入水检查、砍树和跳崖、关都 Surf 与徽章逻辑不变。新增 `tools/tests/test_violet_surf_shore_248.py`，包含正向检查与移除两条指令的故障注入反例。
- **状态**：静态回归及补丁回放可通过不代表 RGBDS 已链接；项目规则禁止助手自行编译 ROM。用户需重新编译红蓝／测试版本并在桔梗市实际测试：从不同岸边上岸、继续走动、重新入水；同时复测关都与 Route32 Surf。未获用户实测前保持开发候选，不生成提交日志、不 Commit/Push。

## VIOLET-247：原版地形角色不可用图形 Tile ID 代替（开发中）

- Gold 桔梗市存在 140 个 WATER 16×16 格、1 个 CUT_TREE 格和 3 个向下 HOP 格，另有 68 个 HEADBUTT_TREE 格。后者不是 CUT_TREE；已覆盖的建筑和树木保持原样，不应因“室外技能补齐”全局解锁。
- 同一紧凑绘图 Tile ID 可同时属于水、墙或摇树，直接把整个 `JOHTO_PILOT` 加入 `WaterTilesets` 或扩展 `johto.tilecoll` 会导致人物走水、穿墙。使用地图稳定 ID + Gold 精确水格，对 A 键 Surf、Surfboard 和水上移动三条路径一致判定。
- 唯一 Cut 树 `(36,19)` 与 `(37,19)` HEADBUTT 树共处源块 `$63`；只增设 `$8D` 运行时派生块，不能修改原始 141 块 `johto.bst`，也不能把整个 `$63` 改成普通地面。
- `.246` MAP 的 Bank `$03` 仅有 `$000F` 字节空间。此次在 Bank `$03` 放最小钩子，并移除 Cut 动画中无语义的旧 NOP 间隔来控制净字节差；全图位置表必须在浮动 Bank。静态预检不能发现 Bank 溢出，用户仍须完成红蓝真实链接／MAP 后才能验收。
- 本阶段不变更关都既有徽章规则，当前 Cut/Surf 仍依赖 Cascade/Soul Badge 以及会相应招式的宝可梦；Gold 城都徽章剧情之后另立专项统一。SAV-244、Route32-245/246 尚未 Git 提交，不改 SRAM 和地图激活编号。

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

## SAV-244：旧存档正常载入不等于碰撞指针正确

- 用户参考的 CHS 项目第005次历史提交 `1d7c62e5`（SAV-1.2）明确修复了旧存档 Continue 后四向不能走：地图状态从 SRAM 恢复时跳过 ROM Header，但 Tileset 指针可能已随新 ROM 位移。当前 PAL 原来在 `LoadMapHeader` 的 bit7 分支 `ret nz`，同样跳过 `LoadTilesetHeader`。
- 只在 bit7 的存档恢复路径（新旧存档均可能经过）重新调用 `predef LoadTilesetHeader`，调用时暂时令 `wDestinationWarpID=$ff` 并保存恢复原值，防止玩家坐标被重新定位。不得覆盖其它地图 Header、重编号城都 local ID、移动 SRAM 字段或擅自清空旧存档。
- 强制运行 `tools/tests/test_save_tileset_reload_244.py` 和 `tools/asm_symbol_preflight.py`。前者是静态源码合同，不能替代用户在旧 SAV 上的实际运行；ROM/Bank/MAP 与关都/城都兼容最终仍由用户编译实测。

## MUS-243-DOC-001 验收收口及跨窗口防回归（2026-10-29）

- 用户已在实际游戏中完成并确认 MUS-243 上轮要求的测试，30↔31 号路同曲双向跨图未再重播，相关模式及切换回归均报告正常。属于**用户报告的验收结果**，不能改写成 AI 自行编译／实测。最新 `.243` MAP 未随本轮对话提供，空间结论保持未独立核验。
- 上次 MUS-241 的 `ResolveMusicStyle.rbyFamily` 局部标签缺失曾令用户 RGBDS 链接失败；保留 `tools/asm_symbol_preflight.py` 与负向测试作为后续 AI 修改 ASM 时的必跑门禁。它只能检查局部引用，不能代替真正链接或运行时音乐播放接续。
- 旧 Gold 的 Route30/Route31 都使用 `MUSIC_ROUTE_30`；新实现对连接前后目标曲与缓存作比对，同曲跳过重播，换曲、Warp、战斗恢复等仍走原逻辑。新地图务必增加相邻同曲的双向检测，不能用相邻地图编号代替真实连接拓扑。
- JSON 源合同不能再被全局 `*.json` 忽略；按旧 NPC 项目经验，仅忽略指定生成目录。正式提交采用模式 A 分功能与工具两笔；第二笔带 `.gitignore`、`tools/`、测试和配套说明。不得把工具隔离补丁和从 `.239` HEAD 的累计全量同时套用，也不得重复添加已有门房合同。
- 后续 `222` 个城都稳定 ID 仍只有当前 8 个活动地图完成运行时音乐适配；其余需逐张映射并验收，避免将这一轮通过误写成全城都音乐已完成。

## MUS-243 相邻道路同曲仍重播：不能只检查曲目表

- Gold Route30/Route31 直接连通且 `MUSIC_ROUTE_30` 相同；关东也存在真正连通的同曲路段。`wCurMap=$FC` 是共享句柄，不能直接用旧物理地图号或地图名判定同曲。
- 即使两处曲目表相同，RBY 的 `PlayDefaultMusicFadeOutCurrent` 仍有战斗后强制重播分支，不能把源码里存在 `wLastMusicSoundID` 比较就算实机续播通过。
- 在无缝连接专用路径快照切换前 Gold 场景/RBY 音乐，加载后还要求实际缓存匹配对应移动模式，才跳过播放入口；若歌曲变更、缓存未建立或 Warp/战斗返回仍使用原规则。新窗口要跑 `test_johto_connected_music_243.py`、`asm_symbol_preflight.py` 和地图审计并等待用户正式 ROM/手机验证，禁止静态测试替代音轨续播验收。

## MUS-242：Python 业务测试通过仍可能留下 RGBDS 未定义局部标签（交付强制门禁）

- MUS-241 在 `engine/menu/options_menu.asm` 中引入 `jr .rbyFamily`，但 `ResolveMusicStyle` 内未定义 `.rbyFamily`。用户编译时报 `Unknown symbol "ResolveMusicStyle.rbyFamily"`，前轮宣称的 Python 业务测试和补丁回放均不能替代真实汇编/链接。
- 修复路径：将错误分支改到已有的 `.legacyStyle`，使用 `jp` 避免相对跳转距离问题；保留原 RBY/RBY+C 语义。**补丁发出前执行** `python tools/asm_symbol_preflight.py`，再运行局部符号错误注入测试；新 `.asm` 修改不能跳过此门禁。
- 检查器默认不编译 ROM，只检查 `jr`/`jp`/`call` 的本地点标签；其他未定义跨文件符号、宏和条件汇编、`jr` 位移超范围、ROM Bank 与 MAP 溢出必须交由用户本地 `python tools/asm_symbol_preflight.py --build` 的 RGBDS 完整四目标构建确认。AI 不能将静态 PASS 写成 RGBDS PASS，也不自行编译 ROM。

## MUS-241 / PAL-5.62.241 — 城都 8 张已激活地图的音乐场景与中立门房（开发待验，2026-10-29）

- **前置工作区**：用户确认已应用 JSON-TRACK-002、LOC-240（地点显示实机已正常），尚未 Git Commit。此次只追加 MUSIC-241 增量；不重复添加/覆盖之前 JSON、Save/Continue 名称修复。正式版本 `.240 -> .241`，`TEST-231` 不变。
- **原版核对**：MUS Gold `data/maps/maps.asm`：若叶镇 New Bark、29 号路 Route29、吉花市 Cherrygrove、30/31号路同为 Route30、向导家 Cherrygrove、桔梗市 Violet、31号路门房 Route30（但中立门房按进入来源继承，不固定开一段歌曲）。旧 `NPC-5.62.243` 的 `LookupJohtoMapGSCMusic` / `CheckJohtoMusicSceneTransition` 仅作五模式与场景缓存参考，绝不直接使用旧物理地图号。
- **新工程映射**：以 `(wCurMap=$FC, region=Johto, stable local ID)` 经 `GetJohtoActiveSlot` 查找 8 条活动槽位的 Gold 主题；状态/表 `0,1,2,3,4,125,5,6` 对应 8 槽。只有当前地图默认 BGM 才参与 Gold 场景映射，战斗、Surf、飞行、GB Player 直选曲继续走现有全局风格路径；Bike Song Off 的骑行仍使用当前地点主题。
- **门房音乐**：进入门房的已登记 Warp 在源 ID 被覆盖前，写入原来闲置的 `$D7C9` `wJohtoGateMusicSourceLocalID`。来自 Route31 ID4 时保留道路 RBY/GSC/RND 已在播曲，来自 Violet ID5 时保留城市曲；旧存档或非法来源退回 Route31 主题，不能从共享句柄 `$FC`、`wWarpedFromWhichMap` 或陈旧 `wLastMap` 猜来源。返回同侧尽量不重启，跨到另一侧选目标地点曲。门房仍**不额外显示地点牌**，地点显示独立。
- **缓存与存档**：`$D7CA` 由旧未用字节记录最近 Gold 场景，不变更后续 WRAM/SRAM 地址或存档长度；跨不同 Gold 场景（即使同 RBY ID）仅在 GSC/GSC+C/RND 且播放地图 BGM 时清除旧原曲缓存。RND **不在进门/地图载入时主动抽曲**，只在真正启动新曲时重抽；RBY/RBY+C 不被强制切换。切回关都清除场景标识并在相应模式下恢复正常选曲。
- **交付和验收边界**：本轮静态测试与补丁回放不等于 ROM 通过。AI 不编译 ROM、Commit 或 Push；等待用户本机红蓝 ROM 构建、新 MAP、五种模式、门房两侧进出、Bike Song On/Off、Surf、存读档、关都与渡轮回归。详情 `docs/JOHTO_MUSIC_SCENES_241.md`。

## JSON-TRACK-002｜按旧 NPC 金银分支的目录级忽略规则防止源 JSON 再度漏入 Git（2026-10-29）

- 参考用户交接包 `NPC-5.62.243_金银分支/.gitignore`：**不全局忽略 `*.json`**，而是只忽略 `extras/**/*.json`、`tools/generated_reports/**/*.json`、`tools/cache/**/*.json` 三类一次性输出。此规则已从旧分支核对，而不是单独为现有门房合同开白名单。
- 新增的地图定义、门房合同、资源清单、来源指纹与其他源 JSON **默认可被 Git 追踪**，无需每次维护 `!某个文件.json`。不要把需要入库的清单或来源记录放在上述生成输出目录。
- 离线工具生成的临时 JSON 应写到约定的生成目录，或写到项目外的隔离输出目录，不要因为临时输出存在就恢复全局 `*.json`。首次新增 JSON 时仍需查看 `git status --short` 并确认 `git add`，因为「未忽略」不等于「已提交」。
- 运行 `python -m unittest tools.tests.test_gitignore_json_policy`（或 `python -m unittest discover -s tools/tests`）检验未来源 JSON/生成 JSON 的 Git 行为；测试包含恢复全局忽略规则的反向故障注入。若重引入 `*.json` 则必须失败。
- 历史段 `P6-DOC-001` 记录的是当时的单文件例外紧急处理，不再代表当前长期忽略策略；本次不修改 `tools/johto_pilot_door_contracts.json` 内容。

## P6-DOC-001｜被忽略 JSON 合同与补丁重复创建冲突（2026-10-28）

- 根 `.gitignore` 中 `*.json` 会忽略新增的 `tools/johto_pilot_door_contracts.json`，即使手机本地与 RPP 导出 ZIP 里存在该文件，`current_worktree.patch` 仍不包含它；再执行带 `new file` 的累计补丁就报 `already exists in working directory`。
- 正确处理：先逐字节验证现有合同哈希、只添加 `!tools/johto_pilot_door_contracts.json` 精确忽略例外，清理增量**不复制、不覆盖 JSON**。用户进行工具 Git 提交时要明确 `git add tools/johto_pilot_door_contracts.json`；不要删除已有同名文件再赌补丁。
- 本轮 ZIP 的 JSON 为 8,702B，SHA-256 `714507d2a49dd299d9b0a1bdef7f8497d7a230a9f75b42e665f8f934ad4815e5`；未在本环境直接查看手机 Git index，因此不能宣称它已经被追踪。

## P6-BANK-001｜Bank `$3D` 满载与固定 ROMX 节复用（PAL-5.62.239，待链接）

- 用户本机 `rgblink`：`Unable to place "Menu Shortcut Helpers" (ROMX section) in bank $3d`。P5 红蓝 MAP `$3D` 都只有 `$006c` 剩余；恢复的 GATE-005 同 Bank 地名牌长度增长，旧预留空间不再足够。
- `home.asm` 对 `HandleBagStartShortcut` 与 `QuickSwapPartyMonWithFirst` 使用 `callba`；对 `LoadMapNameSignGFX`、`PrimeMapNameSignForWarpPad`、`UpdateMapNameSign` 也使用 `callab`，不依赖硬编码 `$3D`。因此将这两个整节移到 floating ROMX；名称指针保留在 `Map Name Sign` 同一节，不能只单独移动字符串。
- 旧 `patches/rppred.map`/`rppblue.map` 只能表示 P5 链接时空间，不能替代本次重链接后的空间核对。此轮禁止 AI 自行编译 ROM；交付前仍须做静态和补丁回放，用户本机实际链接结果待回报。

## P6-GATE-005｜门房过渡地点牌漏移植、共享 $FC 查错文字（待实机复验）

- 旧 RPP `JOHTO_GATEHOUSE_READ_FIRST.md` 规定：门房是 neutral map，不能显示单独地点牌，也不能通过物理 map id `$FC` 一刀切屏蔽所有城都。
- 当前导出中 `.IsNeutralMap` 只有 Kanto 旧 gate 清单，缺少城都 ID6。`ResolvePhysicalLandmark` 使用 `$FC` 调 Kanto 名称表，即使 Warp/地图布局检查全绿也会有空白 Window 或错误名称风险。必须先判 `region + stable ID`，把城都名称从同 Bank 本地文字取出（不能假设 Kanto MapNames bank 可以读新标签）。
- 上次 GATE-003 错误模拟 LEFT/RIGHT 单步；这次明确不恢复它。左出口 A/B 解锁症状只能通过新 ROM 实机判断是否与地名 Window 竞争一致；若未解决再查输入/脚本，不允许把静态预检当成实机 PASS。

## 城都地图扩容：必须静态核查 RGBDS 的旧字面 ASSERT（P6-GATE-002）

- 原因：从六张地图扩到八张时，`constants/region_map_constants.asm` 已定义 `NUM_JOHTO_ACTIVE_MAPS EQU 8`，但 `data/johto_stable_id_slots.asm` 仍写 `ASSERT NUM_JOHTO_ACTIVE_MAPS == 6`。表本身正确、迁移 Python 资产/几何审计全绿，也照样在 `main_red.o` 汇编阶段失败。
- 新增地图时要同时检查活动槽位常量、ROM0 稳定 ID 路由门禁、运行资源 Header/source/slot 表、字面 ASSERT 和相关注释；不能用 Python 静态审计通过替代 RGBDS 的实际汇编结果。
- 在 `johto_pilot_migration_audit.py` 的 `rgbds_literal_active_count_asserts` 检查及负向测试通过后，才允许交付静态候选。该检查仅识别 `ASSERT NUM_JOHTO_ACTIVE_MAPS == <整数>` 类型；不能覆盖 RGBDS 所有表达式、未定义标签、短跳转越界和 Bank 溢出。项目禁止 AI 自行编译 ROM，由用户本机验证最终汇编和链接。

## P6-GATE-001 — 城都东西向门房不仅是 Warp 坐标，还必须约束碰撞方向

- 旧 RPP `CheckWarpsCollision` 的匹配条件是当前站立 Y/X 和对应 Warp 项；如果直接给门房 x0/x9 边缘设置 Warp，即使玩家站在毯上向其它方向撞墙也可能错误离开。新门房额外在 `JohtoPilotGateCollisionExitAllowed` 核对当前地图为稳定 ID6、所在门毯 (x0/9,y4/5) 与朝向 LEFT/RIGHT，并在 `home/overworld.asm::CheckWarpsCollision` 的最终跳转前检查；其它地图保持原有语义。
- 门外实体门在普通碰撞判定之前仅按地图身份、严格来源站位与方向放行，并在确实匹配 Warp 格后进行同方向快捷传送。只改 8x8 可通行列表不足以解决旧卡门；也不允许全图放开同类型门砖。
- 新活动门房后必须同步扩展 `tools/johto_pilot_door_contracts.json` 和独立的落点/方向负向测试。室外与 Gold 门房图片相同并不能代表方向/自动步进已通过实测；ROM 编译与实机测试仍是最终验收门禁。

## P6-TOOLS-002 — 室内工具必须使用当前 stable-ID 结构，并把 Gold 触发语义和 RPP 资源分开

- MUS 是当前唯一 Gold 参考；不要要求用户同时提供 pret，也不要把手机里的备份路径当成上传压缩包的必需前提。目标 PAL 项目与 Gold 来源分开指定，所有候选输出必须在两个源树之外。
- 当前室内 Header/对象/登记不是旧版 `data/mapHeaders/Johto*.asm`：GuideGentsHouse 由 `data/johto_indoor_house.asm` 定义，Header descriptor 与 runtime resource descriptor 分离，稳定 ID125 映射到活动 slot5，`$FB` 路由用零基 ordinal。旧 registration generator 若只读取旧目录会错误报告缺失；未知地图必须 fail-closed，不能自动改 ASM。
- 当前 `JohtoHouse_Coll` 在 `home.asm`，而非传统 `data/collision.asm`。碰撞适配器必须解析 tileset header 实际引用的 `JohtoHouse_Coll`/INCBIN，不应假定碰撞表文件都在 `data/collision.asm`，也不应默认比较 `gate.tilecoll` 来审计 `johto_house`。
- Gold `DOOR` 与 `WARP_CARPET_DOWN/LEFT/RIGHT` 不是同一触发类型。候选图形像素完全相同不代表碰撞正确；当前房间入口应是踏格 DOOR，两个室内出口是方向门毯，出门目标 DOOR 才使用 RPP `PlayerStepOutFromDoor` 的 D_DOWN 一步。报告中的静态控制流、候选输出、门房库存不能冒充 RGBDS 编译或手机运行证据。
- 门房激活门禁：当前活动 stable IDs 里没有门房。任何未来 gate ID 激活前，必须添加明确合同（源/目标 Warp index、Gold collision role、方向、到达坐标、自动迈步最终格、反向重进与侧向负例）并通过新 MAP 和设备验收；未登记门房必须继续 fail-closed。

## P6-TOOLS-001 — 旧分支 Python 工具必须按当前登记 ABI 适配，且 Gold/旧 RPP 房间块编号不同

- `NPC-5.62.243` 的离线管线有价值，但其 `johto_map_release_audit.py` / `johto_rpp_connection_guard.py::audit_all_active` 默认读取旧 `data/mapHeaders/Johto*.asm`、旧 `tools/johto_native_maps.json` 和旧 Warp 合同。当前工程使用 `data/johto_pilot_map_headers.asm`、稳定 ID→活动槽位表和 `$FB` 登记 Warp；不能把旧全工程审计原样运行后把失败当成当前游戏错误，也不能把其 PASS 当成当前项目通过。
- 已拆出独立的 `johto_gold_connection_reference.py` 只核对 Gold 的冻结 142 条直接地表连接；它不证明当前 RPP 的连接 Header 正确。当前运行 Header、条带宽度、偏移、Warp、碰撞和自动步进由 `johto_pilot_migration_audit.py` 单独核对。新增地图后必须扩展当前审计和负向测试，不能仅依赖 Gold 源拓扑。
- Gold `maps/House1.blk` 和旧 RPP `maps/JohtoGuideGentsHouse.blk` 均是 16 字节但 block ID 编码不同。当前 `GuideGentsHouse.reference.blk` 与旧 RPP 文件一致，不与 Gold 原始 `House1.blk` 字节一致；对 Gold 的正确核对是尺寸、碰撞角色和映射/渲染，不得把“同尺寸”或“旧 RPP 字节一致”写成 Gold 原始块字节一致。
- 转换器只允许写入 Gold 与游戏项目目录之外的新空目录；输出中的 `OFFLINE_REVIEW_REQUIRED`、`runtime_approved=false`、`build_performed=false` 是强制边界，不可自动复制候选 `.blk` 到运行资源，也不可替代正式 Red/Blue MAP 和手机测试。

---

## P6-INDOOR-006 — 已验证参考 RPP 分支的门口运行时特例不能只看资源白名单（2026-10-28）

- 用户用真实手机指出 `.235` 的吉花市 `(9,25)` 实体 DOOR 仍如障碍物；即使房屋图块与 Gold 像素对齐、Warp 已注册、`$37` 在 `.tilecoll`、碰撞表搬 ROM0，仍不能据此宣称进门成功。对照 `NPC-5.62.243_金银分支` 真正使用的 `JohtoCherrygroveHouseDoorStepAllowed` 调用位置：在精灵碰撞后、tile-pair 和泛用白名单之前先对准前一格的方向放行，而不是仅调整图块、Warp 或版本。
- 此旧分支在 `CheckWarpsNoCollisionLoop` 还有独立的本地图已匹配 Warp 直接入场逻辑；须同时保留单次 UP 踏格、内部落点、室内 DOWN 门毯双出口、室外自动 DOWN 步进和立即反向复入。新项目只开放向导家，不应直接移植旧分支 5 座房门及 legacy ID，也不能扩大所有城都门砖通行范围。
- 局部源码特例只提供针对性修正，不是硬件证据。真实 ROM 是否包含新版补丁和引擎是否走到这条分支，必须用实际编译版本和设备操作确认；再报同类问题时优先核对运行 ROM 对应的源码，而不是连续交静态“通过”的新补丁。

## P6-INDOOR-005 — 不能只补门砖而不检查 Bank 与进/出门两种触发（2026-10-28）

- Passability 表不是普通可换 Bank 的 GFX：`wTilesetCollisionPtr` 在 `CheckTilePassable`、`CanWalkOntoTile`、`CollisionCheckOnWater`、`CheckForBoulderCollisionWhenPushingBoulder` 和冲浪登陆路径中多处被直接访问。户外/室内图块表放 ROMX 而未保证现场切 Bank，会导致“白名单新增门砖仍然不通”的不确定行为。P6-005 将 8B + 4B 的 Johto 列表移入 ROM0，Bank0 空间影响必须由用户新 MAP 实际确认。
- Gold `DOOR` 是 STEP_ON，`WARP_CARPET_DOWN` 是 collision-only；将室内 `$12` 放到 `JohtoHouseWarpTileIDs` 等于上毯即传送。仅仅删除 `$12` 也不充分：`ExtraWarpCheck` 在 y7 面向 DOWN 仍可走到无碰撞 Warp 分支；必须在 `CheckWarpsNoCollision` 分离方向毯，并确保位于 y7 的 `DOWN` 尝试产生真正碰撞才交给 `CheckWarpsCollision`。移动到室内 `(7,2)` 不应自动走出；回到户外门 `(9,25)` 必须识别 `$39` 后自动 DOWN 一格。
- **到达后第一按键也要测**：室内落点正好位于可用 Warp `(7,2)`，原引擎碰撞出口还依赖 `wd736 bit2`，不能只验证步行上毯。新版本在 `EnterMap` 处理完目的地图和清场后调用 `IsPlayerStandingOnWarp` 重新上锁，允许刚入室/读档立即按 DOWN 正常出屋；但不把这一步改成主动自动迈步。只有出屋返回的室外实体 DOOR 应走 `PlayerStepOutFromDoor` 的自动 DOWN。
- 静态落点/控制流、差异补丁双向验证 ≠ ROM 编译 ≠ 手机实测。后续扩增同 Tileset 时需要重新按 Gold 的入口类别逐格分流，不以本轮的两格房屋合同替代通用机制。

## P6-INDOOR-004 — 修改二进制碰撞白名单必须同步检查 ASSERT（2026-10-28）

- `gfx/tilesets/johto.tilecoll` 从 `[03,04,05,06,40,5B,FF]` 扩至 `[03,04,05,06,37,40,5B,FF]`，实际从7B变8B，`data/johto_pilot_runtime_assets.asm` 仍断言7B，造成 `main.asm -> data/johto_pilot_runtime_assets.asm(19)` 汇编中止。此前 P6-Fly 也曾漏加第6条4B地图记录；都说明正反向 git apply 通过不代表项目断言通过。
- 正确修复是保留 `$37` 和结束符 `$FF`，将字节长度断言更正为8；读取函数 `CheckTilePassable` 用 `$FF` 哨兵终止。交付前逐文件实际数 `INCBIN` 长度并检查配套断言，逐项检查活动图的索引表；不通过删除 ASSERT、取消哨兵或直接恢复旧资源逃避问题。AI 不自行链接/编译 ROM；静态结论不冒充红蓝构建成功。

## P5-DOC-008 — 已通过静态检查不等于真实地图验证

- 30号道路 Header 编译错误说明仅搜索 ASSERT 字符串不能证明连接记录确实完整；每条方向记录须按11B字段逐项核算并在真实地图跨越时检查视觉。31号道路树林残影还要检查屏幕可见预览条带，而非仅计算读写边界。
- 本次用户五张地图跑图、树林及跳崖的反馈支持当前已开放户外链；未来室内 Warp、不同 Tileset 和高 ID 地名牌仍必须在首次实际接入时单独验证。较拥挤的 Bank `$1C`、`$3D` 不应继续随意塞代码。

## P5-ROADS-001 — 连接 Header 与道路预览条带必须逐字段核对

- 每个方向连接记录是11B，首字段必须为 `db JOHTO_RUNTIME_MAP_HANDLE`。Route30 从单 SOUTH 扩展为 NORTH|SOUTH 时曾漏掉 SOUTH 的首字段，造成33B与34B断言不符；正确修复是补字段并保留 ASSERT。
- Route30 为10×27，Route31 为20×9，Gold 横向偏移10个地图块；连接只复制有效重叠的10列×3行。核对源读取索引、目标 padded-map 写入索引、两格通路和封闭边界；不能只看 ASSERT 或无条件加宽连接。
- 用户已实测30↔31往返、树林显示与跳崖正常；这是本次实际验收证据。未开放门房/洞穴、多 Tileset 与其余地图不随之自动验收。

## P5-FRAMEWORK-001 — 地图身份、显示地标和运行句柄不能混用

- `region + stable local ID` 是持久地图身份；Town Map 地标索引是另一套编号，不能直接把 stable ID 当浏览索引。
- `$FC` 是共用运行时载入句柄，不是城都地图 ID；`$FE` 保留渡轮目标语义，`$FB` 是登记式 Warp 的选择器。不要把这些控制值写进稳定地图身份或直接复制参考分支旧 Warp 目标。
- 名称牌不得再用 `$F8 + stable ID` 单字节临时键；必须比较完整地区与 ID，不能为了放开 ID 8 只删除断言。
- 登记式 Warp 当前没有真实路由。未知或未激活目标必须 fail-closed；首次接入室内图时要实测目标 Warp 序号、落点、返回和存读档。

## P4-DOC-007 — 城都 Fly 登记及 Bike Song 的跨功能入口陷阱

- **Fly 表汇编作用域**：RGBDS 中以点开头的局部标签绑定在最近的全局标签下。P4-002 在11组 `.nameX/.warpX` 之前误插全局结束符，导致22条未知符号；修复时保留同一作用域并对11条目的结构长度断言，不能仅靠补丁 apply 判断链接通过。
- **到访解锁时机**：Johto 运行链跳过 Kanto 原地图装载分支。到访事件位必须由 Johto 实际加载入口写入；否则 Fly 地标虽显示，按 A 却不能确认。合法飞行目标仍须同时满足已到访、已激活地图及有效落点。老 `$E7/$F4` 城都地图别名不可恢复。
- **Bike Song Off 保留播放进度**：从 SELECT/背包上下车时，不能调用 `PlayDefaultMusic` 试图“重播当前地图曲”，因为它会清音乐标记并从头开始。Off 的骑车状态切换应直接保留当前 BGM；On 与真正换地图的音乐切换仍走原流程。RBY/GSC/Random 共用这一门禁。
- 静态检查可以定位符号、范围与原接口，**不能替代正式 Red/Blue 链接及手机实测**；当前无 P4-006 新 MAP 证据。

## P3-DOC-006 — 城都 Town Map 调色板与飞行身份的防回归规则

- 切换地图图像并不等于切换调色板：旧 TEST-230 仅加载城都 Town Map 像素数据，却沿用 Kanto 的 RGB 颜色与 64 图块 palette ID 表，导致明显失色。接入新地区时必须成套迁移 RGB 表和 palette assignment 表，并在普通地图和 Fly 两个入口核对地区选择器；关都既有色表不能被覆盖。
- Fly 列表地标索引与物理地图身份不同；城都有效目的地必须以 `(region, stable local ID)`、已激活 Header 和安全 Warp 共同验证，不能拿旧 `$E7/$F4` 地图编号或未激活的可浏览地标当落点。目前 45 地标可浏览，但只有若叶镇是可落地城都点。
- 户外人物无缝跨图时应复用参考分支共享 sprite set，避免更换 tileset 图形槽位引起乱码；测试用贴图人不得作为 Gold 正式 NPC 提交。遇敌、捕捉教学、昼夜、自行车等是未来独立功能，不要为了地图收口开启。
- **验证限制**：TEST-231 用户认可 Route29 地图配色；并没有完整四 ROM/MAP、飞行地图专门的最终版配色、全部边界显示验收。旧导出 MAP 属 TEST-226，不能作为本轮空间证明。后续新增地图必须重复源码结构、连接可达边界、最新 MAP 及设备显示检查。

## P2-006 — 新增 Tileset 必须同时补齐两种 Palette 表（2026-10-27）

- 城都 Tileset ID 28 在 P2-005B 注册后，若 `MapPaletteSets` 少一行 8B 或 `MapPaletteAssignments` 少一行 96B，运行期可能越过表尾读到后续 `RoofPalettes` 等数据；图形显示异常不能只归咎于地图 Block 或 Header。
- P2-006 已给两表补齐对应城都行并加表长 `ASSERT`。这属于**确定的静态越界风险修复**，不是 P2-005D 花屏已经实机解决的证据。P2-005D 临时开启的 `$FC` 入口/B+SELECT 调试路径已撤销，禁止只为测试 Palette 将其直接恢复。
- 后续新增任意 Tileset 时，成套登记 Header/GFX/Blockset/Collision、Palette Sets、Tile Assignments 和 MAP 检查；城都第一次激活前先保证真实地图连接、碰撞、事件、Warp、存读档和 Fail-closed 活动槽位一致。

## ROM-5.62.211 / TEST-218 — 跨 Bank Kanto Header 指针迁移的调用约定

- `MapHeaderPointers` 原本在 ROM0，占 248 × 2 = 496B；移至扩展 Bank `$40` 时必须保持 248 项**次序、指针与地图 Header 所在原 Bank**不变。只搬运表的位置，不能连带改变 Kanto 地图编号、Warp/连接、存档镜像。
- `callab` 实际设置 `HL` 和 `B`，经 `Bankswitch` 后 `A` 用于切换新旧 ROM Bank，所以 **不能用 `A` 跨调用传入 wCurMap**。稳定传参是 `E=wCurMap`，目标例程读取 `E`，返回 `HL=HeaderPtr`；Farcall 返回后，`Bankswitch` 将 ROM Bank 恢复到 `SwitchToMapRomBank` 事先设置的地图 Bank，方可安全读取 `[HL]`。`BC` 不承诺保留。
- 104 提交参考包中的 `HOME-5.62.121` 曾因错误传 `A` 导致用户进入室内/Fly 花屏甚至死机；参考的是第 007 提交最终修正版 `HOME-5.62.122` 的 ABI 思路，不是失败试作。TEST-217 的 `LoadMapHeader` 尚无城都地区分支，不能原样照搬参考项目包含 `ResolveRegionMapHeader` 的调用点。
- 2MB 依赖 Bank `$7F:$7FFF` 的容量边界和 MBC3 可访问 Bank `$40`；不能仅凭 `BANK[$40]` 声称产物恰好为 2MB。扩 Bank 后可能改变浮动 ROMX 的排布。P1 正式红蓝 MAP 显示 ROM0 各余 824B，Bank `$40` 的表与查表例程位置均正确；独立测试红蓝 MAP 及 ROM 文件头仍待核验。

---

## TEST-217 / DOC-218 — Disable 旧状态与测试假阳性；不要错误扩大边界

- 成功 Transform 复制新招式后，原 Disable 以旧槽位标记继续存在会错误禁用新招式；正确的是仅在**成功路径**一次性清除**施术者** `w*DisabledMove` 与 `w*DisabledMoveNumber` 两字段，失败时保持状态，之后重新受到 Disable 仍生效。共享 Transform 内核同时覆盖手动与自动 Imposter；正常自动入场原本多已清状态，不必为不自然旧状态编造必要性。
- 测试程序若只检查 Disable 计时／槽位字段，然后马上写入新的被禁用招式编号，会覆盖编号残留而导致**假阳性**。TEST-217 16/17 两字段均为零才允许进入“旧状态清除成功”后续注入路径；用户录像主路径和故意破坏一字段的反例注入不是一回事。
- 正常宝可梦仅**第一槽**一招、且被禁用时，旧 `AnyMoveToSelect` / `SelectEnemyMove` 应回退 Struggle；TEST217.mp4 的 19、20 看到了双方 Struggle，未卡住。敌方异常数据“第 1 槽空、非空后槽唯一被禁用”的潜在无限重选不等于此项通过，也不是同回合 Transform 成功后的自然流程。
- TEST-217 21 使用真实 Disable 命中后，录像文字为 `Enemy Mew's Disable was disabled!`：它禁用的是复制后的 **Disable**，并没有禁用 Tackle。不能因为敌方随后能用 Tackle 就误判 Disable 失效，也不能宣称“禁用 Tackle 的后续选择”已实测。
- TEST-214 05/09 的 0 PP 非空招式仍可被野生敌人随机选中，07/14 同类风险未修；禁止为了稳定测试顺手改变正式敌方 AI。文档收口不得把此前待验条目自动全打勾，联机、MAP/Bank 和完整 ROM 构建证据分别保留。

---

# RPP Development Pitfalls

## TEST-216 — Transform 成功后必须清除施术者旧 Disable 槽位状态

- `Disable` 保存的是槽号与持续回合（`wPlayerDisabledMove` / `wEnemyDisabledMove`），另有 `w*DisabledMoveNumber` 供选中招式检查。Transform 会替换四个招式槽；如果成功后保留旧标记，旧槽里的新复制招式会被错误禁用。
- 只在 `TransformEffect_` 确认成功并完成复制后，清除 `H_WHOSETURN` 当前施术者的两个 Disable 字段。不要清目标侧状态；不要在失败分支清；不要在后续每回合清，以免后续新施加的 Disable 失效。
- 测试必须双向：玩家手动 Transform（第二次菜单路径）和敌方 Transform（自动续招路径）。敌方续招会绕过普通根行动状态检查，必须固定复制槽并观察下一回合 AI 对 Disable 槽的处理，不能只看当回合攻击动作。
- TEST-216 场景 16/17 直接注入确定的旧状态，并在成功后注入另一个槽位的新状态，隔离随机命中率；18 验证 Transform 失败时状态保留。夹具只在 `BATTLE_TEST_BUILD`，不改正式 AI 或 Disable 的随机选择规则。


## TEST-212 — 双向场景必须核实真实动作和身份位（待 ROM 验证）

- 只在测试 ROM 构造速度。玩家 `wPartyMon1Speed` 要先被 `LoadBattleMonFromParty` 复制，野战敌方 `wEnemyMonSpeed` 需在 `LoadEnemyMonData` 后、第一轮行动比较前设置。`03/04` 后手成功与 `06/07` 半无敌失败是独立测试，不能混为一种结果。
- 旧 TEST-212 以 Fly PP=0 + Splash 可用尝试避开双 Fly，**后续证据确认该假设不能保证野生 AI 不选 Fly**；参见下方 TEST-215 零 PP 测试夹具结论。
- EXT 复制按槽身份位操作：敌方槽 1 的高 nibble 是 `$20`；玩家槽 1～3 是低 nibble `0x0e`。玩家活动侧必须在载入战斗数据后再注入，否则 `LoadBattleMonFromParty` 可能覆盖。`13 E-EXT` 的回合边界 callback 先确认场景有效，再注入；是否在变身前保留必须用 ROM 复核。
- `15 AUTO-BIDIR` 使用真实训练师后备 Ditto 与 `SwitchEnemyMon`，只在本回合 TrainerAI 行动槽消费一次（Carry 跳过攻击），不在回合边界直接换人；这不代表 AI 自主决策换人。
- 敌方五个测试场景固定的复制槽号必须在 `IF DEF(BATTLE_TEST_BUILD)` 中，正式版及 Link 的随机非空槽逻辑不被影响。永远明确区分通过静态核对和用户实际运行验证。

This file is the persistent, Git-tracked record of repeatable development failures and prevention rules for this branch.

`RPP_PROJECT_CONTEXT/` is generated by RPP Mobile during export. Do not store durable project history only in that generated directory: a later export can replace it. When a reusable failure mode is discovered, add it here and summarize any version-specific details in the current handoff.

## ANIM-5.62.198 — Power Gem 轨迹、坐标与来源素材复用

- PC `PowerGemFunction3` 的 `BattleAnim_StepToTarget(A=8)` 为每帧 X+8/Y-4；198A 按固定目标 Y 钳位导致后段水平横飞，必须保持持续斜飞。PC 动画对象坐标已是 OAM 坐标域，不应再盲加 8/16 像素。
- 攻击方向的出生高度与发射向量要分别验收：198B 的敌方 `Y'=136-Y` 令石头升起过低；正式敌方使用 198A 的 `Y'=Y-40` 升起、悬停，再从同一点向左下发射；己方轨迹不受此修正影响。
- 复用图形须同时核对 Rock Throw 图块、四精灵拼接、VRAM 和 OBJ 调色板；图形一致不意味着坐标、运动与发射顺序自动一致。用户已认可 198C 录像的视觉效果，不能把源码检查冒充双 ROM 链接与 MAP 验证。

## ANIM-5.62.197 — EXT 多重追加效果与固定 Bank 余量

- 单一 `MoveEffectPointerTable` 效果字段不足以表达两个独立判定：EXT02 先复用攻击下降通用处理，再按完整 `wExtendedActiveMoveOrdinal` 执行独立混乱判定；保留效果字段，不允许普通低字节同号招式串入。
- Bank `$0F` 旧 195 MAP 仅余 7 字节，入口用 7 字节 `callab` 网关，主体在 `$3E`；**旧 MAP 不证明 197 已链接**。注意 `wMoveDidntMiss` 的替身命中标记及远调用可能改写 HL／A。
- 增加 stat-down 效果可能改变普通伤害反馈类型，EXT02 必须保留原动画的受击反馈和既有横震，不重引 194D。

# RPP Development Pitfalls

This file is the persistent, Git-tracked record of repeatable development failures and prevention rules for this branch.

`RPP_PROJECT_CONTEXT/` is generated by RPP Mobile during export. Do not store durable project history only in that generated directory: a later export can replace it. When a reusable failure mode is discovered, add it here and summarize any version-specific details in the current handoff.

## TRF-5.62.208 — Transform 同回合续执行必须沿用 Mimic 的返回约定

- `TransformEffect_` 本身负责判定与复制；只有**手动根行动**成功时，`TransformMoveFollowup_` 才安排一个复制招式。入场 Imposter 仍直接调用 `TransformEffect_`，不能走玩家选招或额外出招路径。
- `ResidualEffects1` 的 `JumpMoveEffect` 通过 `call _JumpMoveEffect` 留下临时返回地址。跨 Bank helper 要返回 `HL=CheckIfPlayerNeedsToChargeUp` / `CheckIfEnemyNeedsToChargeUp` 或对应 `Execute*MoveDone`；Bank-F 网关必须先 `pop bc` 丢弃该临时返回，再 `jp hl`。不要重新进入整段 ExecutePlayer/EnemyMove，否则会重跑状态检查、重复扣 PP 或制造第二个行动。
- `callab`/`Bankswitch` 不保证保留 `A` 与 flags，因此 `TransformEffect_` 成功/失败用 Carry 明确返回（共享自动入口会恢复调用前的 AF），follow-up 的续执行地址通过 `HL` 返回。任何新跨 Bank 路径都要复核实际 Bankswitch ABI，不能只看 `call` 外观。
- 玩家选招后必须用 `GetCurrentMove` 重新装载当前招式数据，使 `wPlayerMoveNum`、效果、威力和 EXT sidecar ordinal 对应新槽；测试构建还必须同步 `wTestBattlePlayerSelectedMove`。敌方/Link 路径设置正确的 `w*MoveListIndex` 与 `w*SelectedMove` 后再加载数据。根招历史 `wPlayerLastSelectedMove` / `wEnemyLastSelectedMove` 不应被子招覆盖；否则 Mirror Move/Metronome 语义会改变。
- 本版静态实现不代表 ROM 已链接或联机已验证。至少检查：成功选择并执行复制招式、失败不续执行、Transform PP 与子招临时 PP 分别扣一次、EXT 身份、目标 Fly/Dig、动画 ON/OFF 与异常全空招式列表回退。

## MOVE-5.62.187 派生招式身份与临时测试 SECTION 放置（185～187 同组）

- **Mimic 和 Mirror Move / Metronome 的身份生命周期不同**：前者复制后会替换使用者的战斗临时四槽及 sidecar；后两者只在当前执行子招的 `wExtendedActiveMoveOrdinal` 生效。绝不能仅凭子招低字节等于旧招 ID 就重解为普通招，也不能把 Mirror/Metronome 的临时身份写回 Party/SRAM。
- **记录根招与执行派生子招不能混用**：Mirror Move 需要对手最后一条可执行根招的低字节及对应扩展身份；记录时按当前行动方的真实槽验证，临时子招重载须走已解析 ordinal 的数据完成器，不能再调用根槽解析覆盖其身份。子招 PP、NZ 退出语义与 Mirror Move 伤害标志必须按现有调用约定保护。多层嵌套／换人旧记忆仍待独立游戏测试。
- **临时测试帮助例程必须放在安全 SECTION 边界**：原 186T 在 `main.asm` 的固定地图结构中途 `INCLUDE` 自带 `SECTION "...", ROMX` 的脚本，造成后续玉虹大厦地图数据可能进入错误 Bank，用户实际遇到满屏乱码；用户经 186T-003 修复后复测地图恢复。测试辅助 `SECTION` 应在 `main.asm` 末尾安全位置或明确独立段，禁止插入固定地图的头、对象、地块等连续数据之间。补丁 apply/check 通过**不能**证明 Bank 布局正确。
- **挥指池包含身份而不只是字节**：旧普通池 1..250 排除 Metronome/Struggle，新增 EXT01..40 必须作为独立身份抽样；187T 强制 EXT07 的双向实测证明执行主路径，不证明随机数均匀、链接战 PRNG、全部扩展效果或真随机概率。

## MOVE-5.62.179 TM/HM／教学师“已学”检查不能只比招式低字节

- 原 `CheckIfMoveIsKnown` 只逐槽比较 `wMoveNum` 与单字节 Move ID，会把扩展 ordinal 14 误判成普通剑舞、扩展 ordinal 7 误判成普通火焰拳。对普通招式的已学判断，必须同时核对当前 Party 成员的每槽 sidecar 位；扩展身份碰撞后**继续扫描其它槽**，不能立刻报告已学或直接结束。
- `wExtendedPartyMoveFlags` 为逐 Party 成员的四位 mask，每前进一槽同步右移一位；新代码取 Party 索引构造地址时不要破坏调用方寄存器，且要在「已学／未学」分支上保持原 Carry 协议。学招流程、收费及可学性判断各有自己的约束，修复共用判重不代表其它路径已验收。
- 临时授招 NPC／地图脚本只在可撤销的 T 测试补丁中存在；正式提交必须确认这些临时改动不在工作区里。浮动 ROMX SECTION 可能重排，MAP slack 为 0 既不能独立证明溢出，也不能代替重新链接。

## MOVE-5.62.178 学习提示名称需共用完整身份和确定的起始指针

- 177T 临时地区扩展学招实现单独复制了 172 的名称准备过程，漏写 `ld de,wcd6d`，导致学招提示显示 `t!`，而战斗／详情无异常。加载器返回时 `DE` 已移动到名称尾部，不能直接送 `CopyStringToCF4B`；普通招和扩展招统一将最终名称缓冲指针归一化。
- 普通压缩学习表和地区独立等级表格式不同，应分别解析后将候选 `(D=低字节,E=扩展序号)` 交给一个共享授招入口；已学比较同时检查槽内身份位。`callba` 会占用 `B/HL` 并破坏 `A`，调用方必须保护压缩迭代器、地区表游标及 `DE`；公共端要保存原寄存器并在任何返回（已学、无效、拒绝／完成）清理临时扩展 ordinal。
- 不要为临时测试入口在正式主路径上再次复制已学判断、提示名称和 `predef LearnMove`。共享函数是代码固化，不意味着未实测的特殊招式、回忆师或其他外围系统已验收。

## MOVE-5.62.177 地区形态普通招式判重也必须核对 sidecar

- 普通升级／回忆已在 176 读取 `wExtendedPartyMoveFlags`，但地区形态分别走 `RegionalFormTryLearnLevelMove`／`RegionalFormPrepareRelearnableMoveList` 的独立扫描。**不能因为候选来自普通一字节地区学习表，就只 `cp` 技能低字节来判断“已学会”**：扩展 ordinal 1 与普通 ID 1 同字节，必须额外确认对应槽的扩展位为零。
- 升级流程的 `D` 保存待学普通技能 ID，重新构造 `wExtendedPartyMoveFlags + wWhichPokemon` 地址时必须保护 DE；回忆流程在每个候选开始时重新初始化四槽 mask 位迭代，且保持当前等级、候选计数与 ROM 学习表指针原有的栈配平。不要把 `wExtendedActiveMoveOrdinal` 的 NPC 临时用途当成战斗状态迁移设计。
- 173 正式版清理了用于测试的技能获取／回忆来源；要验证同编号过滤必须单独创造可撤销测试条件，而不是把空列表当成通过。静态源码、逻辑枚举与 MAP 余量都不是实际 ROM/用户验收。

## 战斗 PP 道具成功退出与队伍菜单结果文字（TEXT-5.62.165）

- **不要让一次成功的战斗道具操作重入连续选择**：`ItemUsePPRestore` 成功时已经扣除道具并设置 `wActionResultOrTookBattleTurn`；如果因背包尚有库存进入下一轮选择，随后取消可能覆盖这个结果。保留场外连续使用，战斗中只在成功后走已存在的结束出口；未使用／无效果与取消仍按原失败路径处理。用户报告 163 相关回归无异常，但极端组合仍需按需验收。
- **连续使用升级道具返回队伍列表须重绘覆盖区域**：升级的 `PrintStatsBox` 覆盖了队伍图块；只用 `GoBackToPartyMenu` 可能遗留能力值窗口的两条竖边框。`ItemUseMedicine .returnToParty` 使用 `GoBackToPartyMenuClean` 重建底图，**不能错误地删除底部正常的 `Use item on which Pokémon?` 提示**。
- **文字延迟与画面传输是两个独立开关**：`RedrawPartyMenu_` 的 `wd730` bit6 会关闭逐字延迟，`H_AUTOBGTRANSFERENABLED = 0` 则可能让延迟执行后仍整句一次显示。只对 `$F0`～`$F8` 道具结果提示解除延迟并在 `PrintText` 前允许 BG 更新；固定菜单文字仍即时输出，退出时恢复 `wd730` 原值。用户已验证升级糖果的 Fast／Normal／Slow 三档及先消息后能力面板的顺序；不要外推成所有物品文本已专项实测。

## Cross-bank calls and register lifetime

- `CALLBA`/bank-switch wrappers must not be assumed to preserve `A`, `BC`, or `HL` unless the exact adapter proves it. Bank restore can consume `A`, and `CALLBA` itself uses `HL` for the far target address.
- `EVO-5.62.271` passed a Party-menu tilemap pointer through `HL` across `CALLBA`. The helper then treated the far target address as the UI destination, so `Able`/`Not able`/`LvXX+` disappeared and writes could hit ROM/MBC control addresses, disturbing the active bank. Pass such pointers in a verified register or save/restore them explicitly.
- The wild/fishing producer work already proved the same class of ABI issue: do not return critical form/source identity through `A` across `CALLBA`; protect live `BC`/`HL` when required.

## Intro SRAM checksum vs. VBlank audio SRAM bank switching (INT-5.62.133)

- At boot, `LoadStartupMusicOption` reads the saved settings using a short interrupt-disabled SRAM Bank 1 section; the later intro save gate scans thousands of bytes and can be interrupted. The audio update calls `OpenSRAMForSound`, selecting SRAM Bank 0. Checking Bank 1 without a guard can therefore falsely report no Continue despite a valid save.
- When reading Bank 1 over many frames, guard the whole name/checksum check with `wHaltAudio=1` and **restore its previous value on every exit**, as `IntroHasContinueSave` now does. Do not assume a single initial `MBC1SRamBank` write persists across VBlank. Ensure SRAM mode and enable are restored, and return Carry unchanged to the distant caller.
- Compare the intended Continue predicate with the main menu's `CheckForPlayerNameInSRAM` and `LoadSAV` path. The intro gate is read-only and does not replace actual save validation/loading at the menu. Code inspection and patch checks alone are not runtime validation.

## WRAM scratch and bank boundaries

- Unnamed WRAM is not automatically free. Check symbols, raw address spans, string/buffer copies, unions, stack use, and WRAM-bank lifetime before borrowing scratch.
- `wEnemyMon` begins at `$CFE5`; only 27 bytes remain before `$D000`. On CGB, `$D000+` is banked WRAM. Never copy an arbitrarily long evolution/learnset block into `wEnemyMon` just because battle code is inactive.
- `EVO-5.62.273` initially copied the 30-byte maximum stock evolution block into `wEnemyMon`. `EVO-5.62.27` replaced this with a byte-stream reader using the existing two-byte evolution stream pointer plus one-byte `wBuffer` scratch.
- Do not `push` values, change `rSVBK`, then `pop` unless the stack is proven to refer to the same physical WRAM bank throughout.
- Party gender palette bank-safety rule (ICO-5.62.73): `wPlayerGender` lives in WRAM bank 1, but `SetPal_PartyMenu` runs with bank 2 selected and the stack is at `$DFFF` in banked WRAM. Never `ret`/`pop`/`call` while bank 1 is temporarily selected; restore the caller's bank entirely through registers first, or the Party HP BG palette writes may go to the wrong bank (male screenshot: grey HP bars). Keep Party icon OBJ palette 0 distinct from BG HP color palettes 1/2/3.

## RGBDS labels, symbols, and old failures

- RGBDS local labels belong to the nearest preceding global label. Grepping only for a `.local` spelling does not prove scope correctness.
- **Hyper Voice 局部标签复核（ANIM-5.62.74）**：源分支早期曾把两个 `.draw` 放入 `PlayRubyHyperVoiceAnimation` 的同一全局作用域，导致 RGBDS `already defined`。当前以 `.drawWaveLayout`、`.drawImpactLayout` 区分；新改动须按全局标签作用域查重，同时检查 INCLUDE 路径，而不能只检查文件 INCLUDE 次数。
- Previously seen: `'UpdateMapNameSign.gameCorner' already defined at main.asm(2892)`. Check global/local ownership before introducing similarly named labels.
- Previously seen: `engine/menu/main_menu.asm(440): Unknown symbol "PrintNumOwnedMons"`. Run symbol/reference completeness checks after relocation or deletion.
- **DEX-5.62.118 / S4-001 failed link (`RegionalDexOwnedAction.missing`)**: inserting the global `RegionalDexOwnedSlotAction:` between `jr nc,.missing` and `.missing` silently changed the latter local label owner. S4-002 keeps the slot entry under `RegionalDexOwnedAction.slot` and calls it by a fully qualified local label. Before delivery, resolve every new/modified local branch against the *nearest global label*, including targets below the insertion point; token-presence grep and `git apply` replay are insufficient.
- **S4-001 additional static fault**: `callba IsPokemonBitSet` overwrote HL even though that function takes its bitfield pointer in HL. S4-002 invokes `FlagActionPredef` with the bitfield address and dex bit index explicitly. Review all `callab`/`callba` argument registers before a cross-bank call.
- If changing vertical shake behavior, review `.StageBlankBG0TopRowForEnemyFeedback`; Iron Tail/Steel Wing previously left display residue around this path.

## Text command boundaries after inline numbers (DEX-5.62.131)

- `TX_NUM` 是顶层文本命令（由 `TextCommandProcessor` 派发），结束后会回到“读取下一条顶层命令”的状态；`para`／`done` 的 `$51`／`$57` 则是正在进行的 `PlaceString` **字符串内**控制码。二者不能在 `TX_NUM` 后直接相接。
- `DEX-5.62.130` 地区研究页曾显示 `Seen: 0/42` 后卡住：紧随数字的 `para` 被误当作顶层命令；结尾的 `done` 也存在同样错误。`DEX-5.62.131` 在这两处先写 `text ""`（生成 `$00` 顶层文本入口）再写 `para`／`done`；它重新进入字符串解析，不需要改统计逻辑。静态修复已完成，但**该版本的修复后实机表现仍待用户确认**。
- 每次使用 `TX_NUM`、`TX_RAM` 等可结束字符串处理的宏时，核对后续是顶层命令还是字符串内控制符；使用已有原生文本宏写法，不把源码逐行顺序误认为解释器状态连续。字节增量及 MAP 余量最终以用户运行链接器结果为准。

## Regional sprites require live data references (FORM-5.62.111)

- Adding `pic/bmon/*_hisui.png` and matching back PNGs does not register a usable form. Verify the entire chain: `FORM_*` + marker → 16-byte `RegionalFormDescriptors` record → full `MonBaseStats` header (including `.pic` size, both sprite pointers and `BANK(...)`) → independent graphics `INCBIN` → form-producing encounter/party logic. Without this chain, the PNGs are inert files and must not be called an in-game feature.
- Bind wild forms by map and exact slot only after verifying both Normal/Hard encounter tables and `data/wild_mons.asm` map mapping (Safari West uses `ZoneMons3`, not East). Keep stock and Alolan assets and descriptors intact. A source-only review cannot certify bank capacity or runtime graphics.
- `regional_form_guard` 的第四参须引用该普通物种在 `data/baseStats/*.asm` 声明的 `*_CATCH_RATE` 常量。新增描述符前逐一核查符号是否已定义；未定义时保持原 `db` 数值，补同值 `EQU`，不可删掉防冲突断言。通过断言只说明 marker 与普通捕获率没有冲突，**不代表新地区形态捕获率已经定稿**。
- `ANIM-5.62.111` 新增九种地区形态的全部数值、招式、进化、调色板、图鉴及遭遇配置均为占位；正式调整须后续统一处理，不在没有 ROM／实机验收时把表驱动数据登记误称为正式定稿。


## 历史 PNG 与 PAL 成套恢复（ANIM-5.62.113）

- **先比对图片的真实身份，再迁移颜色**：正背 PNG 的文件名一致不代表像素相同。保留原始提交中的图片与 PAL 对应关系，按当前 PNG 的 Git Blob／像素证明它来自旧版的换图前或换图后，避免把另一版本验证过的 PAL 错套到已恢复的图片上；普通与地区形态独立核对。
- **逐组最小更新**：只有当前 RGB555 与匹配图片的旧版已验证 PAL 不一致时才修改；分别检查普通与异色，已相同的组原样保留。修复仙子伊布（普通／异色）、多边兽Ⅱ、波克基古、自爆磁怪（普通）及 8 种首批地区形态（普通／异色），累计 12 种、21 组 PAL；不复制未变的值，不动 PNG／Species/Form。
- **蛇纹熊特例**：旧版替换前四张普通 Zigzagoon／Linoone 图片配棕色系；旧版替换后的图片对应当前 Galar Zigzagoon／Linoone，配紫红／灰色系。只恢复**伽勒尔**形态旧 PAL，不改普通形态；PC18 的 18 组源 `.pal` 也不批量覆盖。伽勒尔呆呆王未找到该旧版同图成套 PAL，不凭相似配色臆造“已验证”。
- **审查边界**：用户确认配色观感可以标记视觉方案定版；源码／符号／补丁检查不等于已测试所有 ROM、前后图、异色战斗／图鉴或读取存档路径。需要代码变动时应另起版本并复核 PAL 表排列、RGB 0～31、原有 100755／100644 文件权限。

## Substitute boundary and derived move identity (MOVE-5.62.147)

- In shared `AttackSubstitute`, `SUB` sets the zero flag when damage exactly equals the Substitute HP; `ret nc` alone misses this break. Check both zero and borrow before retaining a Substitute. Regression-test both attackers and multi-hit moves.
- In automated Test Battles, `GetCurrentMoveID` can return the root test move while Metronome/Mirror Move have already selected a derived move. Use `GetStatSideEffectMoveID` consistently for derived-move probability and type-immunity decisions. That helper lives in Bank `$3E`; Bank `$0F` callers must use `callab` and preserve any return value in `DE`, since `Bankswitch` clobbers `A/BC/HL`.
- **MOVE-5.62.148 Draining Kiss Substitute 实伤**：共享 `AttackSubstitute` 击破替身后会清除吸血效果，且保留攻击预计算 `wDamage`。Draining Kiss 击破替身时通过余下的替身 HP 与 `wDamage` 还原替身受击前 HP，只为本招保留回复效果并将其回复依据设置为实际被替身吸收的伤害；未击破时原伤害本就小于替身 HP，无需额外处理。其他 Absorb/Mega Drain/Giga Drain 等吸收招式仍保持原规则。静态检查不代表 ROM 实测。
- **战斗多段替身承伤文本**：`AttackSubstitute` 会对每段分别执行，不能无条件打印 `SubstituteTookDamageText`。首击时 `AttackingMultipleTimes` 尚未设置，需按三种多段 effect 识别；后续用对应 `wPlayerNumAttacksLeft`／`wEnemyNumAttacksLeft` 判断最后一击。任何一段会击破替身时，先显示一次 `SubstituteTookDamageText`，再显示 `SubstituteBrokeText`；若替身整招未破，只在最后一击显示一次承伤文本。通用 Critical／效果相性与 Hit-X-Times 提示已由其他路径分别延迟／汇总；Rage 增攻与双针中毒属于逐击效果，不要一概延迟。回归需覆盖玩家与敌方调用方向，不要求精确 HP。

## ROM bank placement

- **ANIM-5.62.111 地区形态 bank $34 拥塞**：撤销地区形态提交后的 5.62.110 自带 `patches/rppred.map` 显示 bank #52（`$34`）仅剩 `$37` 字节。新增 9 组完整形态资料与 9 条描述符不可直接追加至 `$34`；链接器先报 `Slot Machine Tiles 2` 无法放置只是受害段。
- **按 map 迁移、保持 bank-aware ABI**：`Battle Type Effectiveness`（`$274`）、`Slot Machine Tiles 2`（`$180`）、`Poke Flute Party Wake`（`$68`）、`Fly Town Map Route20 Classifier`（`$DA`）已有 `callab`/`callba`/`BANK(...)` 调用约定，候选改为固定 `$30`；不要把 `RegionalFormDescriptors` 和扩展头数据拆开，现有描述符仅保存同 bank 16 位指针。
- **实际链接是最终验收**：旧 map 的空余字节和手工计算不能代替 `make map`，且 Red/Hard 都要复测。构建环境未安装 `.rgbds-version` 要求的 RGBDS 0.5.2 时必须标记为未编译，不能先做正式提交。


- Treat fixed Bank `$03` and `$34` as effectively frozen for new body logic. Keep only minimal hooks there and place larger new helpers in floating/roomy ROMX sections.
- A linker error naming the section that finally fails to place does not prove that section caused the growth. Find the section that actually expanded first.
- MAP slack is advisory, especially with floating sections; the linker result is the final authority.

- **自伤目标与 HL 前置条件**：`ApplyDamageToPlayerPokemon`/`ApplyDamageToEnemyPokemon` 的正常入口会检查目标替身，但混乱与跳踢落空反伤是行动者自身伤害，不应按对侧目标路由进入共享 `AttackSubstitute`。直接落入 `.realHP` 时，内部 `[hld]` 读取的是伤害低字节，**必须先设置 `HL=wDamage+1`**；错误的入口曾让自伤变成零伤害或错误秒杀。`callab/jpab` 后 A/BC/HL 的保存不能假定，需要在正确 Bank 内重设指针。与之无关的来袭伤害依旧走正常替身门控。静态证明不等于 Normal/Hard 构建通过。

## Substitute damage and drain effects (MOVE-5.62.148)

- `AttackSubstitute` treats exact-zero HP as a real Substitute break; check the equality boundary, not just overkill. The shared break path can clear the drain effect even when a move-specific rule must keep it.
- For Draining Kiss only, use `min(calculated_damage, substitute_hp_before_hit)` as actual Substitute HP loss, then apply its 75% drain (minimum 1 HP) even if Substitute breaks. Keep other drain moves on their existing 50% path; do not generalize move-specific behavior into the common routine.
- Review and numerical simulation are not ROM/link or in-game validation; preserve that distinction in `TODO.md`.

## Shared state and semantic aliases

- A historical status bit can have more than one meaning. `Transformed` was also borrowed by capture DV-preservation logic; treating it as proof that the Transform palette cache was valid caused the first-capture Pokédex/nickname black block. Cache validity now has its own state.
- Preserve established producer/consumer lifetime contracts unless a real bug is demonstrated. Do not replace proven scratch aliases merely to make the code look cleaner.

## Item-use eligibility and UI return flow

- Do not play a success/use sound or consume an item before all eligibility checks have passed. `EVO-5.62.27` now rejects both a non-matching evolution stone and a matching-but-under-level stone before `SFX_HEAL_AILMENT`.
- A failed evolution-stone selection is not an exit from the item workflow. After the failure text, return with `GoBackToPartyMenu` so the cursor/session stays in the Party selector; only explicit cancel or successful evolution leaves that selector.
- `wWhichPokemon` is not stable across Party redraws: `RedrawPartyMenu` iterates every Party member and leaves it on the last Party slot. During `ITEM-5.62.28` development, reusing that clobbered value as a Bag slot during repeat medicine use made later uses decrement an unrelated Bag entry and could exit when that unrelated stack reached zero. Preserve the Bag slot explicitly across redraws before calling `RemoveUsedItem` again.
- Do not add a long fixed post-animation delay to a repeatable Party-item loop unless the interaction truly needs it. Field medicine already has an explicit button wait after the HP/status animation; repeating the legacy 50-frame delay on every use made the continuous flow feel stalled.
- `MoveSelectionMenu` persists its zero-based cursor in `wPlayerMoveListIndex`, but persistence alone does not restore the cursor. The menu initializer must also load that value into `wCurrentMenuItem`; the PP-item move-menu path originally forced `wCurrentMenuItem` to 1 every time, so repeated PP use visibly jumped back to the first move despite preserving `wPlayerMoveListIndex`. Clear the saved index only when entering the move submenu for a newly selected Pokémon.
- For repeated one-move PP item use, display the question only on first opening a Pokémon's move submenu. After success/denial, print a non-blocking (`done`) result and reopen move selection directly; replaying the question immediately erases the result and visually flashes the textbox. The 4-move frame is six tiles high: with the bottom message frame starting at row 12, position it at row 6 (not the overlapping row 7 or the unnecessarily high row 5).
- Party move PP bytes store current PP in the lower six bits and the PP Up count in the upper two. Any full-PP/no-effect comparison must mask with `%00111111` first; `ITEM-5.62.28` applies this to Max Ether/Max Elixir so a full move with PP Ups is not falsely treated as restored.
- PP Up sets the one-use flag through `wUsingPPUp`, which is an exact WRAM alias of `wd11e` at `$D121` (see `wram.asm`); assigning either symbol writes the same byte. Do not flag the legacy `ld [wd11e],a` sequence as a missing flag without checking symbol aliases and the complete call path. `MENU-5.62.31` uses the semantic alias name in this one call site without changing the stored address or calculation.
- TM/HM `wTempMoveNameBuffer` aliases `wLearnMoveMonName` (`$D039`); `LearnMove` overwrites this temporary. When retrying the Party selector after abandoning teaching, reconstruct the original move name from `wMoveNum` rather than trusting the scratch buffer.
- `RedrawPartyMenu` does not erase overlaid move/TM window borders on its own. A light return from such a window should clear the tilemap while auto BG transfer is disabled, then redraw the Party before re-enabling transfer. Do not replace the initial Bag→Party icon-graphics load or Party→Bag graphics restore with a light return.

## Fishing entry, retry and dialogue contracts (FIS-5.62.90)

- **Result routing:** `wRodResponse=0` means no bite and may offer another cast; `1` enters battle; `2` reports no fish and exits. Keep the original rod encounter data, sounds and battle entry. Land setup waits 48 frames and retains the 84-frame fishing pose; Surf result uses a 94-frame delay without land fishing sprite/OAM.
- **Window lifetime:** the original fishing-result `prompt` handles the A/B confirmation. `CheckRepeatFishingRod` uses the existing visible textbox for `PrintTextAndYesNoChoice`, repeats Yes in a non-recursive loop, and closes once on No/bite/no retry/error. Do not reintroduce `Text2_EnterTheText` / `DisplayTextIDInit` into the first pass or close/recreate the textbox between consecutive Yes casts. The perceived delay between the no-bite A/B confirmation and the next question has not been proven eliminated.
- **Redraw guard:** a retry sets `wRepeatFishingRod` bit7 only while calling `UseItem`; `FishingInit` skips `ItemUseReloadOverworldData` for this synchronous handoff. Clear the marker on rejected uses. Ordinary BAG entry must still redraw, and the runtime-only marker is not the saved last-rod value.
- **SELECT routing:** land SELECT checks the refreshed facing tile via `GetTileAndCoordsInFrontOfPlayer` / `IsNextTileShoreOrWater`; a non-water tile still uses the bicycle path. Surf SELECT does not require a facing-tile test. Consume the shortcut's button state to prevent double actions. Persist the last deliberately used BAG rod in reserved save bytes `wLastUsedFishingRod` and `wLastUsedFishingRodMagic` (`$a7`); validate old-save data, rod ID and Bag ownership before casting.
- **BAG vs shortcut:** a deliberate Surf BAG item use normally has `wPseudoItemID=0`; SELECT and retry use the matching rod ID. `CheckFishingEligibleR2` accepts both legal values for Surf and keeps the original land-water validator. BAG switching updates the saved last rod, but repeated and SELECT casts do not.
- **Repeat dialogues:** the Vermilion, Route 12 and Fuchsia rod givers replace only the post-gift `TX_FAR` text with shared Bank $3B teaching. Safari Secret House HM03 uses a different post-gift `TX_FAR` target with the original Surf explanation and new fishing guidance. Leave first-gift, refusal, Bag-full and `EVENT_GOT_HM03` checks/award intact; never include `ResetEvent EVENT_GOT_HM03` test-only code.
- **Surf bite feedback:** only a bite applies 10 Y-coordinate toggles separated by 3-frame delays and then `predef EmotionBubble`, without loading a land rod pose, altering the Surf state or reserving fishing OAM slots. Even toggles restore the original Y. Missing fish and no-bite display only their result text.
- **Test boundaries:** user reports normal BAG/shore/Surf rod switching and retry behavior, and approves Surf bobbing. Full-Bag gift, individual Surf mounts, unusual saves, BG/OAM stress and the remaining A/B question-transition delay are not certified by these reports. Static source inspection does not replace ROM execution.

## Low-HP warning / battle SFX timing (VTA-5.62.43, unresolved)

- In the shared battle audio path, `WaitForSoundToFinish` may return early during low-HP `Danger`; `PlayApplyingAttackSound` can therefore begin a normal hit SFX while a custom animation tail is still sounding. Review Volt Tackle and Spark first, then other recently imported animations. This is a potential cross-move overlap, not independently confirmed runtime failure for each move.
- Compare normal vs red HP for both users and target-hit feedback. Keep the low-HP alarm audible; do not add unbounded waits or alter the audio engine during the VTA-5.62.43 animation-only integration.

## Party icon mapping columns and whitespace-only closeout (ICO-5.62.59)

- `data/mon_party_sprites.asm` is a two-Pokémon-per-row lookup (`db FIRST, SECOND ;SpeciesA/SpeciesB`). When adding or cleaning rows, follow a **single consistent column layout across the entire `MonPartyData` table**: start each first constant at the same column, align the first comma, start each second constant at the same column, and align the semicolon that starts each species comment. Use the established indentation and padding; do not let long `SPRITE_*` names shift separators or comments to new columns.
- Current table uses a tab before `db`, a 22-character field for each constant, one space after the comma, and two spaces before the aligned `;` comment. For example:

```asm
	db SPRITE_BULBASAUR_GS   , SPRITE_BULBASAUR_GS     ;Bulbasaur/Ivysaur
	db SPRITE_PIKACHU_YELLOW , SPRITE_PIKACHU_YELLOW   ;Pikachu/Raichu
```

- A formatting-only cleanup must not change the icon class names, order of the 208 one-byte mappings, `MonPartyData` length guard, or species-comment content. Verify parsed `(first, second, comment)` tuples before and after, and check that all first commas, second-column starts, and comment semicolons line up. Preserve the original `100755`/`100644` file modes. Do not blend whitespace cleanup with an untested icon feature.
- This rule exists because earlier icon import patches mixed compact legacy rows with increasingly padded imported rows, making the mapping hard to scan. Record the lasting prevention rule **here** rather than only in generated `RPP_PROJECT_CONTEXT/` handoff files.

## Gen I / Yellow / Gold Party icon deduplication before adding classes (ICO-5.62.62)

- **Do not import an icon just because the Gen I and Gen II labels or PNG colours differ.** Compare **both 16×16 animation frames** as the game actually renders them, not only the source sprite sheet, a name, or one screenshot. Reconstruct Gen I's horizontal OAM mirror (e.g., symmetric classes and Yellow Pikachu), preserve asymmetric tiles for special classes, and account for frame-order reversal. Separately compare grayscale source pixels, non-background silhouette, palette-only re-indexing and the active in-game palette; “same-looking” does not automatically mean pixel-identical.
- Confirmed with the user-supplied original RPP, Yellow, and Gold assets (11 Gen I/Yellow references × 38 Gold icons = 418 pair comparisons): **`MON` / Gold `MONSTER` are exact two-frame duplicates with their order reversed; `SNAKE` / Gold `SERPENT` are exact two-frame duplicates; `QUADRUPED` / Gold `EQUINE` are exact two-frame duplicates.** Reuse existing RPP classes instead of adding another class for these. Check frame order before switching assets or ID mappings.
- Gen I `FAIRY` and Gold `CLEFAIRY` **share exactly one rendered frame**, but their other frames are not identical. They should be classified as *near duplicates*, not as two-frame exact copies or purely a palette recolor. Unless an independently justified visual improvement is needed, reuse `FAIRY` for Clefairy-family and Togepi rather than recreating `CLEFAIRY`. This was the issue caught and corrected during the 5.62.62 drafts.
- Similar subjects are **not necessarily duplicates**: `HELIX` vs Gold `SHELL`, `GRASS` vs Gold `ODDISH`, and `WATER` vs Gold `FISH` differ in their graphics; they can coexist when species distribution clearly improves. Keep existing Gen I/Yellow categories where distinctive; avoid blanket remapping an entire broad family when only a narrow subset warrants a new icon.
- **Mandatory pre-import checklist:** (1) enumerate **all currently used** RPP icon IDs/assets, including previously imported Gen II classes, not only the first 10; (2) restore two *displayed* frames, their mirroring and order; (3) compare raw pixels, palette-normalized pixels and silhouettes; (4) label each candidate `two-frame duplicate`, `partial-frame reuse / visually close`, or `distinct`; (5) check the actual 208 species mapping and whether an icon is already usable without a new ROM class; (6) only if distinct and useful, add the two-frame PNG, constant, banked pointer, per-species mapping and minimum targeted runtime tests; (7) check ROM Bank placement, count of pointers, 104 mapping rows / 208 IDs, and the table's original fixed columns and file modes. **Never merge unverified graphics/layout changes into a closeout-only patch.**
- Keep the detailed review artifacts outside the game code as references (`一代二代队伍小图标_重复与近似核查.md`, `gen1_gold_icons_similarity.csv`, `gen1_gold_icon_side_by_side.png`). The durable checklist and confirmed examples belong in **this root file**, not only in generated `RPP_PROJECT_CONTEXT/` exports or an AI conversation.

## Formal closeout discipline

- Test-only data, re-arm logic, temporary species/evolution edits, and intermediate version suffixes must be removed before a formal version.
- Keep the real game version changing in test builds so the user can confirm the patch is applied, but keep source comments on the formal feature version rather than rewriting comments for every test suffix.
- Before delivery: static symbol/label/bank/register review, `git diff --check`, incremental `git apply --check`, actual apply, reverse-check, and file-mode comparison. Do not compile the user's project unless explicitly requested.


## Regional-form Pokédex metrics: inherit when identical (ANIM-5.62.112)

- Always compare a regional form against **the actual stock Pokédex feet/inches and tenths-of-pound values**, not just unrounded metric conversions. When public metric values match but the stored stock weight differs by 0.1 lb, first check whether the stock Pokédex value needs correction (notably Galarian Linoone versus regular Linoone).
- In `data/regional_forms.asm`, descriptor `db 0` / `dw 0` means full stock-data inheritance. An allocated metrics record uses `db 0,0` to inherit stock height and `dw 0` to inherit stock weight **independently**; only write a nonzero field when it actually differs. Do not allocate redundant 4-byte metric records for fully identical forms.
- Verify form identities via `Species + Form`, and treat special custom mappings (`PERSIAN + FORM_GALAR` for Perrserker; `WEAVILE + FORM_HISUI` for Sneasler) as their source Pokémon's measurements, not those of ordinary Persian / Weavile. Compare with Polished Crystal body data and Bulbapedia display values when the former lacks a form.
- Keep metric inheritance cleanup separate from unresolved battle-stats / evolution / learnset placeholder work. Validate all descriptors and in-bank symbols, all effective display values, patch apply/reverse checks and file modes. Runtime ROM/link/map/saves remain user-side acceptance work under the current project rules.

## Wild HUD Owned identity and far-call flags (DEX-5.62.120)

- For wild enemy HUD, `wEnemyMonForm` can change after Transform. Use unchanged `wEnemyMonSpecies2` plus the per-encounter latched `wWildEncounterFormMarker`; resolve a nonzero marker with `RegionalFormGetFormBySpeciesMarker`. Restore original D (species) after that descriptor lookup, which returns the form in D.
- Cross-bank `callab`/`callba` return through `Bankswitch`: the return A is replaced with the saved bank, but the Owned test's Z flag survives. Branch on Z **immediately after the far call** (before `ld`/`and` instructions that would change flags); do not interpret A as the boolean return.
- Repaint the small HUD marker cell on both outcomes so previously owned wild enemies cannot leave a stale ball when the next form is unowned. Do not replace the existing small `$E9` tile or borrow the list's three-state palette logic.


## Pokédex facing switch: do not publish a half-uploaded sprite (DEX-5.62.124)

- `vFrontPic` is overwritten in multiple VBlanks (49 tiles). Whitening BG palette 0 and then calling `RunPaletteCommand` / `RegionalFormOverridePokedexPalette` **before** tile upload completes can prematurely expose partially replaced tile graphics, seen as broken frames on SELECT/front-back and cross-species switching.
- Keep one `PokedexData_RenderSwitchedEntry` path for SELECT, START, UP/DOWN. Prepare text offscreen; white the picture-only palette and wait until the palette consumer has committed it; finish `PokedexData_LoadFacingPic`/tile upload; **only then** construct and commit the new PAL and prepared BG page. A brief white picture curtain is not the same as fragmented graphics, and is not evidence that VRAM double buffering was implemented.
- The facing preference is one runtime WRAMX byte (bit0 facing, bit7 internal-only initial-load gate). Never reuse shared CD37 or redirect ordinary battle/evolution/capture front-sprite loads. Record tested and untested transitions separately.


## External capture Pokédex input vs internal info viewer (DEX-5.62.128)

- The external one-shot `ShowPokedexData` description uses `TextCommandProcessor` and its embedded `page` A/B wait. Appending an extra SELECT loop *after* it cannot intercept input already consumed by that text engine. Redirecting its whole render entry on SELECT also clears/repaints the whole screen, as seen in the abandoned 125/126 capture-view prototypes.
- Per user decision, the 128 external first-capture page deliberately uses only the original description A/B/front-image path. **Never reintroduce** the external `PokedexData_ExternalPageInput` / `ExternalAdvanceToBack` helpers or a temporary facing hook in HOME unless a later explicit request changes the requirement. The separate 121 per-form first-capture unlock and real captured-form header must survive the rollback.
- Party and Box share a **different** `StatusScreen` with a private temporary facing flag and 49-tile staged upload; do not delete its state, copy loop or VBlank ordering when removing external capture-view experiments. The internal Pokédex uses its own persistent runtime preference. Keep these three lifecycles separate.


### SFX-5.62.141 — 低血量 Danger 不是战斗音效播放完成信号

- `WaitForSoundToFinish` 遇 `wDanger != 0` 会直接返回，因此即使 Crysaudio 的 SFX 活动标志仍为 1，也不能据此推定动画尾音播放完毕。新增／多段招式的尾音可能与之后的通用命中声在不同音效声道中叠加。
- 不要无差别删除 `Danger` 检查或把所有音乐切换改成强制停止效果通道；若只需修改战斗动画的声音衔接，在局部按 CH5～CH8 标志逐帧等待并设置上限，同时遵守 `wSFXDontWait`。等待期间需要 VBlank 正常更新声音，而不是在禁用中断的情况下忙等。
- 141 已由用户对照旧版完成伏特攻击、电光、撞击及双方招式的核心实测，确认低血量下的音效残留问题在测试范围内消失；十万伏特、动画关闭、免疫／未命中、静音与 180 帧上限等仍未专项确认。AI 未编译 ROM，没有 MAP／实际链接空间结论。


### SFX-5.62.142／143 — Crysaudio 的 SFX 状态不能用旧声道 ID 直接判定

- 电梯结束的 `SFX_SAFARI_ZONE_PA` 和训练师战 `SFX_FAINT_FALL` 均走 Crysaudio CH5；旧 `wChannelSoundIDs + Ch4` 等待不代表当前 CH5 活动状态。局部衔接应先确认实际声道映射，再按该声道的活动位／SFX 身份逐帧有界等待，避免高 HP、Danger、其他音效占用导致无限等待或误放行。
- 142 电梯和 143 训练师倒下场景已保留局部等待清理，但**没有对照实测证明旧版本存在可听辨的音效错误**。142 用户反馈差异不大；143 录像中的常规倒下、红血与战胜流程未见明显异常。不把兼容性清理包装成已修复的复现缺陷，也不要全局停音。
- 同时反伤倒下后己方省略叫声／文字属于原战斗特殊分支，不是 CH5 等待问题；用户要求保留现状。若未来另改倒下反馈，必须单独讨论胜负、换人和经验值逻辑，不能与音效清理混做。


### SFX-5.62.144 — 已静音的噪声 DAC 仍可能在 NR51 断路时发出 click

- `SFX_FLY` 在飞行起始和抵达时都通过 Crysaudio CH8（硬件噪声 CH4）播放；音符末尾有独立静音 `noise`，但音效软件声道结束后，下一帧 `SoundOutput` 可能撤掉 `$88` 左右路由。在 143 视频中多余脉冲晚于第八次噪声，位置与该声道退役时序相符。不要把末尾的 click 草率归咎于原样本数据或随意删除最后一声。
- 144 只在 `PlayFlySFX` 播放后向现有 `MusicResumeMask` 并入 `$88`，依靠 `ApplyHeldMusicRoutes` 在 CH8 不活动时维持已静音的 APU 输出路径，并由 `_PlayMusic` 在新 BGM 开始时恢复正常管理。该方案不修改全局 `ClearChannel`、`ParseMusic`、SFX 身份/声道分配或其他转场；由于没有 MAP/ROM 验证，避免写成已经实机确认修复。


### Fly 145 — 仅保持 NR51 不足以模拟 Audio2 的普通噪声尾声

- 144 运行录屏显示 Fly 在 Music On / Off 均有原先末尾 click；飞行入口 `StopMusic` 已使期间 BGM 静音，不能以音乐开关与听感无关作为否定 SFX 尾部清理的证据。
- 原版 Audio2 的 CH8 `sound_ret` 不执行额外硬件 Rest；Crysaudio 普通 CH8 到 `endchannel` 则在最后的零音量 noise 之后额外将硬件送入 `.ch4rest`/`ClearChannel`。145 在 `.readff` 仅识别当前 CH8 的 `SFX_FLY` ID 并跳过这次二次清理；不复用 Battle SFX Flags3 bit7，因为它还会改变音符时长／频率分支，不应该污染普通飞行音效。
- 这是可复核的代码路径差异，但是否独立解释用户录屏的尖峰仍需 ROM 测试；不要据此宣称 145 已实机修复或修改整个 SFX 系统。


### ANIM-5.62.146 — Fly 末尾 click：避免把模拟器音频表现强行归因于 ROM

- 144/145 的飞行声道策略为试验假设，不是经过跨模拟器确证的游戏修复。144 `NR51` 保持已被录像证明未解决；145 CH8 专用尾声绕过未获有效性证明。**两处运行时更改均已在 146 撤回**，旧条目仅用于记录探索过程，当前游戏逻辑恢复 143。
- 同一 143 游戏在 My OldBoy 和另一 GB/GBA 模拟器未观察到 click，而 GBPocket 的现场播放与内置录屏同时能听到，故优先怀疑模拟器共用的 SameBoy 核心／PCM 音频路径，而非通过给 ROM 音效删尾音、强制淡出等方式掩盖。模拟器 APU 48 kHz、`accurate` 高通、NR51/CH8 尾声都只是候选，未通过 A/B 定因；Android 播放端丢样不足以单独解释内录同症状。
- 必须区分“用户特定模拟器里可听到的 click”“游戏侧在指定平台对照 PASS”和“完全定位根因”。保留证据见 `docs/FLY_CLICK_PLATFORM_DIAGNOSIS.md`。项目 ZIP 或关键参考丢失时直接向用户索取，不通过互联网猜测性恢复未提交工作区。


### Volt Tackle 146 验收 — 区分故意的视角差异和缺失的动作阶段

- 旧 `engine/battle/volt_tackle_animation.asm` 的英文注释明确要求只在玩家施放时启用命中段横震，敌方留给通常的竖向命中反馈，因此是有意做出的方向差异；**缺少原作者进一步解释这种美术取舍的证据**。不能凭猜测写成「当初为了避免晃 HUD」等已知事实。
- 146 在用户对比 145/146 敌方攻击录像后选为最终观感，不应在“整理代码”时再次加回 `H_WHOSETURN` 限制。当前通用 WX 震动会影响完整画面与 HUD，不等于《绿宝石》`ANIM_TARGET` 局部摇动；可选目标局部震动须在后续新版本独立 A/B 试验，不污染已验收的 146。
- 全局命中反馈表中的玩家／敌方差异可能是 BG、背图及敌方前图各自显示方式造成的适配。审计其他招式时先区分「主体动画阶段被跳过」和「命中反应方式不同」，不得一概改成方向对称。


### MOVE-5.62.159～161 — 同一真实招式 ID 的战斗外别名必须携带物种上下文

- `AGILITY` `$61` 对指定物种在战斗中表现为 `Rock Polish`，不代表 `GetMoveName` 能在所有界面全局改名；MoveDex／普通 Agility 仍依赖原名。Party／PC 详情使用已载入的 `wLoadedMonSpecies`，升级及学习替换使用选中 Party 槽 `wWhichPokemon` 读取 `wPartySpecies`。**不要把战斗专用物种判断和没有物种上下文的菜单混为一谈。**
- `CopyString` 的参数为 `DE=来源`、`HL=目标`。`PrintListMenuEntries_` 的 `HL` 是 `PlaceString` 绘制坐标，任何 `callab` 名称助手前后必须按现场 ABI 保护；NPC 列表绘制会把 `wWhichPokemon` 改为行索引。161 仅在 NPC 列表绘制期间借用 `wMoveMenuType` 暂存所选物种，调用结束立即恢复旧值，防止影响通常代表普通／模仿／PP 文字类型的其他上下文；同时按 `wListPointer == wRelearnableMoves` 限制别名生效范围。
- `wMovesString` 有 56 字节，修改名称长度时需要重新格式化包含换行和终止符的四招列表，不能对既有短名称就地替换导致后续名称错位。当前 `FormatRockPolishStatusMovesString` 与 `FormatRockPolishLearningMovesString` 各复制了类似的四行格式化循环，**这是已识别的维护性重复，不是已复现功能错误**；未来若拟合并，必须先审查不同物种来源、跨 Bank ABI／寄存器、列表返回和最长名称长度，且作为新功能版本独立验证。本次验收清理不改已通过的 ASM 指令，仅统一三处源码注释中的中间版本号。
- 157 曾出现反向复制与空白列表，158 详情分流未生效，最终分别在 159、160、161 收口。用户实测范围见 `docs/ROCK_POLISH_161_ACCEPTANCE.md`。PP 道具与 MoveDex Seen/Use、旧 `$F0` 编号释放、学习后对话框残留均未在 161 实现或解决，不应在未来交接中写为已验收。

## MOVE-5.62.169 P3-D — 扩展身份的字节与远调用 ABI

- **低字节 0 永远不能表示一个可持有招式**：旧数据与列表用零表示空槽。扩展表从 `$0100` 起时，Party/Box 槽位编码须偏移 +1，再根据 sidecar 恢复完整 16 位身份。
- `callab/callba` 经 `Bankswitch` 会改写 A/B/HL；不能用 A 或 B 直接传入或返回动态技能槽下标／扩展序号。先写入明确的 WRAM 参数，结果也由被调方写入 WRAM；调用方重新读取。
- 只读原始技能字节 `1/2` 会把新招误认为 Pound/Karate Chop；每一个用于可见名称、战斗执行、PP、技能交换或存档的入口都必须获得该槽的 sidecar 位。未接通的 NPC、派生招式和联机路径不能默认为兼容。


## MOVE-5.62.169 — 遗忘／回忆列表身份与栈平衡；P3-G 撤销边界

- `PrepareRelearnableMoveList` 保留 packed learnset 指针到栈后，再经 `HL` 找 Party 招式和 sidecar；不能重复 `push hl` 再只 `pop` 一次。P3-E 的回忆师异常退回正是返回地址被旧数据指针覆盖，P3-F 删除多余压栈后用户反馈正常。查 NPC 流程必须核算每条分支 push/pop 成对数量。
- NPC 列表的低字节 `1/2` 既可能是真正 Pound／Karate Chop，也可能是在 sidecar 位标记下的 Power Whip／Play Rough。列表每行身份、删除时 PP 与 mask 压紧、回忆候选去重、`callba` 的返回寄存器必须一并核查；不能只修文字而不修删除行为。
- 用户决定**先验证扩容数量、后集中加固**，因此未实测的培育屋 P3-G 已撤回；当前 `wDayCareInUse` 高位不得当作已实现的扩展身份持久化机制。数量扩展以后再单独设计和验证寄养、交换、变身与派生招式。


## MOVE-5.62.170～171 — 扩展招式表的 RGBDS 标签域与回忆候选容量

- 在招式名称指针表前后添加全局标签（`::`）会改变其后 `.local` 的隶属范围；170 首个补丁曾报 10 个 `ExtendedMoveNamePointers.*` 未定义，`HealParty.extBit` 也漏定义。任何新技能批量扩表，都要对**全部新增局部符号**做完整域检查；PP 标记循环同时核对各槽位右移，而不是只补链接标签。
- `wRelearnableMoves` 原先仅按 8 条候选分配，旧普通学习表遍历还未检查容量；扩展到 10 招后需要让普通／地区／扩展候选遵守同一个计数、`$ff` 终止符和逐行 ordinal 的 32 条上限。NPC 操作期借用的 movement scratch 与 MoveDex 字体临时缓冲只能在生命周期互斥时复用；不能把物理容量修复等同于所有候选过滤错误的根因已经确定。171 用户测试扩展回忆主路径恢复，满 32 条及全部边界未专项实测。


## MOVE-5.62.173 — 容量占位数据与临时学习分配要分开收口

- 扩展 ROM 数据表的 40 个 ordinal、名称／战斗数据占位不等于任何物种应在 19／20 级学会它们。容量试验曾用 20 个家族的特殊学习／回忆映射；**正式定版须删除这些测试分配，不能只清理负向测试的 19 条学习记录**。旧测试档持有已学扩展技能时，清理后不再通过已删除的家族测试表回忆。
- 普通／地区表的 RGBDS `ASSERT` 使用最坏情况预留 `EXT_MOVE_MAX_PER_SPECIES = 2`，不是自动数出所有未来新技能来源。设计正式扩展学习配置时，须明确每只宝可梦的普通＋扩展回忆总候选不会超过 32；如改变分配上限，要连带更新静态保护。移除测试入口并不等于已经验证了永久保存、PC 盒子及特殊派生招式。


## MOVE-5.62.174 — 171 普通升级学习调用误删（历史补丁 008）

- 在 `LearnMoveFromLevelUp` 中增加“已持有技能身份／sidecar”判断时，**不能删除匹配失败后的原 `wMoveNum` → `GetMoveName` → `predef LearnMove` 调用**。171 历史补丁 008 曾把整段删掉，只剩下 `pop bc`／`pop hl` 返回学习表循环；因此普通招式在正确等级被找到后仍不会学习。173 用户通过升级糖果发现。修复时对照旧补丁的删除区块和最新循环，两条分支（已学会跳过／未学会调用学习）都必须保留。
- 同低字节的旧技能与扩展技能不是同一身份：若普通学习表 ID 匹配已持有技能槽，仍须检查该槽 sidecar 位，只有未标记的普通槽才算已经学会。未来修改循环应同时覆盖 1～40 普通招式与同低字节扩展身份共存；`ASSERT` 成功和 40 招测试学习成功并不能证明普通学习路径通过。


## MOVE-5.62.175 — 不能仅凭活动扩展 ordinal 判定当前招式身份

- `wExtendedActiveMoveOrdinal` 只对应玩家原本选中的扩展槽；Struggle、状态强制改招等路径会改写 `wPlayerSelectedMove`。使用该 ordinal 作为安全代理或名称选择前，必须至少验证它与当前选中 ID 一致；强制 Struggle 进入时应主动清零。此前 `GetCurrentMove` 仅判断 ordinal 非零，即使 `MaybeLoadExperimentalMoveBattleStats` 拒绝覆盖，仍可能保留藤鞭代理与旧扩展名称。
- 本次 175 仅修复明显的不一致身份和强制 Struggle；原 `$FF` 历史哨兵、派生技能恰好与扩展 ordinal 低字节相等、Link／Transform／Metronome 等不因本修复自动标记已验收。固定 `bankF` 173 MAP 余 14B，要留意补丁体积及最终链接，不用静态检查冒充 ROM PASS。

- 战斗 Fight 菜单 `wMenuItemToSwap` 和 `wCurrentMenuItem` **都是 1-based**。原字节/PP 的 `.swapBytes` 对二者均 `dec a`；扩展 sidecar 的 `SwapExtendedBattleMenuFlags` 曾错误地对前者 `sub 2`，造成首槽交换跳过、其他槽错位。修改并行身份时要与原数据路径逐条比对索引变换；不要仅测试四招会显示，要测试带同低字节旧招、扩展招的六种换位组合。


## MOVE-5.62.176 — 一次 `.swap` 调用复用 D 后，不得直接用 DE 计算 WRAM 地址

- `SwapExtendedBattleMenuFlags` 在计算 `wExtendedBattleMoveFlags` 的换位后，局部 `.swap` 会执行 `ld d, [hl]` 保存原 flags；紧接着再 `ld e, [wPlayerMonNumber]`、`add hl, de` 形成 `wExtendedPartyMoveFlags + index` 时若忘记 `ld d, 0`，会以原掩码作为地址高字节，写入错误 WRAM。此缺陷与菜单 `sub 2` 错一位不是同一问题，175 改对索引仍无法修复地址错误。176 补显式高字节清零；用户 176 视频已对受测混合换位和 Party 查看做针对性正向验证。
- **176 测试视频与最终回归边界**：用户《176测试.mp4》证实受测 SELECT 混合扩展／普通换位后，Party 详情不再将 Play Rough 当作 Karate Chop；撤销 053 临时家族等级入口后，又报告普通升级学习与战斗技能交换抽查正常。**这只是针对性回归，并非完整内存安全或各类升级／保存路径证明**。移除 053 仅限临时学习／回忆入口，不得再次破坏 174 普通 `LearnMove` 分支与 175/176 战斗读表、换位 WRAM 修复。
- 凡局部函数把 B/C/D/E 等寄存器当暂存变量，再用于 16 位地址偏移、指针或 Bank 参数时，必须重新建立寄存器不变量；要同时比较**战斗数据、Party 持久副本、sidecar 标记**三者在换位/回存后的关系，并用同低字节的旧新招式做回归。单独看到战斗菜单名称正确，不构成保存端正确的证据。


## MOVE-5.62.178T3F — NPC 远调用不能借走选中 Party 序号

- 178T3 在 `MoveRelearnerText1` 生成候选后，临时调用 `callba TestBothRattataPowerWhipRelearnCandidate`。此处原本寄存器 B 保存所选 Party 槽位；`callba` 会改写 B 以载入目标 ROM Bank。回忆列表仍可正常显示，但之后的 `wWhichPokemon` 读写使用了错误索引，出现昵称乱码与潜在错误成员写入风险。073 临时测试修复通过 `push bc`／`pop bc` 保护选中槽位；用户随后反馈测试版回忆、战斗、详情与 Party/PC 存取读回正常。
- **正式 178 已彻底移除上述临时远调用及临时回忆候选，不得为了保留 073 修改而重新引入它们。** 本例可复用的教训是：跨 Bank 调用前明确列出 B、HL 等寄存器的现场用途，逐条审查从候选生成到 LearnMove 的 Party 索引传递；标签、编译期容量和表结构检查不能代替动态数据索引验证。
- 双形态升级测试原先的 `Power Whip` 来自临时等级钩子、回忆候选来自独立测试追加，**获得来源与回忆来源不是同一张历史学习记录**。清理临时来源之后，旧存档持有的招式可继续显示／使用，但遗忘后无法用该临时候选找回；将来正式分配须同时设计学习与回忆规则。


## MOVE-5.62.180 — Transform 复制技能字节时必须同步“仅战斗中”的身份位

- 玩家用 Transform 复制敌方普通技能字节以后，`wBattleMonMoves` 已不是 Party 原来的四招。若继续保留 `wExtendedBattleMoveFlags`，同低字节技能就可能错误读取扩展表／名称；成功复制之后只清玩家的**战斗临时 mask 与 active ordinal**，不要清 `wExtendedPartyMoveFlags`，更不能把变身后的字节回存为 Party 原招。失败变身不执行该清理。
- `SetPartyExtendedMoveSlot` 在战斗升级学招时通常会把新 Party mask 同步给战斗四槽；但活跃对象如果已有 `wPlayerBattleStatus3.Transformed`，四槽是临时复制内容，必须阻止反灌。这是源码保护，并非用户已跑过的战斗升级场景。
- 用户《180变身.mp4》确认持扩展 07 的喷火龙变身成野生猴怪后正常显示／使用复制的普通技能；视频结束时仍在战斗，不能据此推定战斗结束、换人或失败分支已验。扩展身份后续进入 Mimic／Metronome 和敌方变身时要分别审计，不能只复用清零逻辑当成完整身份复制。


## MOVE-5.62.188～189 敌方原生 EXT 验收与清理陷阱（2026-10-18）

- 当训练家来源匹配器以 `wTrainerClass` 作键时，表项必须写内部 `SUPER_NERD` 等训练家类别，**不能**使用地图出场 ID `OPP_SUPER_NERD`。第二键 `wTrainerNo`、第三键 `wWhichPokemon` 是零起始队伍槽；已战败训练家能否复战与配置匹配是否成功是两件事，临时复战脚本不进入正式版本。
- 来源表中未标记的普通招和标记的 EXT 可以共享一个低字节，例如普通 Fire Punch `$07` 与 EXT07。匹配命中后同步写 `wEnemyMonMoves` 和敌方高四位标记；读取第二表 PP 的 `callba` 会覆盖 BC，须保护循环槽索引，不能把普通同号 PP 当作 EXT PP。
- **189T 清理检查清单**：恢复 `data/wildPokemon/route7.asm` 的正式野生表；将 `WildNativeExtendedMoveSources` 与 `TrainerNativeExtendedMoveSources` 清回仅 `$ff`；恢复 `scripts/Route8.asm` 原对话；移除 `scripts/189T_route8_rematch.asm` 与 `main.asm` 中的临时 INCLUDE。测试中改动的 SAV 由用户恢复，不是源码清理补丁能够撤销。
- 录屏里敌方 `Ext Move 07` 正常出现、动画／伤害正确只能说明**执行侧**载入成功，不能证明 `trainer_ai.asm` 的候选招式评分正确：AI `_ReadMove` 依候选低字节读取普通 `Moves` 表的缺口应在下一轮独立修复。188 的 `NOT SEEN/SEEN` 对照也不代表现有 MoveDex 有独立 EXT 收集位。
- 独立审查确证的 `RollStatusSideEffect` 远调用 A 参数丢失是共用战斗效果问题：189T 的普通 Fire Punch 出现麻痹曾暴露该缺陷，外部修复曾用于讨论但用户本次明确撤销；188～189 收口**不得**顺带改变效果函数，须未来独立修复并测试玩家／敌方 Fire Punch、Ice Punch、ThunderPunch 和相关状态效果。EXT02 会心、EXT16 对 Fly 特判、Lv.1 Psywave 边界亦另列待办。

## MOVE-5.62.190 共用追加状态远调用寄存器约定（2026-10-18 验收补记）

- `callab RollStatusSideEffectFar` 经 `Bankswitch` 会覆盖 A；仅依靠 Carry 或远端入口直接使用 A，会将 Fire Punch 的 `BURN_SIDE_EFFECT1` 误解释成麻痹等类别。输入效果先由 `ld e,a` 传递，在远端先执行 `ld a,e`；返回前既有 E 用于传回归一化类别、Carry 表示触发与否。后续修改跨 Bank 效果判定时，不得重新依赖 A 跨 `callab` 保值。
- 190T 强制判定仅证明 Fire Punch/BRN、Ice Punch/FRZ、ThunderPunch/PAR 三项效果归属；正式概率统计、免疫和替身边界不由该录像覆盖。用户已反馈撤销 190T，正式源码不保留临时测试场景；测试 SAV 与撤销后新 ROM 构建需用户自行确认。


## 191 低字节碰撞不能继承旧招式特判（四项专项反馈通过）

- 扩展槽仍存 1..40 ordinal，与普通技能低字节可能相同；`CriticalHitTest_` 的普通高会心／必会心表及 `GetSemiInvulnerableMoveInteraction` 的普通 Fly/Dig 相互作用表都必须先核对**当次主动攻击者**的 `wExtendedActiveMoveOrdinal`，不能把 EXT02 当 Karate Chop 或 EXT16 当 Gust。
- 191T 可用临时来源表创建 EXT02/普通 Karate Chop 与 EXT16/普通 Gust 对照，真正的 Fly 无敌回合需要受击者已进入空中状态。测试强制会心比较值和阈值不代表正式 6.25%／高会心等概率验证；测试结束须撤销野生数据及调试概率。

- **验收与概率区分**：用户反馈 191T 四组实测全部通过，并明确已撤销测试补丁。191T 使用 0%／100% 确定性会心只验证身份分流，**正式 EXT 仍有普通随机会心**。普通 Gust 在 Fly 空中命中只验证可命中，不代表其倍伤倍率已经数值验证。正式源码中绝不可遗留 191T 的草丛来源与会心固定值。

## MOVE-5.62.193 — 升级表宏重复 SECTION 与 ROM Bank 一致性

- `level_ext_move` 在每条实际学招来源处展开；在 `MACRO` 中用普通 `SECTION "...", ROMX` 会在第二次定义时触发 `Section already defined`，`PUSHS`／`POPS` 只能恢复之前的 Section 上下文，**不能把重复的 SECTION 声明变成合法定义**。可累积数据须用与 RGBDS 版本兼容的 `SECTION FRAGMENT` 并保证名称一致。
- 读取表使用 `ld hl,ExtendedLevelUpSources` 直接访问 ROM。即使符号可链接，只把来源表和读取函数各放入独立、可浮动的 ROMX Section，也可能因为 Bank 不同而读取错误数据。最终把 `ExtendedLevelUpSources`、全部宏展开的三字节表项、终止 `$ff`、读取函数统一放在 `SECTION FRAGMENT "Extended Level-Up Lookup", ROMX`，同时保留现有 far-call 接口。未来变更该 Section 时复查 Bank-aware ABI。
- 增加宏生成的数据和查询例程后，复查循环中 `jr` 的 8 位有符号距离；193 同批将两处有超距风险的 `jr` 改为 `jp`。仅通过 `git apply --check` 不代表 ASM 汇编、Bank 链接通过。用户反馈的正常学招、遗忘、回忆和战斗释放只支持对应受测主路径。
- 正式源中的 `data/evos_moves.asm` 不应留 `level_ext_move 6,EXT_MOVE_POWER_WHIP` 等仅供 193T 的临时小拉达分配，普通 Pound 对照也必须随 193T 撤销；真实投放需要未来另按物种／等级确认。

## 嬉闹专属动画：图块、OAM 与分帧复用（ANIM-5.62.194）

- `FrameBlock` 是图块编号／排列，不保证 VRAM 正好载入相应素材。复用帧块时同步核对 Tileset、复制槽位、完整 8×8 图块拼合、PAL 和 OAM 镜像，否则可能把星星／爱心误显示为冰块或碎片。
- 多对象动画优先复用本项目 Quick Attack、Energy Ball／Gunk Shot 飞散、DynamicPunch 生命周期、Cross Chop VBlank 横震和原生 `DrawFrameBlock`；HIT 要使用事件变换后的 X/Y（不是上次对象残留的 `wBaseCoordX/Y`）。同时检查每帧 OAM 上限和同扫描线优先级，不靠盲目更换素材修复遮挡。
- 改动局部标签和主循环前，检查同一全局标签下的重名、局部调用可达性、`ret` 分支及寄存器／栈保存。194C 已由用户选择为最终视觉版本；194D 的额外命中反馈被撤销，清理时不要带回。

## ANIM-5.62.195 — 已有原音效≠已注册为可播放音效；音色、事件节奏和声像要分层核对

- **先查项目全量音效库**：194 嬉闹起初用 Menu、Karate Chop、Comet Punch 近似替代 PC 的 Throw Ball、Bone Club、Double Slap，后来核实 `crysaudio/sfx.asm` 其实已有对应的 `Sfx_ThrowBall`、`Sfx_BoneClub`、`Sfx_Doubleslap` 轨道。今后迁移动画音效时，先同时检索原 SFX 数据、`GSSFX_*` 编号、`crysaudio/rbsfx.asm` 的 Bank+地址指针和现有播放例程；不要把“没有公共音效编号”误判成“没有素材”，也不要先选近似音效。
- **编号／指针同序**：新增 `GSSFX_*` 常量必须与音效指针表严格一一对应；多声道音效指针指向原始 Sfx 序列，不复制原音轨也不在播放时猜 Bank。加入 3 项会增加指针表 9 字节，不能仅根据旧版 MAP 推定可链接，需查实际新 MAP。不要为了腾位置重构无关代码。
- **共享阶段局部替换**：Gold Quick Attack 接近／返回被多个招式复用，改开场音需要按当前完整 EXT 身份限制到 EXT02；不应让普通 Quick Attack、其他扩展技能和普通同低字节招式跟着变音。变更前检查 `wExtendedActiveMoveOrdinal` 的来源和清理路径。
- **区分声音数据、节奏、混音**：PC 的 `anim_sound`/`PlayStereoSFX` 包含声像／立体声位置参数；Red++ 嬉闹现用 `PlaySound`，虽保留 `0/9/18/24`、`30/39/48/54` 的触发时刻和对应音效数据，**不保证**声道控制或声音重叠与 PC 一致。用户 195A/PC 录像提取音轨呈现不同左右声道结构，也可能受到录制路径影响，不能把单个录像的双声道相同误判为游戏全局无立体声。PC 听感略慢不意味着应擅自延长已验收的主动画帧表。
- **验收与收口**：195A 用户提供了游戏录屏并要求独立清理；正式 195 只保留原声音复用和时序，复用 194 画面定稿，不叠加已撤销的 194D 横震或新的声像实验。用户验收的音效可播放并不等价于全平台所有声道与 Red/Hard 双链接通过。

## MOVE-5.62.199B — INCLUDE 内禁止重复重建既有 SECTION

- `main.asm` 已声明 `SECTION "pokecenters", ROMX, BANK[$35]`，并在其中 INCLUDE `engine/menu/movedex.asm`。199A 为迁出图形而在包含文件中重新写 `SECTION "pokecenters"`，会在汇编时直接报 `Section already defined`；补丁正反向校验无法发现。
- 需要把图形移动到新 Bank 时，应在 `main.asm` 的独立位置声明新的 SECTION，保持包含文件处于原来的 SECTION。静态检查应展开父文件 INCLUDE 边界并检查 SECTION 重名、图形标签 BANK 及空间，不能把 git apply 视作汇编有效性验证。

## MOVE-5.62.199C — 分类读取在战斗光标频繁刷新路径的副作用

- 199B 的 `_BattlePhysicalSpecialSplit` 在 Spark 光标预览中执行两次跨 Bank 的 `RecalculateBattleStatFromModifier`，引入不必要的 Multiply/Divide 与共享 HRAM 工作区干扰风险；用户测试出现第二招跳选、上下移动花屏。该关联来自代码审查，仍须实机确认修复，不冒称已完全复现根因。
- 战斗当前的 Attack/Special 本来已经包含能力等级；正常路径直接读取。只有烧伤曾改变 Attack 时才额外按原始 Attack 与当前能力等级重算，避免把烧伤当成分类切换原因。
- MoveDex 的 `movedex_v1.0.1-v1.2.6` 历史提交提供现有分类黑底框与字模；不要用临时 3×5 字体替代。保持 4 个 8×8 tile、原宽度和来源标签图块边界。

## MOVE-5.62.199 — Dynamic 判类验收收口注意事项

- 动态类别的元数据、菜单预览和实际伤害结算分层：MoveDex 保留 `DYNAMIC`，Fight 菜单只预测，出招伤害入口重新判断；两阶段可以因先手能力下降产生不同类别。相等按 Physical（200T-004 用户明确要求，保留 Spark 原本物理分类）。
- 普通战斗 WRAM 的 Attack/Special 已计入能力等级；不要在每次选招刷新都调用跨 Bank 乘除重算。烧伤时重算未减半 Attack，并跟随项目现有能力值上限 999；否则极端提升可能把封顶后的比较结果判错。
- 199D／199E 的 Spark→Counter 两侧缓存与测试数据不属于正式 199。扩展序号可能与普通招式共用低字节；将来独立实现 Counter 前先追踪当次实际受击，不允许依赖长期缓存或只比较 `cp SPARK`。
- 制作从已提交基线出发的全量补丁必须包含新图像资源、`DYNAMIC` 常量、MoveDex UI 迁移和描述；只检查 `git apply` 不能发现遗漏 PNG、SECTION/标签重复。保留 199C 的原字模、四 tile 框和可撤销迁移实现。


## BATTLE-5.62.200 — Counter 本体真实受击和测试代码清理

- Counter 应读取**受击方本回合**的真实 HP 记录，而不是对手菜单／Counter 使用者能力或可被后续伤害覆盖的全局 `wDamage`。每段多段攻击若真正扣除本体 HP 应更新记录，反击只用最后一笔×2；替身和间接伤害的复杂路径必须专项验证，不要因主流程通过而标记所有边界通过。
- Counter 的资格判断与 `MoveHitTest` 是两件事。资格失败可能显示原 Gen1 的 `Attack missed!`，是否改文案需用户单独确定；Counter 固定伤害不应继承无意义的会心文本。
- 烧伤 Dynamic 菜单曾因高频刷新路径中的跨 Bank 计算触发死机反馈：不要在选招热路径无条件远调用能力重算。正常情形读已生效战斗能力；烧伤时使用同 Bank 能力等级重算并封顶999。平局归 **Physical** 是最新用户规则，不要回滚成199旧结论。
- **三件套收口必须剥离测试设施**：玉虹大厦 5 对象覆盖、7 号道路全卡比兽遭遇、`InitWildBattle` 的 `Dyn200TConfigureWildEnemy` 远调用、`wDyn200TestScenario` 临时别名及文本、测试专用文档。项目文档同步更新；清理是完整提交的组成部分，不能只在打包 ZIP 时藏掉测试文件。正式功能保留 6 字节未存档 Counter 记录。
- 当前没有由助手独立 ROM 编译/链接、MAP 检查或测试 SAV 恢复证据。第二轮复杂边界采用独立可撤销测试补丁先复现再定性，详见 `docs/BATTLE_200_FINAL_RULES_AND_ROUND2.md`。

## BATTLE-5.62.201 — 阶段值与属性值不可互相代替

- 能力阶段的合法性只由 -6～+6 判断；不能因已钳位到 999／1 就阻止继续合法升／降级。攻击、防御、速度、Special 的重算结果再统一限幅 1～999。避免能力从 +6 降到 +5 仍封顶 999 时无法升回 +6。
- Counter 资格不足的失败标记与真正命中判定失败须区分，改变失败文字时不要改动 `MoveHitTest`、-5 优先级或实际伤害记录。临时测试注入不得留在正式 ROM，验收后需成组撤销地图／战斗／WRAM／野怪改动。


## BATTLE-5.62.202 — 伤害除数保护、混乱自伤与 Counter 幽灵免疫

- 公共 `CalculateDamage` 在 Defense/Special 经高能力值缩放（或 Explosion 折半）后，必须再次确保 C 至少为 1；只在未缩放的能力计算路径做下限保护并不够，因为除数可能在后续右移后变成 0。
- 混乱自伤不是调用当前选择招式的普通伤害类别：必须使用自方 Attack 对自方 Defense、40 威力、无属性且不能会心。跨 Bank helper 要明确处理 10-bit 能力缩放，并将 B/C/D/E 恢复为 `CalculateDamage` 期望的输入。
- Counter 的目标属性判断要在应用已记录伤害前执行；玩家使用时检查敌方当前类型，敌方使用时检查玩家当前类型。Ghost 免疫应走正常的无效提示路径，不改变 Counter 的 2×记录伤害、优先级、命中／闪避或资格规则。TEST 04 用户录像已见 `It doesn't affect Gastly!` 且目标 HP 不变。
- 正式清理临时战斗测试时，必须成组恢复 Celadon Mansion NPC／导师脚本与文本、Route 7 Normal/Hard 野生表，删除 `InitWildBattle` 测试远调用和 WRAM 别名，并删除临时测试指南；不能只把测试文字隐藏起来。

## BATTLE-5.62.203 — 自伤／远调用／临时夹具清理经验

- 自伤致死后行动顺序取决于 `MainInBattleLoop` 首手动作结束后的 0 HP 检查；只有真实死亡（不是普通掉血）才能验证后手是否停止。现有录像交接记录覆盖双方先/后手且不必再次录制；一只宝可梦不能代表后备换人。
- 测试强制混乱必须等真实上场或 Substitute 已创建以后才注入；多段攻击的实际 2–5 次命中属于**同一招式**，不得把每一击误当新测试回合。人工将替身 HP 设为 200/1 或当次伤害仅是夹具，不是正式游戏规则。
- 跨 Bank `callab` 返回会覆盖 A/BC/HL；测试阶段发生过“固定三击→画面显示 15 hits”，原因是错误地把返回 A 视为击数。临时夹具后来修正为按 E 返回并经双向录像验证，但**已从最终版完全删除**，不要保留其 Hook 和保存字节。
- Jump Kick 自伤必须从 `PrintMoveFailureText` 进入使用者本人真实 HP 路径，并在目标 Bank 设置 `HL=wDamage+1`；固定 `$34` 放不下 helper 时改为浮动 ROMX，不是硬编码新 Bank。旧 MAP 不能代替新 Normal/Hard 链接结果。
- 测试夹具含 WRAM 临时别名、玉虹大厦 NPC 入口、7 号道路野怪和 `InitWildBattle` 配置 Hook，清理时必须整体撤销并**恢复原先的 `RegionalFormClearNewMonForm`**；不要只删除 Hook 而丢失正式地区形态清理逻辑。正式覆盖证据详见 `docs/BATTLE_203_FINAL_REVIEW.md`。


## BATTLE-5.62.204 — 常驻可选测试框架的隔离与菜单回归经验

- **两类产物必须独立**：仅 `-D BATTLE_TEST_BUILD` 才引入测试 helper、Hook、两字节 WRAM 别名及 Pokey NPC；正式默认构建不应靠运行时 guard 来关闭测试。正式和测试对象文件不能同名，测试 SAV 与正式 SAV 不能共用。不可把“测试结束 disarm”误当成自动恢复被测试夹具改过的队伍。
- **保留用户地图定稿**：测试 NPC 为工程确有常量/素材的 `SPRITE_POKEY`，测试版位置 `($00,$0A)`（用户手工调整）。不要恢复旧 `$5,$5`/`$4,$8` 候选，也不能在正式版增加这个 NPC；原老太太与三名导师始终保留。
- **原生菜单栈纪律**：曾出现三选一菜单显示正常，但 A/B 退出均死机。原因是 `call .restore` 先压入返回地址，随后 `.restore` 中的 `pop af` 却弹走返回地址，导致 SP 和返回地址损坏。退出采用直落共享收尾，且只恢复自己实际 push 的寄存器。
- **对话框生命周期**：NPC 的 `TX_ASM` 内调用 Yes/No 和三选一菜单后，外层 `DisplayTextID` 可能额外等待按键。按项目现成 `DisableWaitingAfterTextDisplay` 让外层负责关闭，并先用操作提示替换旧警告，避免菜单 A/B 结束后遗留旧文字框。
- **输入边界与 Bank**：菜单方框要按地图 20 tile 宽度（`TextBoxBorder` 有两侧边框）核对；连击测试固定次数的跨 Bank 回传用 E 等约定寄存器，不能假定 A 被 `callab` 保留。各多段内部打击不能推进完整回合计数。不要把人工命中、替身 HP、固定次数等测试输入当作正式随机流程的验证结果。
- **缺口说明**：静态 `.patch` 正反应用、可选编译条件和可用 MAP 不能证明当前 204 Normal/Hard/测试 ROM 都已经重建并运行；由项目所有者本地检查，不重复此前录过的旧战斗场景。

## TEXT-5.62.205 — 逐字显示与调色板预更新不能错帧

- `PrintLetterDelay` 里直接强制 `H_AUTOBGTRANSFERPORTION=TRANSFERBOTTOM` 会让 BG 窗口图块更新与已经准备的对应调色板批次错位；正确做法是仅设置一次性 `hTextBottomRefreshRequest`，由 `GbcPrepareVBlank` 在 `RefreshWindowPalettesPreVBlank` **之前**统一判断是否可以优先选择底部六行。
- 必须保留 `H_AUTOBGTRANSFERENABLED`、`W2_UpdatedWindowPortion`、`W2_StaticPaletteMapChanged` 和窗口目标变更保护；请求若不安全即回退原三段轮换。快速文字显示之外的菜单、战斗 HUD 和地图调色板仍需实测回归。
- 本优化**不更改文字实际等待帧数**、`ScrollTextUpOneLine`、字体资源、`wOptions` 或存档。正式构建 205 的文字显示优化不代表独立测试 ROM 的 T09 版本号需要随之更新。旧 204 MAP 仅供空间基线参考，新增长度仍需本地链接后确认。

## TEST-209 / 测试菜单恢复地图后必须恢复 BG 传输原值

- `LoadScreenTilesFromBuffer1` 会把 `H_AUTOBGTRANSFERENABLED` 无条件设为 1；调用它不等于恢复调用前状态。菜单入口若允许该值原本为 0，必须保存原值。
- 正确顺序：保存地图和原开关值 → 退出菜单 → 恢复地图 → 在传输开启时等待一次 `DelayFrame` 完成地图图块上传 → 恢复原开关值。不能在地图 VRAM 更新前就重新关闭传输，否则可能残留菜单图块。
- 多层菜单只在根入口备份一次地图；子菜单 B 仅回上级，只有根退出或确认具体测试场景才进入共享恢复路径。所有返回路径需同时保持 AF/Carry 语义与栈平衡。


## TEST-214 — Transform 续招必须组合覆盖先后手、半无敌与动画恢复

- 单独通过“后手 Transform + 普通 Tackle”和“先手 Transform + Fly”不能证明“对手先 Fly/Dig → 第一次后手 Transform 失败 → 下一回合对手完成招式 → 后手 Transform 成功 → 立即复制 Fly/Dig”路径正确。复杂回归应把这些状态串在同一场景里，并分别覆盖玩家与敌方执行者。
- Fly/Dig 正常隐藏的是当前进入蓄力的施招者；若选择复制招式时已落地的对手图像消失，优先检查第二次 `MoveSelectionMenu` 的 `LoadScreenTilesFromBuffer1` 是否恢复了回合开始的旧缓存。TEST-213 的 `SaveScreenTilesToBuffer1` 刷新保留在正式共用手动 Transform 路径中，需由用户复测确认。
- 敌方后手镜像要把复制招式放在确定的第 2 槽，并在 `BATTLE_TEST_BUILD` 中仅对列出的场景固定槽位；正式 ROM 继续随机非空槽策略。不要把测试确定性误当作正式 AI 行为覆盖。
- EXT 场景需分别验证目标侧 high nibble 复制到玩家，以及玩家侧 low nibble 在敌方 Transform 前被测试 Hook 正确注入；命中概率和身份复制是两个独立判据。
- Substitute 镜像的目标必须**真正**先建立替身；光把其他招式 PP 置 0 不能保证野生 AI 的选招时序（已在 09 复现前置失效）。KO／Fly 也不能用 PP=0 的非空槽限制旧 AI；需在测试构建内指定真正的选招行为。
- TEST-214 仍是待验候选；静态分支核对与补丁正反回放不等于 RGBDS 编译、MAP/Bank 检查、模拟器或手机实测。


## TRF-5.62.209 / TEST-215 — 续招菜单 B 与旧 Disable、零 PP 野生测试夹具的区分

- 普通 `MoveSelectionMenu` type 0 的 B 是合法返回；手动 Transform 成功后**第二次**菜单若继续使用 type 0 并忽略菜单的取消返回，B 会误作为确认并执行当前高亮招式。TEST-215 复用相同显示/PP/Disable 检查，新增 type 3，仅监听上下/A。用户报告第二次菜单 B 无效、普通菜单 B 正常；本收口不重改 ASM。Mimic 的目标选招菜单不改。
- Disable 标记包含旧的禁用槽位及持续时间；Transform 拷贝新四招时没有显式清除旧禁用标记。刚复制的同槽招式是否受到旧禁用限制是继承旧机制的潜在行为，不是敌方在同回合第二次施放 Disable；该边界未取得单独实测，清理阶段不改。
- **野生敌方招式 PP=0 不是禁止出招条件。** `SelectEnemyMove` 可从非空且未 Disable 的槽中随机抽取，非 Link 野生敌方沿用无限 PP 规则。TEST-214 05/09 误以 PP=0 能保证 Splash／Substitute，录像分别见 Power Whip／Tackle，前提失效。07/14 有同类不确定性；不要修改正式 AI，只能未来在 `BATTLE_TEST_BUILD` 且指定 guard/场景的敌方行动槽做专用确定性选择，并检查清理时机。
- 用户不愿重复已测场景：录像可支持当次已观察的画面与流程，未录到的 Dig 第二段、PP 精确数值、联机同步、新 MAP 等仅作为剩余风险；不得标记为已通过，也不因改文档强制所有场景重测。

## ROUTES-253：活动地图技能覆盖与地图名称回退

- Surf helper 清单必须与活动 Source/Runtime descriptors 一致。旧版 `johto_surf_coverage_audit.py` 默认跳过 NewBarkTown；用户明确要求补齐当前所有活动地图后，已移除默认跳过，8 个 Gold WATER 必须进入三个既有 Surf 入口和上岸分支。启用前还必须审查运行 `.blk`：NewBark 偏移 39 曾从 Gold `$54` 改成草地 `$01`，所以只登记 Surf 坐标会让草地可冲浪；当前 `.253` 将其恢复为 `$54`，并有视觉/碰撞防回归测试。
- Cut 不只看共享艺术图块：按 Gold 稳定地图 ID、坐标与原始 Block ID 核对。当前活动地图共 7 棵 Cut 树，不能把邻接 `HEADBUTT_TREE` 当作可砍树。
- 新地图有 `HOP_*` 碰撞不代表 `HandleLedges` 自动支持。Route32 以前有 6 个 Gold HOP 碰撞格但未进稳定 ID 派发；它们应复用已核验的 Route31 tile-pair 表，不得扩大为所有 Johto 地图可跳。
- `engine/overworld/map_name_sign.asm::ResolvePhysicalLandmark` 缺少活动地图 stable ID 时会落到 `.JohtoUnknownName`，显示 `Johto`。地图激活时要同时补齐地点提示名称分支；不能把 Town Map landmark 已登记误认为地图名称栏也已登记。
- 交付前运行 `python tools/johto_field_move_coverage_audit.py --gold <Gold源码根目录>`；它会输出 Surf/Cut/HOP 地图覆盖，但仍是静态检查，不替代正式/测试红蓝构建、新 MAP 和手机验收。### 门房 NPC：RuntimeObjects 的最后一个 0 是精灵数量，不是永久保留字节

- RPP 原生地图对象数据沿用 RBY 顺序：边界图块、Warp 数量及四字节 Warp 记录、Sign 数量及三字节 Sign 记录、Sprite 数量及六字节 Sprite 记录。门房旧数据尾部 `db 0` 表示当前没有 Sprite；接入 NPC 时必须把它改成真实数量并追加 `object` 宏记录。
- `object` 宏按 RBY 运行时坐标保存 `picture ID, y+4, x+4, movement, facing, text ID`。Gold `object_event` 不能原样复制；须核对精灵映射、坐标、朝向及文字 ID。
- `DisplayTextID` 用当前地图 Header 的 `wMapTextPtr`，再从 `wMapSpriteData` 取对象的 text ID。因此每座地图必须有自己的 TextPointers 和 text 内容；共用碰撞例程不能共用或混接人物对话。
- Johto `JOHTO_GATE` 不是户外 `JOHTO_PILOT` sprite-set 路径；室内式地图精灵加载会根据对象 picture ID 装载图像。使用的精灵必须在 `SpriteSheetPointerTable` 中有真实图像与 Bank 记录。
- 地图 Header、RuntimeObjects、TextPointers、对话内容必须处于同一 ROMX Bank；增加 `ASSERT BANK(...)`，防止 `DisplayTextID` 切到地图 Bank 后解引用跨 Bank 指针。
- ID23／62 Gold 原版都只有一个静态向下警员及简单 `jumptextfaceplayer`；公园门房的动态比赛人物不可套用这份简化配置。


## REF-343 Bank $4E section overflow / portal bank split

- 2026-11-05: adding the Azalea -> Slowpoke Well portal made `SECTION "Johto South Gold Geometry"` grow from the last successful `$3FF0` bytes to `$4001`, one byte beyond a 16 KiB ROMX bank. This is a linker/section-capacity failure, not a map-data syntax failure.
- Do **not** fix a nearly-full bank by shaving a single byte when a clean bank split is available. `engine/johto_south_portals.asm` is entered externally only through `callab`, so REF-343 places it in dedicated Bank `$4D` (`Johto South Gold Portals`) and leaves geometry/ilex runtime in Bank `$4E`.
- Before future map batches, inspect the newest successful Red/Blue MAP for every fixed-bank section touched by the patch. Treat <= `$20` bytes slack as a hard warning and prefer moving a callab-safe module to a dedicated bank before adding more map logic.


## REF-349｜ROM0 helper 迁移：Banked helper 的数据和返回 ABI 必须一起审
- `callab`/`jpba` 通过 `Bankswitch` 进入目标 Bank：返回标志与 DE 可保留，但 A/BC/HL 会被入口/恢复路径覆盖。需要 A/BC/HL 的调用方必须在 far call 外显式保存；不能只看被调函数内部是否 push/pop，因为它保存的是 far-call 时传入的 HL/B，而不是原调用者的 HL/B。
- `GetMachineName` 的 ROMX 迁移保留 TM/HM 前缀在同一 Bank；`GetName` 需要在 `callab` 外保存 AF/BC/HL，`GetItemName` 保存 AF，外层已有的 BC/HL 保存继续生效。DE 由 Bankswitch 和原函数保留。
- `CheckIfInOutsideMap` 依赖 Z 返回，`IsBikeRidingAllowed` 依赖 Carry 返回；Bankswitch 的 bank restore 只用 LD/POP，不改目标函数最终 flags。更改 Bankswitch 实现时必须重新审查这两个合同。
- `PlayTrainerMusic` 的代码和 `FemaleTrainerList`/`EvilTrainerList` 必须同 Bank；`IsBikeRidingAllowed` 与 `BikeRidingTilesets` 同 Bank。ROMX section 有余量不等于已成功链接，必须用新 Red/Blue/TEST MAP 证明。


# REF-376 收口新增踩坑记录

## CAVE 洞口、楼梯与向下地毯不能共用同一到达动作

- 目的地碰撞角色为 `CAVE` 时，Gold 的普通洞口到达需要模拟一次 DOWN，角色自动向下步出一格。
- `LADDER` 到达应原地站立；`WARP_CARPET_DOWN` 到达也应原地站立，随后由玩家主动按 DOWN 触发地毯出口。
- 不要按“地图在地下”或“Warp 来自洞穴”推断自动步出。必须按每个目的地坐标的 Gold 碰撞角色逐个判定。
- REF-376L 的 34 方向合同审计已覆盖四个 Route41 洞口、B1F/B2F 洞口、梯子和地毯。

## Gold 瀑布动画必须沿用帧数据，但写 VRAM 仍受 RPP VBlank 所有权约束

- Whirl Islands B2F 的 `$40` Waterfall 使用 Gold 原版 tileframe；不能只导入图块而遗漏帧缓冲读取/滚动/写回。
- 更新必须在移动图块处理前进入安全 VBlank 窗口，保留 LCD mode、VBK0、地图加载保护；禁止在任意主循环时段直接写 VRAM。

## 多入口 Dig/Escape Rope 必须记录真实外口来源

- Whirl Islands 四个 Route41 外口落点不同；不能统一返回最近 Warp、当前地图或固定治疗点。
- 内部楼层 Warp 不覆盖入口来源；旧存档没有有效入口记录时应拒绝错误传送，提示玩家出洞后重新进入初始化。
- `callab`/Bankswitch 会破坏 BC/HL；跨 Bank 传递入口坐标必须遵循现有 D/E 保存与恢复合同。

## 楼层地名与物理地图 ID 是两种身份

- Town Map、Save/Continue 使用公共地标 Whirl Islands；地点牌额外显示 1F/B1F/B2F。不要把楼层后缀写进持久地标 ID。
- 同层不同物理地图不重复弹牌；跨层应重新弹牌。Connecting Cave=B1F、Lugia Chamber=B2F 是项目拓扑推定，不应描述成 Gold 原版明文标签。

## Gold 差异必须在清理文档中明示

- Gold 要求 Glacier Badge 才能使用 Whirlpool；REF-376 保留此前项目决定，不要求该徽章。若未来改成 Gold 严格一致，应单独修改资格门禁并验收。
- 自动 Flash 询问、地点牌楼层后缀是 RPP 扩展，不是 Gold 原版行为。
- 事件/物件层不等于物理地图：Gold 的物件、隐藏物品、Lugia 与鱼群遭遇未随 R2 地图移植；不要将“八图已接入”写成“Gold 全内容已完成”。


## REF-407A｜活动地图总表扩展时必须同步当前维护测试与Gold环境

- REF-402A–407A 后活动地图总数为224、方向Warp为763。旧测试中的174/165地图、612 Warp不仅出现在最近专项，也可能藏在Town Map、Save/Continue、Gold边界、Route26、Victory Road、Indigo Plateau及工具门禁测试中；只跑新增地图测试不能替代 `validate_current_project.py` 的110文件当前测试集。
- 新增活动ID的负向注入应从 `active_ids()` 计算下一个未登记稳定ID，再定位对应16字节行和单元格。不要继续替换已经被新地图占用的旧 `$70-$7f` 行字符串。
- Gold `map` 宏的第六字段是 phone service flag，不是 Fly flag。Fly室外策略由Gold environment决定：`ROUTE`/`TOWN` 可用，`INDOOR`/`CAVE`/`GATE`/`DUNGEON` 不可用。OlivinePort 与 VermilionPort 在Gold中均为 `ROUTE`，对应 `johto_map_profile` outside 位必须为1；不要因为名称含“Port”就按室内处理。
- `test_ref374_current_tool_gate.py` 也要随当前 `active_checks` 登记数和新增工具更新；不带Gold根时当前为64项，提供Gold根时额外执行全活动Gold边界审计。
- 224张地图的Gold边界审计保留27条 remap review notes；这些是显式审阅提示，不得静默删除，也不要把提示误报为审计错误。
