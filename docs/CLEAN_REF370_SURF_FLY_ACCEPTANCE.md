# CLEAN REF-370｜关东 Surf、关东/城都 Fly 阶段收口记录

## 基线与范围

- 输入：用户 `REF-370D.zip`（RPP Mobile 导出 2026-11-17 19:15:32），分支 `常规功能备份`，正式 HEAD `7a05ed8accf2aab1d3134ed01f176798841ac067`，正式显示 `REF-369@`，带有当前 Worktree 补丁。没有 `.git` 或本轮 ROM/MAP。
- 本 CLEAN 目标 `REF-370@`，只整理正式版本标记、TODO、踩坑/交付与本文件。用户要求冰之通路 B2F 的首帧落石延迟保持现状；不新增道具/NPC/遇敌、地图连接、推石或落洞修改。
- `RPP_PROJECT_CONTEXT/patches/current_worktree.patch` 可从用户当前源码反向应用，再正向还原；9 份已存在的变更文件旧/新 Git Blob SHA-1 均与该补丁声明一致，另有 1 个新测试文件可完整删除/恢复。这验证该工作区可由当前补丁恢复，不等同于真实仓库 Git HEAD 命令已执行。

## REF-369 → REF-370 保留的功能净变化

1. **Surf**：`home/overworld.asm` 的 `CollisionCheckOnWater` 在跨 Bank Johto 判定后，关东旧岸边判断恢复真实前方图块编号寄存器 `C`，防止用旧 Bank 调用遗留值比较关东 `tilecoll`。原地图块和城都水域规则不改。
2. **关东特殊 Fly**：`engine/fly_town_map_helpers.asm` 对照 ROM-1.46 调整特殊地点左右顺序，同时使用单独地理锚点索引。保留月见山广场、原解锁事件位和普通地图。
3. **城都 Fly**：`engine/johto_pilot_fly_map.asm` 按 Gold 统一湛蓝/卡吉上下位置及相关 START/愤怒之湖返回索引；愤怒之湖标题改为两行 `Lake of_Rage`，避免侵入 11 格边框。普通城都地图原来 45 项正确，不改；左右轴依然只有愤怒之湖，后续讨论。
4. **工具**：`tools/johto_surf_preflight.py` 和 `tools/johto_town_map_menu_audit_332.py` 增加源级回归限制与负向测试，并新增 `tools/tests/test_ref370b_kanto_fly_order.py`。不能将源码门禁视为完整输入/模拟器模拟。
5. **版本**：`data/game_version.asm` 的 `REF-370D@` 正式整理为 `REF-370@`。未触碰其它游戏运行时 ASM、地图、资源、图块数据、SAV 布局、石头特效或 B2F 显示。

## 验证记录

- 当前源工程 `python -m pytest -q -p no:cacheprovider tools/tests/test_johto_surf_preflight.py tools/tests/test_johto_town_map_menu_audit_332.py tools/tests/test_ref370b_kanto_fly_order.py`：**44 passed, 2 skipped**。
- `python tools/johto_surf_preflight.py --root . --gold <Gold pokegold-master>`：**PASS**，包括 Gold 水域坐标逐格对照；该工具不模拟 ROM 运行。
- `python tools/johto_town_map_menu_audit_332.py --project .`：**PASS**，返回 `errors: []`、`runtime_verified: false`。
- `python tools/validate_current_project.py --skip-pytest`：**FAIL**，旧 `johto_ice_path_1f_367e_audit.py` 冻结 `REF-369@`，升级 `REF-370D@` 或 `REF-370@` 后被拒绝，统一入口在第一道 Ice Path 校验停止；该问题不在本次运行功能变更中。大量历史门禁同样仍硬编码 `REF-369@`；本轮不为了令审计变绿而一次性修改几十份旧脚本，也不能冒充完整全仓审计 PASS。其它历史失败未本次穷举。
- 用户此前明确反馈 REF-370C 的关东/城都 Fly 改动已实测可用。本轮未收到明确针对 REF-370D 两行标题的单独手机验收；Surf 修复仅有用户关于之前能穿越位置现被阻挡的反馈，不宣称全关东全部边界通过。
- **没有自行编译/链接 ROM**，没有 Red/Blue/TEST Red/TEST Blue 新 MAP 或实际 ROM0 剩余字节测量；没有在真实仓库执行 Git Commit/Push。

## 检查器原有缺口与剩余风险

- Surf 旧门禁未在跨 Bank 返回后验证 `C` 仍为真实前方岸边图块；新门禁要求关东分支进行恢复并用破坏性测试确保省略时失败。但寄存器运行时状态与实际岸边实例仍需用户实机回归。
- Fly 旧门禁只守已登记地点和 START/SELECT，不守 ROM-1.46 特殊点顺序和地理跨轴一致性、也未限制 Fly 标题宽度。新审计检查顺序、锚点、城都列表与名称；未覆盖所有字体渲染/存档组合。
- 历史固定版本号的 Ice Path 审计将正常版本升级误报为失败，不影响当前运行源码，但全仓库强制门禁尚未更新，后续需要专门工具维护批次。

## 当前验收边界与后续山洞

- 最小手机复测：关东双子岛和道路海岸正常上岸/撞墙；关东 Fly 特殊地点左右顺序及城市跨轴；城都 Fly 上下、START、愤怒之湖两行标题；普通城都 Town Map；原冰之通路落石/存读档维持原样。
- B2F 已落石出现较晚：用户本轮明确决定保持，不修。城都 Fly 左右轴/白银山：TODO，不改；原旧 SAV D855 污染风险保留。
- **下个洞穴建议**：黑暗洞穴两张已启用的地图（Violet/Blackthorn），先按 Gold 盘点拾取物、隐藏物、NPC 与碎岩／野怪，再只选择一种内容做一小轮，避免与现有 Flash/Surf/Dig/Bike 同时变动。Gold 源 `maps/DarkCaveVioletEntrance.asm` 有 Potion/Full Heal/Hyper Potion 与隐藏 Elixer、4 块 Rock Smash 石；`maps/DarkCaveBlackthornEntrance.asm` 有 Revive/TM Snore 和 1 名赠送 BlackGlasses 的 NPC。该资料是 Gold 设计，不代表 RPP 已实现。

## 提交说明

- 单 ZIP：01 从 REF-370D Worktree 到最终 CLEAN、02 从 CLEAN 隔离工具/测试/文档、03 从正式 REF-369 HEAD 重建完整 CLEAN、04/05 各对应一笔提交日志。
- 01 与 03 **二选一不能叠加**。准备完整 CLEAN 后正向应用 02，仅保留功能并以日志 04 提交；再 `git apply -R 02` 还原工具/文档，以日志 05 提交。用户应先在手机仓库核实 HEAD/工作区，备份额外变更。工具 ZIP 无 `.git`，AI 本轮未实际 Commit。
