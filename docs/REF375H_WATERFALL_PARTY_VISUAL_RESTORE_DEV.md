# REF-375H@｜Waterfall Party 图形恢复与 Gold 水纹边界复核（开发候选）

## 用户视频与证据范围

`375G.mp4`（约 13 秒）显示 START→Pokémon→Seaking→Waterfall、`used WATERFALL!` 后重新出现 Overworld，同时存在瞬时白屏/地图图形不稳定；此前 375F 栈损坏导致死机，375E 错 Warp 都未在本片明确重现。视频中普通水面是重复波纹，瀑布区是斜向条纹，但人物移动会使镜头滚动；没有可对齐到同一 Gold (x,y) 的前后定点截图，**不能声称已经证明 Gold 地形数据被改写**。

Gold `MountMortar1FOutside.gold_roles.bin` 长 1440 = 40×36，WATERFALL=9 正好 48 格，x16..23／y18..23；上方 y17、下方 y24 是 WATER=2。静态地图 `.gold.blk` 为 360 字节。Party 成功路径和瀑布状态处理没有写这些 ROM 数据的指令。Gold 的水面/瀑布纹理本来不相同，单看滚屏时两种纹理交替不能证明同一图块在运行中永久变化。进一步核对 `color/vblank.asm::JohtoMtMortarAnimateCaveWater374M`：此图专用的 VRAM 图块 `$40` 每 8 帧循环纵向滚动 1px，`$14` 每 16 帧循环左右滚动；菜单/文本传输期间通过 `H_AUTOBGTRANSFERENABLED` 暂停该动画。`ReloadMapData` 会用 Gold 原始 tile pattern 重新装入 `$40`，之后 VBlank 恢复动画，故菜单退出时水流动画相位存在突变的可能，而**这不能被等同于地图 block/role 被改写**。本次不修改该 VBlank 动画，因为尚无同坐标截图来验证是否有错误的永久纹理替换。

## 明确的源码偏差与最小修复

现有正常 Party `.surf`、`.strength`、`.flash` 都在进入共用 `.goBackToMap` 之前执行 `call GBPalWhiteOutWithDelay3`，但 REF-375G `.waterfall` 仅 `jp nc,.loop` 后直接落入该入口。`.goBackToMap` 内 `RestoreScreenTilesAndReloadTilePatterns`、`ReloadMapData` 会更新 VRAM/图块数据，显示未遮蔽时易出现可见的半更新帧。REF-375H 在 `.waterfall` 成功后加入**唯一** `call GBPalWhiteOutWithDelay3`，和现成 Surf／Strength 的次序相同。失败仍回 Party，不把图形遮蔽加到失败支路；不从 ROMX 调 `CloseTextDisplay`，不更改原 `.goBackToMap` 的尾 `jp CloseTextDisplay`。

仅修改 BANK $04 的三个字节 `call`（受原 BANK $04 容量限制）；没有增加新 ROM0/Bank0 执行代码、地图数据、WARP 或 Waterfall 状态别名。**未编译/链接**，因此真实 Bank $04 空余容量仍需用户完成 RGBDS MAP 检查。

## 测试与设备验收

检查 Party Surf／Strength／Flash／Waterfall 共用的遮蔽顺序、成功/失败分流、非返回的 CLOSE ABI、A 键入口独立性，以及 Gold 48 格、上下正常水格、地图二进制 SHA-256 未变。加注入：删去遮蔽、重复遮蔽、遮蔽落在失败分支、恢复前执行 ROMX 关闭、改变 Gold 角色地图均应失败。静态回归不能替代手机帧级与 CGB 画面检查。

建议在同一地图坐标、同一视频设置下拍固定前后图：进入瀑布前原地、Party 提示刚结束、顶部停住、再次打开退出 Party、离洞重进；若水纹在相同世界格持续变化则转为独立 VRAM block/tile-index/attribute 问题跟踪。A 键、自然向下水流、其他 Field Moves 和 $CD3A 别名也须设备复测。ROM/MAP/手机、Commit/Push 均未执行。本轮不引入自动 Flash。
