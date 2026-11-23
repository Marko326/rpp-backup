# REF-374J｜冰之通路 1F 额外自动行走 / 滑行边界开发记录

## 反馈与证据

用户 `374I.mp4`（约 30 秒，1F 与 B2F 跳崖连续操作）指出：REF-374I 使 1F 最终可以滑动，但 1F 在落冰后仍多执行一段自动行走；B2F 烟墨侧已能跳落后直接滑行。这是实机可观察回归，不能用仅检查 ICE/滑行方向的旧源码测试当成验收通过。

## 根因及最小修复

- REF-374I 只在 `engine/overworld/player_animations.asm::_HandleMidJump` 完成后补装冰面滑行 heading，未修改跳崖模拟输入的落点约束。
- `engine/overworld/ledges.asm::HandleLedges` 使用两次模拟方向输入；其初始触发已允许第一步移动，第二次模拟方向可能造成第三格越走。
- `JohtoSouthHopLandingGuard` 原有 B2F 烟墨侧 `JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID` + `JohtoIcePathBlackthornGoldHops368C` 的 `takeoff+2` 限位，但**没有**相同的 1F (`JOHTO_ICE_PATH_1F_LOCAL_ID`) 分支。
- 本次只给同一守卫添加 1F 的登记，引用已有 `JohtoIcePath1FGoldHops368D`，由 `.scan` 在 1F 跳后第二格返回 `E=1`，经 ROM0 `CollisionCheckOnLand` 拒绝多余模拟行走。之后 `_HandleMidJump` 清理跳跃输入，再照常启用 REF-374I 滑冰。
- 不改变跳崖允许方向、2 格距离、32 帧起伏动画、滑冰速度、地图资源、关东或其他城都跳崖。无 BANK0 新代码；新判断放在 ROMX。

## Gold 路径（起点 → 最终合法落点）

- 1F：`(35,16) LEFT → (33,16)`；`(35,16) DOWN → (35,18)`；`(36,16) DOWN → (36,18)`；`(37,16) DOWN → (37,18)`。
- B2F 烟墨侧：`(5,8) LEFT → (3,8)`；`(5..9,8) DOWN → (5..9,10)`。
- 10 个两格终点全部保持 Gold ICE 角色；不硬编码滑到哪个障碍处。

## 静态核查、历史盲点与设备边界

- REF-374I 的新增专项只检查跳崖结束 hook 存在、方向合法和 ICE 落点，**没有检查模拟 Joypad 的完整路径与 1F `JohtoSouthHopLandingGuard` 分派**，所以未拦截“跳崖多走一格，然后再滑冰”。
- REF-374J 新检查器直接验证 1F 与 B2F 的 landing guard 分派，模拟 Gold 10 种两格落点，保证 `E=1` 会交给 `CollisionCheckOnLand` 产生 carry 拦截，同时测试移除 1F 分派等故障注入，并登记统一入口。
- 用户侧复测只需对照视频里的 1F LEFT/DOWN：跳跃自身只推进两格，落地后**直接**同方向滑冰，无中间普通自动行走；B2F LEFT/DOWN 不应退化。
- 按项目要求未自行编译、链接 ROM，未 Git Commit/Push。四目标 BANK 空间和设备帧级行为仍待用户验证；本版本不能提前宣布已实机通过。
