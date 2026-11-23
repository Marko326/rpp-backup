# REF-374A@｜烧焦塔／冰之通路落洞震动复用动态 BG 隐藏行（开发候选）

## 来源与边界

- 仅以用户第一份 `REF-373.zip` 的干净源码快照为本轮增量/全量起点；导出声称分支 `常规功能备份`，HEAD `c05a4fc9714195983a3c0575c961081e80487ad2`，旧游戏版号 `REF-373@`。ZIP 无 `.git` 对象数据库：确认了导出清单与源码，不能独立重算并证明原 HEAD 的 Git Tree ID；补丁需在用户真实 Git 工作树 `git apply --check`。
- 开发版本按要求为 `REF-374A@`，**不是正式 CLEAN 或 Git 提交**。不修改自动导出的 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt`。
- 目标仅是扩大 REF-373O 原有 **当前地图环形 VRAM 指针 + VBlank 隐藏行**的场景覆盖。此前已验证的碎岩互动、±2px 震动、文字窗口生命周期不变；不新写冗余 VRAM 复制、静态黑边或 LCD-off 逻辑。

## 真实源码调用链和改动

| 触发 | 老路径 | REF-374A 改动 |
| --- | --- | --- |
| 烧焦塔玩家由 1F PIT 落 B1F | `JohtoEnterMapAnimationDispatcher` → `JohtoBurnedTowerFallEntryAnim` → `JohtoBurnedTowerEarthquake16` | 已经 `GBFadeInFromBlack`、完成 16 个 skyfall offset 后，在 Strength 音效及 ±1px/16 步地震**之前**远调用 `RockSmashPrepareVerticalMargins373O` |
| 冰之通路 B1F 玩家踩 #3～#6 PIT | 同一个 `JohtoBurnedTowerFallEntryAnim` | 自动共用上述调用；普通楼梯未经过 `.fall` 选择器 |
| 冰之通路 B1F 怪力石头进入四坑 | `JohtoIcePathB1FCheckStoneDrop369B` → 记录/隐藏石头 → 60 帧 pause → `JohtoIcePathGoldQuake369M` | 在 60 帧 pause 之后、Strength 音效和 ±2px/16 步 quake **之前**远调用同一隐藏行准备 |

共享函数位于 Bank `$38` 的 `engine/overworld/field_moves.asm`，上述两处调用位于各自独立 ROMX Bank，通过已有 `callab` 和 HOME `Bankswitch` 还原调用方 bank；没有新建 BANK0 运行时代码。最终 ROM Bank 空间仍须用户编译/map 核实。

共享准备继续只在 `hSCY` 16 像素对齐、`wMapViewVRAMPointer` 偶数行时有效，先等现有 REDRAW 队列空闲；上下各 2 个隐藏 Tile 行通过标准 40B 共享缓冲安排两次 VBlank 行绘制，保持 CGB Tile/Palette 同步。**没有改变地震本身的幅度、步数、帧间隔和 SCY 基线恢复。** 在正常条件下准备会在震动前额外使用至少 2 个 VBlank/显示帧；如果旧队列仍忙，还可能多等，必须由用户对照 Gold 视频验证视觉节奏。守卫条件不满足时函数直接返回，不会写入可视行；这并不保证所有特殊滚动状态无边缘异常。

明确不做：

- 不更改电梯独立 `ShakeElevator`、战斗 Window 摇晃或碎岩已有震动核心。
- 不更改石头事件位/存档布局、地图 Warp 编号、角色 ID、怪力烟尘、纹理、色板、音效数据、黑色 PIT 淡入流程。
- 冰之通路 B2F 之前证实无效的 pre-fade `UpdateSprites` **不恢复**；已落石头在玩家落地后才显示的遗留问题仍未解决。
- 不顺带启用道具、NPC、训练师、遇敌或城都 Fly 左右方向。

## 检查机制、负向注入及局限

旧版 REF-373O 审计只保证碎岩的调用点和隐藏行地址，未覆盖两个坠落震动运行路径。新增 `tools/johto_fall_shake_margin_374a_audit.py` 按实际函数段核验：玩家 skyfall 完成后才准备、石头 60 帧 pause 后才准备、两者均在 Gold Strength SFX 和 SCY quake 前准备；保留普通地图入口、Gold ±1/±2 幅度与 16×2 帧、原事件和 B2F 不预刷新；数学枚举 32×32 BG 16 种偶数行起点，不覆盖 18 行可见区。

新脚本含六个内存中故障注入，必须识别：删掉玩家保护、删掉石头保护、把保护误插入淡入之前、把石头 60 帧改成 30 帧、把上缘 -2 行误变 -1 行、把下缘 +18 行误变 +17 行。不会污染实际文件。

同时把旧 `verify_ref373o_dynamic_shake_guard.py` 和新脚本加入 `tools/validate_current_project.py` 开头的强制检查列表，并允许旧专项接受 REF-373 或当前 REF-374A 开发版号，不会因正常加开发字母被误判为震动算法错误。

静态检查能检测调用顺序和硬编码坐标错误，但**不能验证 ROM 构建、bank 布局、实际 `wTileMap` 在每帧的内容、CGB/DMG VRAM 时序、连续进洞状态和实机花屏**。默认只能叫开发候选，用户完成手机回归才能讨论 CLEAN。

## 最小设备复测建议

1. 烧焦塔 1F 选至少两种不同落点（靠地图边缘的一处优先），确认黑色淡入、从上坠落、16 步 ±1px、音效、底/上边缘与地图重新进入；普通楼梯不得多等两帧或出现震动。
2. 冰之通路 B1F 四个 PIT 各踩一次，对应 B2F 到达位置、同一玩家坠落动画、保存与读档、不反向传送、夜间洞穴图色；**不要把已落石首次出现延迟误写成已经修好**。
3. 冰之通路 B1F 四石头各推入坑至少一轮，检查 60 帧 pause、Strength 音效、16 步 ±2px、16 帧尾停、文字、灰紫/边缘及多次进图存档；特意在滑冰后相机位置变化的状态下测试。
4. 原碎岩湛蓝市走动后连碎两块、取消、对话框及 Start；电梯/关东怪力/战斗屏幕对照保持不变。
5. 用户在 Termux 以真实工程构建四目标 Red、Blue、TEST Red、TEST Blue，并检查 ROM0≥64B 和各 ROMX/图块资源余量、MAP 和旧 SAV；本轮 AI **未进行 ROM 编译/链接**。

## 补丁与验收

开发阶段严格只交付一个 ZIP 内两份互斥的 `.patch`：01 为导出 REF-373 干净源码 → REF-374A，02 为该已核实导出 HEAD 基准 → REF-374A。由于这次新 ZIP 没有用户已安装的 A/B 中间候选，两个补丁内容和基准**事实上相同**；为遵守两种路径交付，各只标记自己的前置状态，**不可叠加**。不提供反向工具隔离补丁和 Git 日志，也不擅自 Commit/Push。

## 本轮实际离线执行结果（非 ROM/手机验收）

- `python tools/asm_symbol_preflight.py`：2135 ASM PASS；`python tools/johto_table_assert_preflight.py --root .`：3 表 PASS；`python tools/johto_warp_field_entry_gate.py --root .`：168 项 PASS。
- `python tools/johto_fall_shake_margin_374a_audit.py`：PASS，包括 6 个内存中故障注入；`python tools/verify_ref373o_dynamic_shake_guard.py`：PASS，保留两项环形行越界负向检查；`python tools/johto_burned_tower_348_motion_cadence.py`：PASS，含 3 项旧负向测试。
- `python -m pytest -q tools/tests/test_ref348_gold_video_sound_hotfix.py`：5 passed；更广泛的四组历史测试为 **33 passed / 6 failed**，六项版本条件仍冻结为 `REF-369@`，不等于本轮 quake 运行故障。
- `python tools/johto_pilot_migration_audit.py --project .`：**1522/1560 通过，38 失败**。完全相同的干净 REF-373 输入为 **1527/1560 通过，33 失败**；新出现的 5 项具体是 `johto_route35_live_actual_game_version_and_active_count`、`johto_park_live_version_286_and_26_active`、`johto_park288_version_288_and_unified_version`、`johto_route36_seam289_in_rom_unified_version_label`、`johto_corridor294_version_and_28_active`，均含旧版本强断言，升级开发字母后不再匹配。**不能称为总迁移审计通过**；其余 33 个老失败原样存在。
- `python tools/validate_current_project.py --skip-pytest`：新增的两道震动检查在统一入口早期实际 PASS；之后照旧停在 `johto_ice_path_1f_367e_audit.py` 的过时 `REF-369@` 要求，未宣称后续检查已执行。
- `python -m py_compile`（本轮改动的 3 个工具 Python 文件）：PASS。编译的是离线 Python 工具字节码，**没有调用 RGBDS，也没有编译 ROM**。

旧 REF-369M 的 Gold quake 审计还期望已经过时的源码注释 `restore before static wait and text`；在干净 REF-373 基线也同样报错，不是 REF-374A 新增的 SCY 恢复错误。旧失败记录保留，未来应以独立维护任务逐项更新合法合同。
