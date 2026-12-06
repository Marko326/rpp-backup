# REF-410E：Crystal Route40 布局 + Gold 视觉资源 + Battle Tower 静态动画保护

基线：REF-410D。版本：REF-410E。

## 已接入

1. `Route40.runtime.blk` 改为 Crystal 原版完整 10×18（180 metatiles）布局，不再只改北部13块。
2. Route40 仍加载项目 Gold Johto tileset。逐项核对34个不同 metatile：Crystal/Gold 的 metatile定义字节、collision 四象限、每个8×8 tile的像素和 palette tag 均相同，因此无需导入 Crystal 普通道路图形或颜色。
3. `Route40.roles.bin` 按 Gold collision 定义重新生成。Crystal Route40 水面为430格；东边界和南边界角色保持不变，西边界北部有3格由墙变地面（原本无西向连接）。
4. 三块 Rock Smash 对象改为 Crystal 坐标 `(7,11)`, `(6,9)`, `(7,8)`，仍使用项目 Gold smashable-rock sprite、movement codec 和通用 Rock Smash 行为。
5. 路牌移动到 Crystal `(14,10)`，继续使用 Gold 路牌图形及文字。
6. 对战塔室外在 VBlank 动画分发前按 tileset ID 跳过 cave/sea/stock water+flower 动画，避免固定 `$14` 水动画和 `$03` 花朵动画覆盖静态专用图集。只影响 `JOHTO_BATTLE_TOWER_OUTSIDE`，普通 Route40 的水面/花朵动画不受影响。

## 暂未接入

- Crystal Route40 的 Monica、普通NPC及训练师对象/事件脚本。
- 隐藏道具坐标 `(7,8)`：该格同时是 Crystal 原版第三块碎岩位置，必须实现碎岩移除后的隐藏道具交互及事件旗标后才能开放；当前仅在清单中记录，不创建假道具事件。
- 对战塔大厅 Crystal 专用室内 palette 仍待单独完成 RGB/palette-slot 复核；本版不宣称大厅已完全原版还原。
- 对战塔电梯、走廊、对战房和对战服务仍关闭。

## 兼容性

- 活动地图数229、方向 Warp 779不变；未新增地图 ID、Warp、WRAM、SRAM或存档格式。
- 40号道路有34/180 metatile变化。原本可站立位置与水陆分布按 Crystal 原版改变；升级前备份存档并离开 Route40。
- 40号道路南/东连接边界的碰撞角色已逐格核对；仍需实机检查滚动、Surf和跨图连接。

## 验证

`python tools/johto_battle_tower_410e_audit.py --reference /path/to/RPP_MAP_REFERENCE_VERIFIED`

该审计会重放 Crystal Route40 原始布局、Gold/Crystal 34个差异 metatile 的 Gold 图形/调色板标签/碰撞等价、430水格、东/南连接边界、三块碎岩坐标及对战塔动画保护分支。它是静态源码审计，不代替 RGBDS 编译或实机验证。

> 历史体验记录。正式410实际运行状态、验收边界及后续待办见 `CLEAN_REF410_FINAL_ACCEPTANCE.md`。
