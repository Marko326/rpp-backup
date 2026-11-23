# REF-375B@ — 擂钵山 Waterfall 向上攀瀑（独立开发阶段）

## 范围与前置状态

- **增量基线：** 已交付的 `REF-375A@` Flash-only 工作树。未收到用户手机端新增源码导出，因此不能保证手机仓库与该快照完全一致。
- **正式 Git 基线：** 之前核实的 `c05a4fc9714195983a3c0575c961081e80487ad2`／REF-373，未收到更新后的已提交 Git HEAD。
- **本期只有 Waterfall 向上攀登**。Flash 不调整，Mt.Mortar Landmark 32→33 不做（留给 375C）；旧 374K/369 总审计暂不整体重构；没有道具、隐藏道具、NPC 或剧情的移植。
- 无 ROM 编译/链接、BANK0 空间证明、手机画面或新旧存档动态验收，不提交 Git。

## 行为

- 原版 Gold 1F Outside 角色格总数 40×36，只有 x=16–23、y=18–23 的 **48 格 WATERFALL=9** 允许攀登，不修改任何 Gold `.blk/.gold_roles.bin`。
- 玩家必须正在 Surf、朝 UP、前方格是 WATERFALL、有 Waterfall 招式和 **Rising Badge**。A 键和宝可梦菜单共用地点与徽章检查，菜单仅在对应宝可梦具有 Waterfall 时列出。
- 确认后以原来 Surf 角色进入逐步向上移动；采用既有逐格地形和精灵碰撞判断；上方为普通 WATER 时停止，不能通行墙、普通岩壁、离开地图或跨越其他区域。自动攀登中忽略其他方向键，且不抢占脚本模拟输入/跳崖移动。
- 角色自动攀爬时略过每格中毒/孵蛋计时及随机遭遇；结束后恢复普通冲浪、输入和移动流程。不要求进入 Warp 或改变场景图块。
- Waterfall 的**从上往下顺流滑落**仍未在本期移植；对原版完整行为来说此项未完成，另列实机验收与后续开发，不假称已完成原版全部攀瀑机制。
- `wWaterfallClimbing` 复用现有 `wWastedByteCD3A/wPokedexViewForm` 的非同时使用期字节，不扩充存档数据。由于跨菜单/异步状态需手机核验，此别名复用仍保留实机风险。

## 源码测试与验收

- `python -m pytest -q tools/tests/test_ref375b_mortar_waterfall.py tools/tests/test_ref375a_mortar_flash.py` — 独立源码合同、Gold 48 格、故障注入和 Flash 回归。
- `python -m pytest -q` 的指定楼梯、Surf、地点框、Ice Path 相关旧测试，仅可作为源码回归，不等于 ROM 实测。
- `python tools/johto_warp_field_entry_gate.py --root .` 和 `python tools/johto_table_assert_preflight.py --root .` 属静态工具门禁。
- 待手机：从下面八格 `(16..23,24)` 对正上方瀑布；缺徽章、缺招式、非 Surf、朝错方向一律不能攀；满足条件自动走到上方普通 WATER `(16..23,17)` 并停止；途中 A/方向/SELECT 不造成额外移动，正常冲浪可恢复；冰之通路滑冰和其他山洞保持不变。
- ROM 链接及各 Bank 空间（特别是 ROM0）未检查，需用户在实际环境执行四个目标 ROM/MAP 构建后核实。

## 已知限制

- 本版本先交付**向上**攀瀑开发候选。Gold 原版的下行/滑落尚未移植，不能宣称 Waterfall 完全还原。
- 旧 REF-374K/369 阶段性“未开放地图／70 张地图”断言仍与当前 74 图状态冲突；相关审计未被当作已通过。
- Git 增量和全量补丁是二选一，不能叠加；工作区没有 `.git`，不执行 Commit/Push。
