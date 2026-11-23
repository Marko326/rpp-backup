# REF-375L@｜擂钵山地标修正（开发候选）

## 缺陷和根因

旧 REF-374Z 审查报告指出擂钵山四张活动地图的 `johto_map_profile` 地标均为 32（Route42），而 Gold 浏览表 `JohtoBrowseEntries` 中 33 才是 Mt.Mortar。REF-375K 的源码仍保留该配置。

进一步核对发现还有两张独立的活动槽位数据表 `engine/fly_town_map_helpers.asm`：`JohtoPilotTownMapBrowseIndexBySlot` 的四槽仍为 32，`JohtoPilotTownMapEntries` 的四槽仍使用 Route42 的 (Y=60,X=100) 与名称。仅改 Profile 会使 SAVE/CONTINUE 与 Town Map 不一致，并被 `johto_pilot_migration_audit.py` 的 `active_slot_town_map_tables` 检查拦截。

## 本轮最小修复

- `engine/johto_pilot_runtime.asm`：slot70–73 由 `johto_map_profile 0, 32, MUSIC_DUNGEON2, 0` 改为 `..., 33, ...`，不改变其余标志或音乐。
- `engine/fly_town_map_helpers.asm`：slot70–73 归属 Gold Mt.Mortar 地标 33；Town Map 活动项改为 (Y=60,X=92) 和 `JohtoPilotMtMortarName`，新增 `Mt.Mortar@` 名称。Route42 的槽位及数据不动。
- `data/game_version.asm`：开发版本 REF-375K@ -> REF-375L@。
- `tools/johto_map_name_sign_contracts.json` 和 `tools/johto_map_name_sign_audit.py`：统一四层 Town Map 名称为 Mt.Mortar，移除“洞穴地点牌与宿主 Route42 不同”的旧例外；不更改地点牌显示函数和其他洞穴例外。
- `tools/tests/test_johto_save_location_name.py`：补齐早期只检查 65 槽的过期数组，现行 74 槽所有名称均应能安全显示。
- `tools/tests/test_ref375l_mortar_landmark.py`：核对四个槽位、两个原版 browse 地标、菜单名称读取路径、其他 Route42 槽位，包含错误地标、坐标、名称、浏览索引、菜单调用故障注入。

## 验收边界

当前只做源码和离线表项验证，不执行 ROM 编译、链接、MAP 空间和手机运行。历史 REF-374L/N/O 工具使用过期的版本门禁、早期地图数量与 32 号地标硬断言，其失败属于老阶段假设，不作为本轮修复已通过的证据。只有完成 ROM 与模拟器中的 SAVE、CONTINUE、Town Map 和四层切换验证后，才能视为设备验收。暂不开发自动 Flash 或 Gold 道具/NPC 剧情，不修改已稳定的攀瀑动画。

## 本轮实际执行的离线检查

- `python -m pytest -q -p no:cacheprovider tools/tests/test_ref375l_mortar_landmark.py tools/tests/test_johto_save_location_name.py tools/tests/test_johto_map_name_sign_258.py tools/tests/test_ref375k_waterfall_vblank_safety.py tools/tests/test_ref375j_gold_waterfall_buffered.py`：**59 passed**，包含对四处错误地标、错误坐标/名称、错误菜单取名入口的故障注入。
- `python tools/johto_map_name_sign_audit.py --project .`：**228 项 PASS，零错误**。
- `python tools/johto_warp_field_entry_gate.py --root .`：**175 项 PASS，零错误**。
- `python tools/johto_table_assert_preflight.py --root .`：**3 项 ASSERT PASS**（74 地图）。
- `python tools/asm_symbol_preflight.py`（无 `--build`）：**1,870 个 ASM 文件局部标签检查通过**。
- `python tools/johto_pilot_migration_audit.py --project .`：**1,529 项通过，43 项失败**。这些未通过项为项目早期阶段未随 74 图/新版本迁移的审计等旧约束；本轮和 Mt.Mortar 地标相关的四条错误已消失，`active_slot_town_map_tables` 未报错。不能宣称全量审计通过。
- 历史 `tools/tests/test_johto_mount_mortar_stage_374l.py` 和 `test_johto_mortar_west_route_sign_374r.py` 仍对早期版本号、地图数量及 32 号地标等旧阶段假设有要求；此轮没有为满足它们而改动其他地图行为。
- 两份 PATCH 经过 `git apply --check` / 正向应用 / 反向检查；对剔除 Python 自动缓存的 **3,386** 个文件进行 SHA-256 与 Git 可执行位比对，增量和累计结果一致。未获得用户仓库的真实 `.git` 对象，累计版本的 `c05a4fc9...` 为导出记录声明且沿用此前反向重建的 Git 基线，用户本机必须核对。
