# REF-375J@ — Gold 1.01 瀑布水流动态缓冲修复（开发候选）

## 问题

REF-375H Party Waterfall 的 START 菜单正常返回链已趋稳；但 VBlank 对擂钵山 `$40` 图块每 8 帧直接在 VRAM 里滚动一行，用户录像显示按 A 对话后水纹外观改变，START→Pokémon 返回 `ReloadMapData` 又回到原始纹理。REF-375I 停止 `$40` 运动，导致瀑布静止，已经判定为错误方向；本轮恢复真实动态。

## 直接核对的本地来源

使用用户附带的 `pokegold_1.01.zip` 中 `data/tileset_anims.asm` 的 `TilesetDarkCaveAnim`、`engine/tilesets/tileset_anims.asm` 的 `ScrollTileDown`。Gold 1.01 原版完整动画表为 **19 个 tileframe 槽位**：第 0–7 槽操作普通水面/调色板；第 8 槽读取 `$40`，第 10/12/14 槽按像素行向下轮换缓冲区，第 16 槽一次性写回 `$40`，第 18 槽 `DoneTileAnimation` 归零。`$40` 16 字节 2bpp 的素材与红版已收录的 Gold 像素资源相同。

## 本轮游戏改动

- `color/vblank.asm`：擂钵山专用 `$40` 动画恢复为 Gold 同样的 19 槽、`Read → Scroll ×3 → Write`；在颜色 WRAM2 `$D7B0–$D7BF` 的 16 字节缓冲区内操作，最后一次性写入 VRAM，不在扫描用的图块内原地滚动；仅在原有地图/战斗/VRAM 所有权防护均允许时推进。
- `color/wram.asm`：分配独立的 Bank2 1 字节相位和 16 字节缓冲。切换 `rSVBK` 时不执行任何压栈、弹栈或子程序调用，避免破坏 WRAM1 栈；并保留 Bank2 现有门口缓冲布局。
- `engine/johto_south_roofs_269.asm`：沿用既有瓦片加载后的 ROMX hook，在图形重新加载时丢弃旧动画相位，防止菜单返回后的旧缓冲帧覆写刚恢复的 `$40`。
- 保留 `$14` 普通水面既有 16 帧动画（本轮不改其他地区水流）；保留 REF-375H 的 A/Party 使用 Waterfall 与其他 Field Moves 共用的 START 恢复/Bank 栈规则。没有更改 Gold 48 格瀑布角色数据、Warp、SAV 格式或自动 Flash。

## 代码级核对与未完成验收

Gold 同步的是 **`$40` 图块动画的顺序与缓冲算法**，不是整套 Gold 调色板／普通水面动画；红版沿用 `H_AUTOBGTRANSFERENABLED` 等 VRAM 所有权防护，所以不宣称对话期间每一帧都与原版 Gold 完全一致。

源码静态测试、负向故障注入、地图表和两份补丁应用相等性检查不等于 ROM 动态验证。本阶段遵照项目要求不编译 ROM、不自行生成 MAP/BANK、不 Git Commit/Push。手机验收重点：瀑布持续向下流、原地多次按 A Yes/No 后不出现持续异常水纹、START→Pokémon 往返不造成图形错位、Party/A 都能攀瀑、离洞重进与自然下流正常。请先备份 SAV。
