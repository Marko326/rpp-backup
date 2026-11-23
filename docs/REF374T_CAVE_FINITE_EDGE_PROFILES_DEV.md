# REF-374T@｜洞穴独立边界、擂钵山南向空气墙保护与 74 图 Surf 库存核对（开发候选）

## 基线与阶段

- 来源为用户导出的 `REF-374S.zip` **未提交工作区**；实际分支 `常规功能备份`，正式提交 SHA `c05a4fc9714195983a3c0575c961081e80487ad2`（REF-373）。已校验随包 `RPP_PROJECT_CONTEXT/patches/current_worktree.patch` 可反向用于重建正式源码基线。
- 本批工作版本由 `REF-374S@` → **`REF-374T@`**；仍是开发阶段，不进行 Git Commit／Push，不编译／链接 ROM；BANK0 不扩展，本轮运行时 ASM 在现有 Johto ROMX 路径。
- 只做共享洞穴最外圈的几何边界精确化与相应工具审计。原版 Gold 地图 .blk／逐格角色、Warp 源目标/序号、CAVE 与 LADDER 踩入触发、向下地毯主动 DOWN、HOP／ICE／PIT／Save／场地技能功能均不改。

## 已定位问题

`JohtoPilotIsClosedOutdoorEdge` 是 Gold 碰撞和两格跳崖前的有限地图边界守门。REF-374S 已修复 `MountMortar1FInside`（40×54 角色格）旧 SOUTH Y=35 错误拦截，正确限制为 Y=53；记录的用户按键录像 `(11,43)→(11,44)`、`(10,42)→(10,43)`、`(8,39)→(8,40)`、`(6,39)→(6,40)` 均是 Gold FLOOR→FLOOR，本批保持此修复。

继续核对 **11 张共享 `.darkCaveClosedEdge` 的已启用 Gold 洞穴图**，旧 RIGHT 对除 Blackthorn Dark Cave 外的洞穴统一使用 X=39，旧 SOUTH 对除 1FInside 外的洞穴统一使用 Y=35。这些门槛对尺寸较小的冰之通路不是准确物理边界；即便下游碰撞仍会阻断地图外格，也不应依赖“下一道判断替第一道修错”。此次按稳定地图 ID 明确区分：

| 地图类别 | Gold 角色格尺寸 (X×Y) | 本批使用的右边界源 X | 本批使用的南边界源 Y |
|---|---:|---:|---:|
| Dark Cave Violet；Ice Path 1F；Mt Mortar 1F Outside／2F／B1F | 40×36 | 39 | 35 |
| Dark Cave Blackthorn | 30×36 | 29 | 35 |
| Ice Path B1F | 20×36 | 19 | 35 |
| Ice Path B2F Mahogany、B3F | 20×18 | 19 | 17 |
| Ice Path B2F Blackthorn | 10×18 | 9 | 17 |
| Mt Mortar 1F Inside | **40×54** | 39 | **53** |

这些数值指当前格已经是最外侧时禁止朝边界外**再迈一步**，不是说最外侧格内的 Warp 一律禁用。NORTH=Y0、WEST=X0 不变；楼梯、洞口、跳崖和真实 WALL/FLOOR 继续经现有各自的下游判断。联合洞穴、呆呆兽井、烧焦塔属于其他边界分派器，本批没有把它们误算进这 11 张或擅改行为。

## 源码与检查器

1. `engine/johto_pilot_runtime.asm`：保留 REF-374S 53 行修复，在 RIGHT 路径选 X=9/19/29/39，在 SOUTH 路径选 Y=17/35/53；默认大洞仍 fail-closed。
2. `tools/johto_cave_edge_profiles_374t_audit.py` 与负向用例：核对 11 个 ID 的前置边界分派、原版逐格角色文件尺寸/合法域、分支完整控制流、北西边界及四处录像 FLOOR 样本；破坏 ID、比较数值、角色长度、角色枚举、版本均能触发失败。此项是**静态源码合同**，不是 RGBDS 或 CPU 执行证明。
3. `tools/johto_surf_coverage_audit.py`：恢复对实际新增 `data/johto_mount_mortar_stage/*.gold.blk` 的来源标签解析，保留限定允许资源目录和后缀，不接纳任意路径。`tools/tests/test_johto_surf_coverage_audit.py`：将旧 64 图测试固定快照更新到实际 74 图、添加新增目录正常解析／错误目录注入，并用只写独立副本、其余文件符号链接的方式重做 Gold .blk 破坏测试。
4. 历史 374 专项版本门槛及其相关测试允许 T 作为后续候选版号；`tools/validate_current_project.py` 将新检查放在最前面并继续运行原有门禁，不删除硬失败来伪造整体通过。

## Gold Surf 库存的独立发现（不是本批新实现）

Gold 逐格 WATER 统计对本批激活图显示：`DarkCaveVioletEntrance` 64、`DarkCaveBlackthornEntrance` 120、`MountMortar1FOutside` 268、`MountMortar2FInside` 172、`MountMortarB1F` 412 个 WATER 格仍被该 Surf 库存检查标识为 **MISSING_SURF**；这意味着库存审计尚未证实它们具备登记的完整 Surf 公共调用链，**不等于本次移除了现有游戏冲浪功能，更不能直接宣称手机完全不能冲浪**。`BurnedTower1F/B1F` 的 Gold WATER 实际为 0（旧测试错误将陷坑当 WATER，已订正）。剩余冰洞各层 WATER=0。该差距作为后续 Field Moves 专项待核，不擅自扩本轮范围。

## 本批验证与实机边界

- `python tools/johto_cave_edge_profiles_374t_audit.py --root .`：需 PASS，11 张地图。
- `python tools/johto_mortar_south_boundary_374s_audit.py --root .`：需 PASS，保留 54 格底边与视频样本。
- `GOLD_SOURCE_ROOT=/path/to/pokegold_1.01 JOHTO_GOLD_SOURCE=/path/to/pokegold_1.01 python -m pytest -q ...`：回归新门禁、374S 与 Surf Gold 库存及相邻楼梯测试；以执行时实际输出为准。
- `python tools/johto_warp_field_entry_gate.py --root .`：应维持 Mt Mortar 原版 Warp 合同；本批不修改 Warp。
- `python tools/validate_current_project.py --gold-root ... --skip-pytest`：**旧阶段门禁仍可能停在冻结的 70 图／REF-369 版号**（即使前面的 374T～374A 和 74 图、Warp 门禁已经通过）。这是历史工具的迁移债，不能宣称统一审计全绿。本批不放宽旧 gate 的行为断言以规避硬失败。
- **未做**：用户手机完整下楼梯／返程测试、四目标 ROM/MAP 和 BANK0 空间确认、旧存档回归；游戏层的“已经修好”仍待设备证据。REF-374J 的跳崖停顿按用户要求维持。

## 接收后的实机验证顺序

先在 1F Inside 录像四处南向 FLOOR→FLOOR 测试，再试 `(5,39)`、`(33,41)` 梯子和 `(11,47)`、`(29,47)` 向下出口；复测外侧 CAVE 返回自动下迈、2F/B1F 梯子上下双向；最后检查 Ice Path B1F/B2F 两区/B3F 的右缘、南缘、正常跳崖／滑冰路径。任何静态 PASS 不替代实机结果。

开发交付严格只有一个 ZIP 和其中两份**互斥**的正向 `.patch`：`01` 基于收到的 REF-374S 未提交工作树，`02` 基于正式 HEAD `c05a4fc...`；二选一，**禁止叠加**。不含 ROM、完整源码或提交日志。
