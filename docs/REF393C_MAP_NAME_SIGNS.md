# REF-393C — 地点牌补漏与历史复核

基线：用户上传的 `REF-393A.patch`（导出 BASE `b36277e49a0b651101ba37b0aa67f13b13e9bdb6`）及已交付的393B增量；由388A导出及388/389清理补丁重建，不声称持有实际手机端Git对象。参照独立 Gold/Crystal 资料，特别是 Gold 的 `data/maps/maps.asm`、SilverCaveRoom1/2/3、SilverCaveItemRooms 等地图源码。原版地图标识用于判断真实场所；细分地点牌为本项目的可读性增强，不声称是Gold/Crystal原版弹窗逐字移植。

## 运行问题

`engine/overworld/map_name_sign.asm` 先比较地图身份，再比较有效名称指针及楼层标签。即使稳定ID有分派，若名称/楼层完全相同，`.sameLandmark` 仍会取消提示。这不是缺少地图登记，而是应细分的场所仍共享父地标身份。393B的149个槽位全部有原有分派政策，15张需新增独立物理身份。新增指针不改变Town Map/Save/Continue表。

| 地点 | 旧地点牌身份 | 新地点牌 |
|---|---|---|
| 阿露福研究所 | Ruins Of Alph | Alph Research Ctr |
| 化石盔拼图室 | Ruins Of Alph | Kabuto Chamber |
| 菊石兽拼图室 | Ruins Of Alph | Omanyte Chamber |
| 化石翼龙拼图室 | Ruins Of Alph | Aerodactyl Chamber |
| 凤王拼图室 | Ruins Of Alph | Ho-Oh Chamber |
| 遗迹内部大厅 | Ruins Of Alph | Alph Inner Chamber |
| 白银山第一、二、三室 | Silver Cave | Silver Cave Room 1/2/3 |
| 白银山道具支洞 | Silver Cave | Silver Cave Annex |
| 铃铛塔前入口、后门 | Ecruteak City | Tin Tower Entry / Tin Tower Back |
| 卡吉商店（基地特殊入口） | Mahogany Town | Mahogany Mart |
| 满金地下机关房 | Underground | Switch Room |
| 洛奇亚房间 | Whirl Islands B2F | Lugia Chamber B2F |
| 关都联盟六房间 | Pokémon League | Lorelei's Room / Bruno's Room / Agatha's Room / Lance's Room / Champion's Room / Hall of Fame |

白银山原版是 Room 1–3，不推定为1F–3F；道具支洞为一张地图含两间，采用同一Annex身份。洛奇亚B2F为既有拓扑推定楼层，保留不改。关都联盟通过既有特殊tag表，不增加新渲染机制。关都Navel Rock的两间传说宝可梦区域实际共用一个map ID，旧独立Ho-Oh常量指向未用头部，暂不按虚构地图ID拆分。旧关都/群岛的明确无牌规则（地下通道、石英高原外部、未知区域）及原普通民宅、道馆、精灵中心、门房、电梯规则不变。首次Continue仍静默初始化，同名同层不重复弹牌。

## 验证

- 全149城都活动图的原有合同与实际分派核对，新的15处独立名称指针（不允许回退为父地标），135个命名地点的实际渲染宽度（最多18格），关都联盟6处特殊标签及字符串表的索引核验。
- `python tools/johto_map_name_sign_audit.py --project .`：751项静态检查通过。
- 地点牌、城都门房、联盟、喇叭芽、铃铛塔、阿露福、火箭队、广播塔、地下通道及393B配色相关134项pytest通过；不称为全量回归或实机验证。
- 新增4项错误注入：拼图室退回父地标、白银山退回父地标、超宽地点牌、关都联盟特殊索引错误。
- 仅修改地点牌ROMX区、版本字符串及工具/文档。不改地图块、碰撞、Warp、音乐、调色、WRAM/SRAM、Town Map名称；版本字符串长度不变。没有RGBDS独立编译及新MAP，不能保证链接余量和实际显示效果。
