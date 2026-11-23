# REF-374S · 擂钵山 1F 内侧真实空气墙修复（开发候选）

## 依据

用户 `374R.mp4`，视频末尾有 `GBPK-INPUT-LOG` 输入事件元数据。将实际长按 DOWN 的时间区间与录像中主角位置、原版 `pokegold_1.01` 的 `MountMortar1FInside` 角色地形对齐，发现四处 `FLOOR→FLOOR` 被拒。

| 录像时间约 | 主角 Gold 格 (X,Y) | 预期下一格 | 原版角色 | 现行异常 |
|---|---|---|---|---|
| 5.5 s | (11,43) | (11,44) | FLOOR→FLOOR | DOWN 不前进 |
| 7.3 s | (10,42) | (10,43) | FLOOR→FLOOR | DOWN 不前进 |
| 9.4 s | (8,39) | (8,40) | FLOOR→FLOOR | DOWN 不前进 |
| 10.3 s | (6,39) | (6,40) | FLOOR→FLOOR | DOWN 不前进 |

坐标通过画面模板和 Gold 地形匹配推定，不是该视频自带的实时坐标字段；输入日志不随补丁一起打包。

## 实际根因

`engine/johto_pilot_runtime.asm :: JohtoPilotIsClosedOutdoorEdge` 在分派到 `.darkCaveClosedEdge` 后，所有向下移动都走 `.darkCaveSouthEdge`：原先 `cp JOHTO_DARK_CAVE_HEIGHT * 2 - 1`，即 Y=35，来自 18 区块高的旧洞穴；而 `MountMortar1FInside` 的 Header 为 20×27 区块，角色网格 40×54，源格 Y=35~52 的下一格仍在地图内。预边界错误早于后续逐格 Gold 地形判定。

## 修复

将南边界分成按稳定地图 ID 的两路：

- `JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID`：源 Y<53 可以继续运行 Gold 碰撞，源 Y>=53 仍禁止下越界。
- 其他共用洞穴：继续源 Y<35 才能向下，不扩大已有边界。

不改 Warp、出洞自动迈步、地点牌、HOP、角色地图、Surf、瀑布或游戏版本外的任何其他运行行为。地图新增入口没有提前开放。

## 地点牌

录像显示了 1F 外侧、1F 内侧两张不同的物理地图。它们都属于**真正的 1F**，因此 REF-374R 对换图后重复弹 `Mt.Mortar 1F` 是预期行为。若从真正的楼梯进入 B1F/2F，分别使用已存在的 `Mt.Mortar B1F` / `Mt.Mortar 2F`，本轮无改变。

## 审计与边界

`tools/johto_mortar_south_boundary_374s_audit.py` 做源码分支顺序、角色表长度、四组实际录像目标格和边缘 fail-closed 合同检查；`tools/tests/test_johto_mortar_south_boundary_374s.py` 注入错误上界、错误地图 ID、反转条件、地形篡改和旧版号。该验证不是 CPU 模拟、真实 ROM 或设备回放。

仍未进行四目标 ROM/MAP 空间、Bank 余量与手机可玩性验收；不编译、Commit 或 Push。
