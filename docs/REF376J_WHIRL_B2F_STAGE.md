# REF-376J@ — 漩涡列岛 B2F 与瀑布阶段候选

B2F（ID58、slot80）接入原版地形、156 WATER、24 WATERFALL、$2E 边框及三对内部梯子，81活动登记图／246方向 Warp。复用擂钵山 Waterfall 上升、自然下冲与 VBlank 安全瀑布动画；Gold 原版编号不变，洛奇亚洞穴仍封。东北岛余两处右跳在 Surf 可用（徽章许可且队伍有 Surf）时恢复，避免无 Surf 的单向卡死。静态有向模型有 Surf 时可达1017格、无 Surf 时650格，均能返回外口；无需 Waterfall 即存在回程。保留 Flash 跨层、地图名称和原始资源，事件类不改。ROM0 指令字节不增加，WRAM/SRAM 布局不变；最新手机 MAP 未提供，未编译或实机验收。Dig/Rope 与 SURF-SPEED-01 保留待办。详见 `docs/REF376J_WHIRL_B2F_STAGE.md`。

## 运行时合同

- 基于已交付 REF-376I@ 全量补丁逆向检查与本地重建；全量基线仍为 REF-375@ / fccc6d636eb66c309aa4d817f42cbebc16d1bb00。未收到手机最新工作区/MAP，不能认定实机验收。
- B2F 10×18 blocks / 20×36 cells；三条梯子 #1/#2/#4 对应 B1F #7/#8、SW #5，站立到达、踩入触发；#3 Lugia chamber 封闭。原始 .blk、角色数组和合同未改。
- 24 个瀑布格位于 x=12,13 / y=14..25；复用 Mount Mortar 水流：纵向从水格进入，无招式时下冲，Waterfall 由 A/Party 两路授权向北攀升，结束于普通水格。用 Z 结果的跨 Bank 探测包装器，避免 RST $18 破坏坐标和 A 返回值。复用 $40 VBlank 缓冲动画，不改旧动画资源或新增内存字段。
- 恢复 NE (12,8)/(12,9) 两处原版右跳，执行前要求现有 Surf 徽章许可及队伍会 Surf。无 Surf 时保持封闭，保存/恢复 wWhichPokemon、wWhichTrade。静态通路模型有 Surf（有/无 Waterfall）1017 可达、全部可返、所有已开放梯子可达；无 Surf 650 可达、全部可返，连接洞穴不可达。模型非 CPU/VRAM 实机证明。
- 下一阶段仅接通洛奇亚洞穴地形，不移植洛奇亚事件；另立 Dig/Rope 多入口安全回程及 SURF-SPEED-01。

## 设备验收

B2F 三对梯子往返、Flash 照明跨层、宽高边缘与 $2E 边框、瀑布静止/下冲/攀升（A 与 Party）、NE 右跳、连接洞穴完整回程、原有擂钵山瀑布及潮旋、存读档。未自行编译 ROM、未正式清理或 Commit/Push。Bank 实际余量由用户新 MAP 核对。
