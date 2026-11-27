# REF-376E@ — Gold 潮旋踩入强制旋转

Route41 四处 $07 漩涡允许冲浪进入，真实步结束后执行 Gold 16 帧原地旋转／8 帧反向旋转退回／16 帧原地旋转及最终朝向；复用正常坐标、滚屏和 VRAM 条带更新。$36 已消除地块正常通行，浮标不变。保留376D消障与海水、接缝、存档，不新增事件或岛屿 Warp。无新 WRAM/BANK0 指令，未编译或实机验收。详见 `docs/REF376E_WHIRLPOOL_FORCED_MOVEMENT.md`。

## 基线与原版依据

增量基于 376A 导出 + B/C/D 补丁重建的 376D，尚无手机实际376D导出。全量基线为干净 REF-375 HEAD fccc6d636eb66c309aa4d817f42cbebc16d1bb00。

Gold `data/collision/collision_permissions.asm` 定义 WATER_TILE | TALK；`engine/overworld/player_movement.asm` 检测脚下漩涡，`engine/events/forced_movement.asm` 为 step_dig 16 / turn_in 反向 / step_dig 16 / turn_head 反向。`engine/overworld/map_objects.asm` STEP_WALK 每帧2像素共8帧；`engine/overworld/map_object_action.asm` 每4帧 DOWN/RIGHT/UP/LEFT 逆时针转向。

## 实现与限制

静态 role grid 不变，只允许四个精确 live $07 在 Surf 状态成为水域；真实完成步的既有 Ice Path hook 的 Surf 分支触发，排除其他地图、脚本、跃崖、攀瀑、战斗。用目标表查询脚下，验证反向为水格。四处仅南北入口，东西均阻挡。16/8/16 帧同步执行，退回每帧调用两次 AdvancePlayerSprite；UpdateSprites 后写入朝向和站立图像，再由 DelayFrame 提交 OAM。无手改坐标、Rocket spinner flag、重复主循环计步或新存档字段。进入实际一步仍走既有计步及战斗检查。

Bank $52 的376A MAP余量8192 B，局部增加远小于该值；当前 MAP 和实际链接待用户确认。不得自行编译、Commit/Push。静态审计不代表实机验证。
