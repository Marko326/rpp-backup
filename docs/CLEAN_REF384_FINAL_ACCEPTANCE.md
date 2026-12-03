# CLEAN REF-384@ — 联盟物理地图及入场锁门正式收口

正式基线为用户上传的干净 REF-383.zip，分支 `常规功能备份`，HEAD `2b4dce31a30ea29b2c96472bd6ca6a6aff3bfbf7`。增量基线由全量与B–H逐次增量两种方式重建并核对192个累计文件字节/权限；未取得手机最新384H工作区导出，不假定无其它本地变更。用户确认一树的关闭出口符合预期并要求正式收口，后续房间未能实机进入。模式A（3 PATCH + 2 TXT），不代编译/链接/生成MAP/Commit/Push。

## 最终功能

- 新增石英高原联盟大厅、一树、阿桔、希巴、梨花、阿渡房间及名人堂，Gold优先、Crystal独立对照，稳定ID215–221/活动槽94–100。城都101张活动地图、312条方向Warp、56条直接连接、51个浏览地标。
- 23号道路双门与大厅双向接线；大厅至名人堂的原版Warp登记完整，同图集四天王必须重建目标落点。大厅二楼封闭。地图头、方向碰撞、音乐、调色板、共享技能和存档登记完成，不增加Fly目的地。
- 五个挑战房间首次南侧入场自动北行四格、Strength音效、震动及南闸关闭；北门初始关闭，不允许按键开闸。复用六个未占用事件位记录入场，大厅重置、读档恢复。六房独立地点牌，公共地图/Save/Continue仍为Indigo Plateau。名人堂八步北行仅为物理预览。
- 本阶段仅收口物理地图和入场锁门，不含战斗胜利开门、NPC、柜台服务、冠军完整演出、通关和名人堂记录。没有战斗时无法越过第一间房的关闭北门，用户明确接受，使用备份存档恢复。后续房间未获用户本轮实机确认。保持关都联盟及原有存档布局不变。

## 原版与运行合同

大厅9×7、252移动格、完整POKECENTER 96图块；原版双门与Route23对应，入大厅停地毯，回室外门后向南一步。二楼仍封闭。四天王5×9，冠军5×12，名人堂5×7；独立原版图集、固定DAY、原版音乐、地图头及原版边界。Gold优先；Crystal冠军北梯Y=1与Gold Y=0不同，不混用；没有独立Silver源码。保留原版柜台后隔离地面，原版图块/碰撞合同及离线预览数据保留供后续开门，不删除有审计引用的资源。

| 房间 | ID/槽 | 南侧入场XY | 自动步数/终点Y | 南闸块(X,Y) | 北闸初始 |
|---|---|---|---|---|---|
| 一树 |216/95| (5,17) |4/13|(2,7) $2d→$2a|$22|
| 阿桔 |217/96| (4/5,17) |4/13|(2,7) $2d→$2a|$22|
| 希巴 |218/97| (4/5,17) |4/13|(2,7) $2d→$2a|$22|
| 梨花 |219/98| (4/5,17) |4/13|(2,7) $2d→$2a|$22|
| 阿渡 |220/99| (4/5,23) |4/19|(2,11) $3f→$34|$37|
| 名人堂 |221/100| (4/5,13) |8/5|无|无|

入场从真实WarpFound2的wd736.0及南侧坐标触发；五房自动行走、Strength、earthquake 80（±2px、16次两帧及16帧rest）与换块，四天王等待音效，冠军不等。运行碰撞随实际南闸块选择，北门始终关闭。D7CC bits0–5持久入口完成标志，加载图块后绘图前恢复；大厅入口重置且只清自有六位。旧384G房内存档无持久状态，建议从大厅备份开始。名人堂8步仅玩家前行，NPC、接近冠军及通关未完成。地点牌为项目自定义独立房名，不是新增公共地标。

## 26条注册方向Warp（Gold，原版序号一基，XY）

| 来源 | Warp | 来源XY | 目标 | Warp | 目标XY |
|---|---:|---|---|---:|---|
| ROUTE_23 | 1 | (9, 5) | INDIGO_PLATEAU_POKECENTER_1F | 1 | (5, 13) |
| ROUTE_23 | 2 | (10, 5) | INDIGO_PLATEAU_POKECENTER_1F | 2 | (6, 13) |
| INDIGO_PLATEAU_POKECENTER_1F | 1 | (5, 13) | ROUTE_23 | 1 | (9, 5) |
| INDIGO_PLATEAU_POKECENTER_1F | 2 | (6, 13) | ROUTE_23 | 2 | (10, 5) |
| INDIGO_PLATEAU_POKECENTER_1F | 4 | (14, 3) | WILLS_ROOM | 1 | (5, 17) |
| WILLS_ROOM | 1 | (5, 17) | INDIGO_PLATEAU_POKECENTER_1F | 4 | (14, 3) |
| WILLS_ROOM | 2 | (4, 2) | KOGAS_ROOM | 1 | (4, 17) |
| WILLS_ROOM | 3 | (5, 2) | KOGAS_ROOM | 2 | (5, 17) |
| KOGAS_ROOM | 1 | (4, 17) | WILLS_ROOM | 2 | (4, 2) |
| KOGAS_ROOM | 2 | (5, 17) | WILLS_ROOM | 3 | (5, 2) |
| KOGAS_ROOM | 3 | (4, 2) | BRUNOS_ROOM | 1 | (4, 17) |
| KOGAS_ROOM | 4 | (5, 2) | BRUNOS_ROOM | 2 | (5, 17) |
| BRUNOS_ROOM | 1 | (4, 17) | KOGAS_ROOM | 3 | (4, 2) |
| BRUNOS_ROOM | 2 | (5, 17) | KOGAS_ROOM | 4 | (5, 2) |
| BRUNOS_ROOM | 3 | (4, 2) | KARENS_ROOM | 1 | (4, 17) |
| BRUNOS_ROOM | 4 | (5, 2) | KARENS_ROOM | 2 | (5, 17) |
| KARENS_ROOM | 1 | (4, 17) | BRUNOS_ROOM | 3 | (4, 2) |
| KARENS_ROOM | 2 | (5, 17) | BRUNOS_ROOM | 4 | (5, 2) |
| KARENS_ROOM | 3 | (4, 2) | LANCES_ROOM | 1 | (4, 23) |
| KARENS_ROOM | 4 | (5, 2) | LANCES_ROOM | 2 | (5, 23) |
| LANCES_ROOM | 1 | (4, 23) | KARENS_ROOM | 3 | (4, 2) |
| LANCES_ROOM | 2 | (5, 23) | KARENS_ROOM | 4 | (5, 2) |
| LANCES_ROOM | 3 | (4, 0) | HALL_OF_FAME | 1 | (4, 13) |
| LANCES_ROOM | 4 | (5, 0) | HALL_OF_FAME | 2 | (5, 13) |
| HALL_OF_FAME | 1 | (4, 13) | LANCES_ROOM | 3 | (4, 0) |
| HALL_OF_FAME | 2 | (5, 13) | LANCES_ROOM | 4 | (5, 0) |

注册路由正确不表示锁门时可通行；当前五房北门关闭。四天王同图集补入DungeonTilesets，12条方向落点重新计算；保留Continue守卫。历史临时方案不作为最终功能：384G按DOWN开闸及384E预开北门均撤销。

## 实际审计与防回归

- 双路径重建192个累计文件一致。对照Gold/Crystal原版房间、地图头、26条注册Warp、11条南侧入场路径和五房初始/关闭掩码、事件位、独立地点牌。负向用例覆盖同图集表项、错误步数/方向/坐标、掩码、提早开门、事件标记/恢复/重置及地点牌。原静态可达性只证明开放预览，不能替代384H实际锁门状态；原384G测试曾把自动开闸当正确，已以真实锁门合同替代。
- 完整当前门禁首轮发现Save/Continue的预期数组只有95项，实际101项；补齐槽95–100的六个地标45，不放宽其它槽的精确值和16字符限制。游戏逻辑不改。
- 实际命令：`RPP_MAP_REFERENCE_ROOT=<VERIFIED> CRYSTAL_SOURCE_ROOT=<VERIFIED>/crystal PYTHONPATH=tools:. python tools/validate_current_project.py --gold-root <VERIFIED>/gold --diagnose --timeout-seconds 180`。
- 正式REF-384版号复跑：38/38源码检查通过（含101地图边界/0错误，27条审查备注）、83个现行测试文件5/5组，1271项通过、另8项subtests，0失败/跳过/超时。
- 本轮正式清理只将游戏版号从REF-384H改成REF-384；保留所有运行代码和资源。历史A–H文档整合到本文、TODO、踩坑及交付规范；不改已有引用的历史符号。工具隔离与两条补丁路线均须按文件字节、权限回放核对。

## 本机验收边界

正式383旧MAP：BANK0余70B，$58/$59空闲仅为基线。新资源位于$58/$59（各现有容量ASSERT），未编译、链接、生成新MAP；没有新鲜容量证据。保留382遗留Party OAM/WRAM生命周期问题独立待审。本轮用户确认第一房出口堵住符合预期，后续房间未实机看到；请以备份存档复测大厅双门、一树入场/震动/碰撞、存读档及菜单。以后接入战斗开门后需逐房实机验收，不能将静态审计当作已通关。历史全部测试未执行。

## 安装

- `01_REF-384H_to_CLEAN_REF-384_INCREMENTAL.patch`：已应用384H且无冲突的工作区→正式清理。
- `03_HEAD_2b4dce31_to_CLEAN_REF-384_FULL.patch`：干净383 HEAD→同一清理态。01/03互斥，先 `git apply --check`。
- `02_CLEAN_REF-384_TOOL_REVERSE.patch`：清理态→仅功能。应用后按功能日志提交，再 `git apply -R 02_CLEAN_REF-384_TOOL_REVERSE.patch` 恢复离线工具、参考合同和维护文档，按工具日志提交；两笔均保留REF-384@。
- 用户自行核对HEAD、工作区和新ROM/MAP（ROM0≥64B），执行Commit/Push。
