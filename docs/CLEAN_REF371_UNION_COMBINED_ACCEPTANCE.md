# REF-371｜联合洞穴怪力与 REF-370 工具回归合并收口

## 已核实基线与提交范围

- 来源：`REF-371A.zip` 提供 REF-370 工具提交前的历史：游戏功能 commit `93f5bb93ac4cd0ace27f70bdb31d164332f3528f`、工具 commit `130a87edf28950dfcb7aa3bce3bb4203c3fe9131`；用户随后撤销后一笔，并上传 `REF-371A.patch`，其 `RPP-BASE` 为 `93f5bb93`。
- 上传的 `REF-371A.patch` 含 12 个文件改动：REF-370 工具、审计、收口材料，和 REF-371A 联合洞穴怪力/测试/开发版号；不包括 REF-370 已提交的 Surf/Fly 游戏运行代码。
- 对该补丁在工作区快照反向校验通过；反向得到的旧 Git blob 均与补丁记录一致。游戏功能基线依然是 `REF-370@`，本次最终版本为 `REF-371@`。
- 按用户明确要求，这次合并工具/审计和怪力石头为一笔 Git 提交，属于本轮特例，不替换项目长期的双提交规则。

## 本次实际新增游戏功能

- `data/johto_union_cave_runtime.asm`：联合洞穴 B1F Gold 坐标 `(7,10)` 增加一块 `SPRITE_BOULDER`，维持已登记的五个 Warp 顺序；复用既有怪力引擎及烟尘系统，不新设存档事件位。
- Gold 来源 `maps/UnionCaveB1F.asm` `object_event 7, 10, SPRITE_BOULDER`／`UnionCaveB1FBoulder: jumpstd StrengthBoulderScript`。
- 未新增任何道具、NPC、训练师、遇敌或 Rock Smash 实现。

## 验证与边界

- 源码专测：`python -m pytest -q -p no:cacheprovider tools/tests/test_union_cave_strength_371a.py tools/tests/test_johto_surf_preflight.py tools/tests/test_johto_town_map_menu_audit_332.py tools/tests/test_ref370b_kanto_fly_order.py`。
- 专项 pytest（联合洞穴 + Surf + Town Map/Fly）：**47 passed，2 skipped**；`johto_surf_preflight.py --root . --gold ...`：**PASS**（含 Gold WATER 坐标）；`johto_town_map_menu_audit_332.py --project .`：**PASS_STATIC_ONLY**，运行时未验证。
- 对联合洞穴对象表移除唯一怪力石头做负向注入：**1 failed / 2 passed（预期拒绝）**，说明新增测试能够抓到本轮遗漏；`johto_union_b2f_340_audit.py --project . --gold-root ...`：**25 passed，0 failed**；`johto_union_cave_collision_340_audit.py <gold-root>`：**PASS**（地形对照无错误）。
- `johto_union_cave_warp_trigger_342_audit.py`：**13 passed / 1 failed**（`matched_dispatches_all_three_floors`）；`johto_union_cave_portal_audit.py`：有 **1 项失败**（`cave_step_on_ladder_not_directional_carpet`）；两者在反向恢复的 `93f5bb93` 基线上也同样失败，并非本轮石头改动引入。
- `validate_current_project.py --skip-pytest`：**FAIL**，`johto_ice_path_1f_367e_audit.py` 仍冻结版本号 `REF-369@`；`REF-371@` 会使该旧检查器在早期停止。未声称统一入口全通过。
- 用户报告联合洞穴相关场景已测试，但未明确单独确认该石头推动全方向正常；尚无 `REF-371@` 版号对应的新 ROM/MAP 和四目标容量证明。本次未自行构建 ROM、执行真实 Git Commit/Push。
- 冰之通路 B2F 落石延迟保留；城都 Fly 左右轴、白银山、碎岩普通槽位选择仍属 TODO。
