# REF-376O@ — 376N 审查整改（开发候选）

## 基线与真实 MAP

本轮收到实际 `REF-376N(1).zip` Worktree 及 `pokegold_1.01(3).zip`。导出记录：常规功能备份，HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`，未提交工作区。随包 `current_worktree.patch` 反向还原及正向重放通过；增量以实际 N 工作区为准，全量以此逆向重建的正式基线为准，不冒称独立核实完整 Git 历史。保留手机端七处 JR→JP 修正（runtime 1、name sign 4、bike 2）；实际包与较早 375 导出在 `data/evos_moves.asm` 的既有内容也有差异，实际包的工作区补丁未列此文件，本轮不改变、不强制覆盖其招式表，不将旧导出冒充新基线。

实际 N Red MAP（导出记录版本 N）：ROM0 29 B（低于 64 B 安全线）；Bank $30 7209 B；GetMonHeader `$152c` 至 GetPartyMonName2 `$1591` 间 101 B。Red ROM、Blue/TEST MAP、实际编译日志未随包附带。N MAP 为已取得的历史证据，不能当作 O 的新 MAP；不修改、伪造或通过补丁分发生成物。

## 整改

- AUD-376N-001：现有地点牌 ASM 逻辑正确，不改。分别核对 `.newLandmark` 与 `.storeWithoutShowing` 在显示/取消前完整写入 HL 名称指针和 B 楼层标记；删除任一保存均独立失败。增加首次命名初始化、同层/neutral 取消旧计时和楼层后缀渲染检查；当前静态地名审计 328 项。普通无楼层地点仍返回 0，离洞正常更新身份；neutral 过渡保留原有效地标，不盲目清除楼层。首次读档静默初始化保持原规则，实际读档/渲染仍须手机验收。
- AUD-376N-002：同步 N 真实 MAP/工作区状态，O 新编译证据待提供。
- AUD-376N-003：`GetMonHeader` 保留 HOME 入口和原先 AF/ROM Bank 保存、选择 `BANK(BaseStats)`、恢复 Bank 的过程。将选中 Bank 后的原主体逐指令移至 `engine/compact_mon_header.asm`（固定 $30，与 BaseStats、DecodeCompactMonHeader 同 Bank），直接 `call` 后返回 HOME 再恢复 Bank。禁止用 clobber A/BC/HL 的 `callab` 替换。原主体 BC/DE/HL、wd11e、wMonHIndex、化石/幽灵 specialID、Predef 及数据解码不改；仅多一层返回地址。`Predef` 恢复调用 Bank 后才返回，新增同 Bank ASSERT 及冻结主体/Bank ABI 负向审计。N MAP 中原入口 101 B，新 HOME 包装按 20–23 B 保守估算释放 78–81 B，N 的29 B预计升至107–110 B；不是 O MAP 实测。Bank $30 旧余量足够容纳约 82–85 B 主体，实际分配待用户链接。主门禁加入既有 ROM0 preflight；`--require-fresh-map` 必须有新主体位于 $30 的符号且 ROM0 ≥64 B；符号检查不是源文件哈希/编译真实性证明，仍需真实新构建。新增错误 Bank、缺恢复、主体改坏、29/63/64 B 等负向测试。
- AUD-376N-004：保留 Connecting Cave=B1F、Lugia Chamber=B2F（Gold 连接拓扑推定，不是官方明文楼层）；不更改地点牌运行时、Town Map/Save/Continue 公共地名、地图、碰撞、场地技能、事件或 WRAM/SRAM 布局。B 键冲浪加速仍是独立 TODO。

## 验收

静态整改不是签收：请用 RGBDS 0.5.2 本机重新编译 Red 并提供对应新 MAP/编译日志，确认 ROM0≥64 B、`GetMonHeader` 在 ROM0、`GetMonHeaderBanked376O` 在 $30。另测已有队伍资料/属性/图鉴、普通宝可梦等读取 BaseStats 的入口（特殊化石/幽灵、关东战斗路径如可测试），并统一验收 M/N 的 Dig/Rope、Strength、Bike、地点牌、跨层/同层、Flash、Save/Continue。未接入的城都战斗返回继续待测。Blue/TEST 构建资料未提供；两子洞明确楼层资料仍缺。27 条图块集人工复核提示保留，不算实机通过。

开发补丁单 ZIP 两份互斥 patch；不自行编译 ROM、不正式清理、不在用户仓库 Commit/Push。

## 本轮实际验证结果

- `python tools/validate_current_project.py --gold-root <实际 Gold 源码>`：23/23 源码门禁；238 + 312 = 550 passed，1 skipped，6 subtests passed；82 地图/52方向连接/34岛内方向 Warp，27 人工复核提示保留。
- 三个专项文件 (`test_ref376o_rom0.py`, `test_johto_map_name_sign_258.py`, `test_johto_rom0_space_preflight_262.py`) 合计 43 passed，与现行套件有重叠，不重复计入总数。两处原漏检独立测试均通过（故障被拒绝）。
- 对实际 N MAP 执行 `python tools/johto_rom0_space_preflight.py --root . --require-fresh-map` 按预期 FAIL（缺 O decoder 符号，N MAP 只有29 B）；普通 source-only 门禁 PASS。严格门禁是用户新链接后的接受条件，不声称本轮已编译。
- 未运行全仓历史冻结测试，不代表历史失败已消除。

## P 复审补记（用户后续提供 O MAP）

用户提供 `rppred.zip`，实际含 `rppred.map` 及 `RPP_MAP_版本说明.md`（两处版本均为 REF-376O）。ROM0 110 B、Bank $30 7124 B、GetMonHeader $152C、GetMonHeaderBanked376O $30:$5455；实际较 N 释放81 B，超过64 B最低线46 B。O 的容量项通过，完整编译日志/ROM、手机验收仍缺。P 已升级严格门禁，O MAP 不得用于 P 当前编译验收。详细证据见 `REF376P_AUDIT_EVIDENCE.md`。
