# REF-412A@ — 阿露福遗迹 Crystal 物理接入预审（未链接）

基线：正式 REF-411，分支“常规功能备份”，导出 HEAD `c317cc855961989424def28ce3dc5ada09829993`。本轮仅完成 412A 预审与可复用的拼图室资源，不是8图运行版本。除候选版本号增加1字节外，不改变游戏运行代码、原图、碰撞、Warp、WRAM/SRAM 或存档。当前仍为232活动图/790方向Warp/58连接/51地标。普通玩家不能进入隐藏房；不要把候选素材当成可玩地图。

## 资源和状态

沿用 409E 已有五套隐藏房资源及 Gold 图形/配色优先转换器。增加 `data/johto_alph_crystal_preflight/`：独立拼图室共享图集、metatile、配色标签、四种 4×5 地图块及 8×10 离线角色格。逐像素与配色标签比对，46/96槽（Gold 42，Crystal 4）；未改变 Gold 现用图集及五套隐藏房资源。四种状态为 closed_unsolved/open_unsolved/closed_solved/open_solved。原版闭墙 `$2e` 与开墙 `$30`、未解谜地面 `$01/$02` 与已解谜落穴 `$18/$19` 独立组合。离线角色编码明确为 FLOOR/WALL/PIT/WARP_CARPET_DOWN/CAVE，不能直接当运行碰撞 ABI。

| 家族 | 道具房候选ID | 文字房候选ID | 中央大厅落点 (x,y) |
|---|---:|---:|---|
| Kabuto | 232 | 233 | (15,3) |
| Omanyte | 234 | 235 | (3,21) |
| Aerodactyl | 236 | 237 | (15,24) |
| Ho-Oh | 238 | 239 | (3,15) |

候选ID目前仍为空闲，不写入固定ID或活动槽表。原版32个事件中，4个条件隐藏入口、8个DOWN地毯、12个PIT触发，8个FLOOR仅到达。原版 `GetDestinationWarpNumber` 先检查碰撞；`CheckWarpCollision` 不将普通 FLOOR 判为 Warp；`CheckDirectionalWarp` 区分地毯；`CheckTileEvent` 将 PIT 分派为 FALL。不能用 FLOOR 回传道具房。记录0基源/目标序号及原版落点；道具房回拼图室原坐标(4,0)是洞门，RPP候选回落(4,1)普通地板，需在运行时验证自动迈步与朝向。检查地毯向下接近、从道具房到落穴、文字房到中央大厅及大厅至现有出口，已解谜的拼图房仍有绕过落穴的几何路径。几何验证不替代CPU运行、角色动画或存档验证。

## ROM 预算（不是链接结果）

随正式411导出的红版MAP：ROM0余70B，BANK $6C/$6D空闲。建议两组 ROMX：$6C 放拼图/道具/化石盔文字房，$6D 放其余三文字房。按每套1536B图形+1024B metatile+96B保守配色预算、实际地图/角色格和每BANK 512B头/对象预算，估算9330B/9830B；各另留2048B代码，余5006B/4506B。真实表项、跨BANK调度、其他BANK容量与链接分配尚未确认。ROM0仅候选版号预计余69B，非新MAP实测。

## 验证及下一步

- `python tools/johto_alph_crystal_412a.py --reference /参考包根目录`：复用409E及390A全原版重放；核对四态、32事件、ID占用、资源SHA256、地图可达、未链接门禁。生成时追加 `--write`。
- `RPP_MAP_REFERENCE_ROOT=/参考包根目录 python -m pytest -q tools/tests/test_ref412a_alph_preflight.py tools/tests/test_ref409e_alph_crystal_stage.py tools/tests/test_ref390a_alph.py`：本轮12通过，覆盖负例：PIT中途穿越、原版碰撞门禁漂移、候选ID冲突及历史资源负例。
- 本轮未编译/链接（遵循项目规则）、未创建新MAP、未运行手机模拟器；不得宣称全局门禁通过。用户本机按Red/Blue/TEST流程核对版本、旧遗迹入口和存读档即可；没有新地图可验收。
- 下一步412B：实现8图活动登记和描述符、独立图集与配色/动画隔离、移动角色ABI、物理落穴运行分派及必要门位；复用已有坠落动画与黑屏切图，先做可控入口及无循环安全回程，再验证各地图Save/Continue、Dig/Rope、地图牌/音乐、红蓝TEST。4个正式机关、拼图小游戏、道具、未知图腾及研究员内容后置；入口不满足安全条件前保持关闭。

开发交付为同基线的01增量和02全量，两份互斥，先`git apply --check`再应用其中一份。本轮不制作正式清理三件套，不代用户Commit/Push。
