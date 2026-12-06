# REF-374C@｜补齐 40 号道路与烧焦塔 1F 的 Gold 碎岩石（开发阶段）

## 目标和来源

- 基线：用户上传的 `REF-373.zip` 导出分支 `常规功能备份`，正式 HEAD `c05a4fc9714195983a3c0575c961081e80487ad2`，正式版本 `REF-373@`；本轮用户当前已应用的最新开发状态为 `REF-374B@`（原视频验收的 REF-374A 震动，以及用户确认可通行的 REF-374B B2F 空气墙均保留）。
- 本轮开发版本：`REF-374C@`。本轮只补 Gold 原版地图 `maps/Route40.asm` 的 3 块和 `maps/BurnedTower1F.asm` 的 2 块可碎岩石。**月见山广场 `(7,7)` 按用户要求暂不做。**
- 原版 `object_event` 坐标顺序是 X,Y；项目 `object` 宏参数也是 X,Y（输出编码会写成 Y+4,X+4）。不应把源码 `object` 参数误按储存字段顺序颠倒。

## 游戏运行时修改

| 地图 | 原版 Gold 的 (X,Y) | 有效运行文件 | 新对象文字 ID |
|---|---|---|---|
| Route40 | (12,8)、(11,7)、(13,6) | `data/johto_west_sea_runtime_299.asm` | `$2` |
| Burned Tower 1F | (4,3)、(16,13) | `data/johto_burned_tower/REF347_1f_runtime.asm` | `$1` |

- 新对象都使用 `SPRITE_SMASHABLE_ROCK`、`SMASHABLE_ROCK_MOVEMENT_BYTE_2` 和共用 `RockSmashObjectInteraction373A`，所以享受已验证静态链路的 **先关文本框、动态上下 BG 隐藏行、震动、闪烁、隐藏该岩石**；不创造新的动画或过场。
- 仅增加必要的兜底文本指针（正常碎岩由 A 键特殊入口直接处理）；地图再进入时普通碎岩对象允许重生，不新增保存标志，不新增破岩掉落/遭遇。
- Route40 原来没有 Warp，已有一块路牌，仍然没有启用训练师、隐藏物品、其他 NPC 或漩涡岛洞口；`(11,7)` 与 Gold 隐藏 Hyper Potion 背景事件坐标重合，**该道具目前未启用**，未来实现道具时须设计两者共存的交互。
- 烧焦塔 1F 的十四条既有 Warp/PIT/梯子保持原顺序，仍不启用训练师、剧情、道具。B1F 原 Strength 石头、玩家落洞震动路径都不改。场地碰撞源、地图 .blk/role、Sprite 图形编号和存档区均不改。
- 月见山广场保留为 0 块新对象。原 11 块（湛蓝 6、黑暗洞穴 4、冰之通路 B3F 1）不动；项目现为 16 / 原版 17 块 Gold 可碎岩石。

## 验证及自动拦截

- 新检查：`python tools/johto_smash_rock_additions_374c_audit.py --root . --gold-root /path/to/pokegold_1.01`；缺原版目录时也可以独立冻结参考坐标、角色表、两地图对象数、公共震动入口与未改 Warp/路牌。
- 新增 `tools/tests/test_johto_smash_rock_additions_374c.py` 9 项：1 个正向＋8 个负向，分别注入丢岩石、错坐标、错移动类型、破坏 Warp 总数、丢防御文字指针、丢震动保护调用、破坏 FLOOR 角色、开发版号倒退，必须被同一审计识别。
- 已注册到 `tools/validate_current_project.py`，置于冻结的 REF-369 里程碑门禁之前。REF-373O、REF-374A、REF-374B 的旧版号硬约束允许后续 `REF-374C@`，没有放宽功能链路约束。
- 源码静态检查不证明 ROMX/BANK0 剩余空间、不证明角色加载预算、不证明在设备上碎岩和返回地图无异常；**不允许 AI 自己编译 ROM**。用户实际 Termux 的 Red、Blue、TEST Red、TEST Blue 和 MAP / ROM0≥64B 需日后自行核验。
- 已知历史失败不可通过删除旧审计来掩盖。 `REF-348` 历史审计曾固定 `NUM_JOHTO_ACTIVE_MAPS=64`，在当前 70 地图工程上本来就不通过，不能当成此次新增岩石造成的失败。

### 本轮实际运行结果

- `python tools/johto_smash_rock_additions_374c_audit.py --gold-root /mnt/data/review_pokegold_1.01`：PASS，5块坐标及原版源表一致。
- `python -m pytest tools/tests/test_johto_smash_rock_additions_374c.py tools/tests/test_johto_ice_path_air_wall_374b.py tools/tests/test_johto_warp_field_entry_gate.py -q`：**31 passed**（含 374C 的9项正负向测试）。
- `python tools/asm_symbol_preflight.py`：**2135 ASM files PASS**；`python tools/johto_table_assert_preflight.py --root .`：活动表 70 图 PASS；`python tools/johto_warp_field_entry_gate.py --root .`：**168 passed, 0 failed**。
- 373O 的动态边缘、374A 的落洞震动和 374B 的 B2F 空气墙三个专项检查：PASS。
- `python tools/validate_current_project.py --skip-pytest --gold-root /mnt/data/review_pokegold_1.01`：前 7 项 PASS，随后冻结的 Ice Path 1F 检查硬性要求 `REF-369@` 而停止，**统一入口整体 FAIL，未运行后续项目检查**。
- `python tools/johto_burned_tower_348_audit.py --root .`：旧里程碑固定 `NUM_JOHTO_ACTIVE_MAPS=64` 而失败；未修改的 REF-374B 状态同样失败（当前地图数量是70）。
- 单独运行 `johto_pilot_migration_audit.py` 超时，**无新的完整迁移审计结果**，不得引用历史通过数字冒充本轮数据。

## 最小设备验收

1. 40 号道路 (12,8)、(11,7)、(13,6)：三块确实显示；有碎岩技能可选择打碎，震动、闪烁、图块边缘正常；同一张图连续碎掉三块、重新进图后能重生。
2. 烧焦塔 1F (4,3)、(16,13)：两块确实显示且能够碎岩；两端路段可走；附近落洞和梯子仍按旧规则触发。
3. 至少一次无碎岩招式/取消选项，确认对象和对话框没有错误消失、异常残留；若使用旧 SAV，要先备份。
4. 月见山广场不应出现本轮新岩石；冰之通路 B2F 空气墙不回归；已经上传的 `374A.mp4` 不需重复录相同震动。

## 交付约定

本阶段按最高优先级 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 只提供一个 ZIP：01 增量（已应用 REF-374B → REF-374C）、02 累计全量（正式 REF-373 HEAD → REF-374C）；**两份互斥，不能叠加**。不提前准备清理反向补丁或提交日志，不 Commit/Push、不擅自 ROM 构建。


## REF-410E exception

Route40 now follows Crystal object coordinates: (7,11), (6,9), (7,8). The sprite, movement codec and Gold Rock Smash handling remain unchanged. Other maps in this historical note retain their recorded Gold coordinates.
