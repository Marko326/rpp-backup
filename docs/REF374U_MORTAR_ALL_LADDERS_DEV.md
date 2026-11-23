# REF-374U@｜擂钵山四层全部楼梯方向与空气墙修正（开发候选）

## 基线、状态与边界

- 真实项目导出：`REF-374S.zip`，`常规功能备份` 分支、HEAD `c05a4fc9714195983a3c0575c961081e80487ad2`（正式 REF-373）。其未提交 Worktree 已由先前的 374T 开发包补足为本轮起点 `REF-374T@`，本轮从**已应用 374T 的工作树**出发，目标 `REF-374U@`。
- 仍是开发态；仅交一个 ZIP，两份互斥正向补丁（374T Worktree→374U、干净 HEAD→374U）。不用两条补丁叠加，不制作正式提交日志／隔离补丁，不 Git Commit/Push，不编译或链接 ROM。
- 地图数量仍为 74，原版 Gold `.blk` 和逐格 `.gold_roles.bin`、9/6/2/2 条 Warp 对象及其原始目标、19 个地图 Warp 对象与 22 条双向 Source Warp 路由记录（包含 Route42 三对）均不修改。BANK0 新增执行代码为零，改动仅在现有 ROMX 的擂钵山辅助函数内；编译后实际 BANK 容量尚未验证。

## 视频与根因

`374T.mp4` 末尾 GBPK 输入日志在 10.815～11.837 秒连续按 DOWN、12.389～12.590 秒再次按 DOWN，人物停在 `1FOutside` 的 B1F 楼梯北面，游戏不是没有接收按键。原 `JohtoMtMortarOutsideInternalAheadAllowed374N` 对 `PLAYER_DIR_DOWN` 仅允许从 (33,12) → (33,13)，但 Gold 的 (7,12) 与 (17,28) 也是合法的 `UP_WALL` 站位，其南面分别是 `LADDER` (7,13)、(17,29)。`UP_WALL` 仅禁止**向北离开**和从北面**向南进入 UP_WALL**，不禁止从它向南进入 `LADDER`。旧审计 374Q 的固定字符串断言反而把“只允许 33,12”当作正确合同，导致这两处漏检。

## 四张图的全部十处 LADDER

| 地图 | 梯子目标 (X,Y) | Gold 北侧角色 | 进入及 Warp 审查 |
|---|---|---|---|
| 1F Outside | (7,13) | `UP_WALL=3` | 原来 DOWN 缺失；374U 按目标格统一检查 |
| 1F Outside | (33,13) | `FLOOR=0` | 原来 DOWN 正常；374U 同一目标格检查 |
| 1F Outside | (17,29) | `UP_WALL=3` | 录像复现 DOWN 阻挡；374U 同一目标格检查 |
| 1F Inside | (9,9) | `UP_WALL=3` | 原有目标格判定正确，保持 |
| 1F Inside | (3,19) | `FLOOR=0` | 原有目标格判定正确；东面是不可站立墙 |
| 1F Inside | (5,39) | `FLOOR=0` | 原有目标格判定正确，保持 |
| 1F Inside | (33,41) | `UP_WALL=3` | 原有目标格判定正确，保持 |
| B1F | (3,3) | `FLOOR=0` | 原有目标格判定正确，保持 |
| B1F | (19,29) | `UP_WALL=3` | 原有目标格判定正确，保持 |
| 2F | (3,5) | `FLOOR=0` | 原有目标格判定正确；南面是 `HOP_DOWN=4` |

仅 **1F Outside** 修改 `JohtoMtMortarOutsideInternalAheadAllowed374N`：原来 CAVE #4/#5/#6 只在正确位置、面朝 UP 时允许；这一部分完全保留。LADDER #7/#8/#9 用当前玩家 (X,Y) 与方向得到下一格，再严格对比 `(7,13)/(33,13)/(17,29)`，匹配才将 E 置零。角色类型、朝北离开 `UP_WALL` 的禁止、WALL 和 WATERFALL、真实 Warp 触发时序仍由外层 `JohtoMtMortarOutsideLandDecision374L` 和 `JohtoPilotGateDoorWarpMatched` 把关，不能把这段 helper 直接当作通用穿墙许可。

其他四个 inside LADDER 与 B1F 两个、2F 一个继续采用原有精准目标格检测，无需修改正常的 Gold 地形或原始 Warp。三处 Outside CAVE 的方向限制、三处 Route42 DOWN 地毯、Inside 两处 DOWN 地毯、2F 一处 DOWN 地毯也保持原来行为。

## 新的强制审计与负向注入

- `tools/johto_mortar_all_ladders_374u_audit.py` 读取四张真实 Gold 角色格文件，校对每张图所有 `LADDER=8` 格恰好等于其 Warp 对象记录，计算十处梯子四方向的目标格及来源角色；对原版 `UP_WALL` 的北向禁止、可达入口、附近合法站位向 WALL 格尝试的碰撞结果检查。
- 它执行**ASM 实际分支**的轻量级指令解释（`ld/cp/and/inc/dec/jr/jp/ret/push/pop/call/callab`；Gold 角色读取用原始二进制查表替代），不是只找某段字符串，且不会编译 ROM。基于 374T 原码可明确报告 (7,13) 和 (17,29) 两次 DOWN 漏判；修后均允许。
- `tools/tests/test_johto_mortar_all_ladders_374u.py` 附带重新注入旧版只允许 (33,12) 的方向限制、十项坐标/方向故障、六处楼梯改墙、三处 Warp 坐标篡改和错误版本号。必须看见受损工程被拒绝，不能只检验正常工程。
- 历史 374Q/374O 对旧“来源白名单”的断言改为检查“精确目标格守门”逻辑；原 374N/P/S/T、Gold 角色完整性、Warp 路由以及其他地图专用分派继续保留。新版统一入口将 374U 十楼梯门禁放在前序旧门禁之前。

## 完成与仍待验收

- 有效的最小手机验收：在新版 ROM 中分别从北面按 DOWN 进入 Outside `(7,13)`, `(33,13)`, `(17,29)`；进入 B1F/1FInside 后回到相同梯子、重复走北／南／东西方向；检查不循环瞬移。额外测试 1F Inside 的四个梯子、B1F 两个、2F 一个，及三个外侧 CAVE 和三个 Route42 出口；遇岩壁必须保持阻挡。录像末尾连续 DOWN 能不能走通是本轮的主要验收项。
- 不能直接把静态分支执行等同 CPU 或 ROM 实机；没有 RGBDS 编译、分支位移、MAP/BANK0/ROMX 余量、红蓝/TEST、旧 SAV 和游戏手柄帧级证据。冰之通路已有跳崖边界和有水山洞 Surf 登记遗留继续独立处理。
- 历史统一全量审计有 REF-369/70 图冻结断言，须如实保留失败，不要为了显示通过而删除旧代码检查。每次新增楼梯同时更新 Gold 对象、运行时精准目标格逻辑、实际 STEP_ON/EXIT 判定和方向负向用例。
