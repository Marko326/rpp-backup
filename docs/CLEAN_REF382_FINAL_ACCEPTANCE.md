# CLEAN REF-382@：城都 START 菜单返回白屏修复正式收口

## 1. 基线与版本

- 分支：`常规功能备份`
- 最近已核实 Git HEAD：`f0e46be893eb3c54dab8ee9dd3809a09dea99418`（REF-381，导出历史标记为未 Push）
- 输入源码：本轮用户上传的 REF-382A Worktree；导出 `current_worktree.patch` 显示相对 HEAD 的实际未提交差异，未将 Worktree 误认成已提交 HEAD。
- 当前候选：REF-382A；正式收口：REF-382@。版本由 `tools.rpp_version.update_version` 按项目规则更新 canonical 与唯一活动 DB。
- 用户说明只应用了 REF-382A 白屏修复，没有应用 REF-382B WRAM 候选生成器或其补丁。

## 2. 回归引入范围与根因判断

用户对照反馈：REF-375 正常，REF-376 起出现城都 START 菜单返回白屏。最早关联提交是 `1110cc2ae70f816487f27b70bf9c27663ee72918`（短哈希 `1110cc2a`，`feat(johto): 完成金版漩涡列岛物理洞穴移植`，Version REF-375 -> REF-376）。该提交接入 Gold 漩涡列岛，并加入海水、漩涡、瀑布动画及相关 VBlank 路径。

当前最可信的回归解释是：REF-376 增加的晚 VBlank 地图动画分派/海水调色板恢复工作，与 Window 菜单揭示期间 BG/OBJ 调色板事务争用有限的 VBlank 时间窗口。该判断有版本对照和源码路径支持，但没有 PPU 逐帧 trace 或逐提交 bisect，因此标记为高可信静态根因候选，而不是已证明的唯一硬件根因。

## 3. REF-382 保留的修复

`color/vblank.asm` 保留 REF-382A 的两处时序调整：

1. 在 `GbcPrepareVBlank` 中，Window 自动传输期间若海水调色板暂存仍拥有颜色，先释放 `W2_JohtoSeaPaletteActive` 并请求 BG 调色板更新，再进入 `RefreshPalettesPreVBlank`；避免先准备错误/过期的海水颜色批次。
2. 在 `GbcVBlankHook` 中，地图加载保护通过后，如果 Window 自动传输开启且 WRAM2 的 BG 或 OBJ 调色板标志仍待提交，则本帧跳过可延后的洞穴水面、海水/漩涡及普通移动图块动画分派，让既有调色板提交路径优先。无待提交调色板时，原动画调度继续运行。

保留原地图加载 guard、`W2_DrewRowOrColumn` 行/列互斥、扫描线 `$97` 截止、WRAM Bank 恢复及调色板硬件写入后的真实 ACK。没有通过强制清零待提交标志、跳过实际硬件写入或强制 LCD 恢复来掩盖问题。没有增加 WRAM/SRAM 状态或改变存档格式。

用户已明确反馈：应用 REF-382A 后原城都菜单返回白屏问题解决。此反馈只覆盖用户实际测试范围，不扩写为所有菜单、所有地图、所有硬件版本均完成实机验收。

## 4. Flash 录像误判纠正

此前独立审查将录像恢复后的 Flash 询问误判为菜单返回立即重复询问。后续解析原始 MP4 内嵌 `GBPK-INPUT-LOG`（格式 `gbpocket.inputs.v1`）：183 条事件，其中 174 条按键事件；录制在视频时间 17.261 秒暂停，墙钟 51.592 秒恢复，暂停时墙钟为 17.266 秒，间隔 34.326 秒；暂停期间有 120 条按键事件。

因此恢复录像后的画面不能证明“拒绝 Flash → 打开/退出菜单 → 立即重复询问”。此前该项实测 BUG 结论撤销。本轮不修改 Flash 询问、洞穴访问状态或地图名称牌逻辑。

## 5. 独立保留的 WRAM 生命周期风险

当前 MAP 将 `wMonPartySpritesSavedOAM` 标在 `$CC5B`；`engine/mon_party_sprites.asm::WriteMonPartySpriteOAM` 从 `wOAMBuffer` 向该地址复制 `$60` 字节，写入区间为 `$CC5B-$CCBA`。`wFlashCaveVisitState` 与 `wMapNameSignLastRegion` 分别位于 `$CC95/$CC96`，落在该写入范围内。

地址与写入范围重叠是静态可确认事实；是否在实际调用时序中造成状态破坏，仍需进一步核对完整生命周期/调用条件和运行时证据。用户没有应用 REF-382B 候选补丁，本轮不迁移地址、不修改这些变量，也不将其宣称已解决。它是独立后续审查项，不是本次白屏修复的已证实根因。

## 6. 静态审计与测试

实际执行结果：

- `PYTHONDONTWRITEBYTECODE=1 python tools/validate_current_project.py --diagnose --skip-pytest --timeout-seconds 90`：28/28 现行源码检查通过，0 失败。Gold/Crystal 独立源树未提供，相关输出明确为 `independent source: False` / `gold_viewports: false`；不能称独立原版对照完成。
- `PYTHONDONTWRITEBYTECODE=1 python -m pytest -q --tb=short tools/tests/test_ref382a_menu_palette_priority.py`：11 passed，正常退出。
- `PYTHONDONTWRITEBYTECODE=1 python -m pytest -q --tb=short tools/tests/test_ref375n_auto_flash.py tools/tests/test_ref375r_flash_ui_palette.py tools/tests/test_ref375s_flash_white_peak.py`：90 passed，正常退出。
- `tools/tests/test_rpp_version.py` 输出 44 passed，但测试进程未在外层执行时限内正常结束，故不将其计作完整成功命令。
- `tools/validate_current_project.py --diagnose --timeout-seconds 90 --jobs 4`：28/28 源码检查完成；后续 70 文件 pytest 分组未在本环境正常结束，外层执行超时，没有完整组汇总，不能报告全套 pytest 通过。

源码审计属于静态验证，不等于 ROM 链接、PPU 时序仿真或设备验收。

## 7. MAP、构建及设备边界

- ZIP 附带 MAP 是 REF-382A；MAP 审计显示 ROM0 剩余 69 B（项目最低要求 64 B）。
- MAP 审计同时报告缺少 `patches/RPP_MAP_版本说明.md`、缺少 owner-build fingerprint，且 MAP 与正式 REF-382@ 源码身份不匹配。
- 正式版号从 `REF-382A@` 缩为 `REF-382@` 后，必须由用户本机重新构建并生成新 MAP；当前 69 B 只能作为候选参考，不能作为最终 REF-382@ 空间证明。
- AI 未编译、未链接 ROM，也未生成正式 MAP。
- 用户已确认白屏问题解决；其他菜单、关都对照、海域/瀑布、战斗颜色和不同设备的完整矩阵未全部独立验收。

## 8. 正式提交范围

- 本轮从已核实 REF-381 HEAD `f0e46be893eb3c54dab8ee9dd3809a09dea99418` 到 CLEAN REF-382@。
- 最终提交包含 REF-382 VBlank 修复、正式版本标识、专项测试/入口登记及本次项目文档清理。
- 用户明确要求将本轮内容合并为一笔 Git 提交；这是对项目默认模式 A 的本轮显式例外，不制作工具反向隔离补丁，不拆第二笔提交。
- 建议标题：`fix(johto): 修复城都START菜单返回白屏并完成REF-382正式收口`
- AI 不执行 Git Commit/Push；用户在本地检查补丁和 `git diff` 后自行提交。
