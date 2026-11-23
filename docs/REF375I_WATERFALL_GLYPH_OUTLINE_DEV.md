# REF-375I@｜瀑布纹理轮廓稳定性／Party Field Move 复核（开发候选）

## 证据和症状

用户 375H.mp4 约 24–29 秒：面向瀑布 A 对话数次后瀑布图案轮廓与之前不同；此前的 START→Pokémon→地图退出使它看起来回到原貌。ROM 源码 `color/vblank.asm::JohtoMtMortarAnimateCaveWater374M` 实际每 8 帧把 Gold `$40` 的 8 行 2bpp 像素在 VRAM **原地循环移动**。Gold `$40` 是具有轮廓的瀑布图案（不是适合无损循环下移的均匀花纹）；滚行必然令视觉轮廓随相位改变。A 键 `Text3_DrakesDeception` 关闭文本并更新地图精灵，不重新上传全部 tileset；Party 成功时 START `.goBackToMap` 的 `ReloadMapData` 则会重新上传原 Gold 96-tile atlas，故表现出菜单归位。

这不证明地图地形、地图块或 Warp/存档遭到改写；也不是 A 键对话本身直接写 `$40`，而是动画运行和重载基准相位不同。视频有同步帧/相位差，无法从编码录像推导 VRAM 每帧字节，此处明确是**源码支持的原因与约束修复，不是实机确认的唯一原因**。

## 最小改动和取舍

**保持 Gold 原始 `$40` 轮廓稳定**：从 Mt Mortar 专用 VBlank 中删掉 `$40` 的原地按行循环滚动；保留地图局限、战斗/文本/菜单 VRAM 保护和 `hMovingBGTilesCounter1` 16 帧计数，普通水 `$14` 依旧在 16 帧时左右滚动。由此瀑布主体暂时不再逐行滚动，但上/下游水面仍然动画；这是一项明确的**可见动画取舍**，不是已经实现了 Gold 正宗瀑布多帧动画。以后若确认 Gold 正宗动画帧，可用原始素材序列设计保持结构的动画，而不是改写单一 glyph。

**不改已经通过用户初验的 Party Waterfall**：保留 375H 的 Surf/Strength 同款 `GBPalWhiteOutWithDelay3` → `.goBackToMap` → `RestoreScreenTilesAndReloadTilePatterns` / `ReloadMapData` → `jp CloseTextDisplay`。其它不同是技能专属的合法性判断、文字、音效和自动攀爬状态；A 键入口保持原 `Text2_EnterTheText`、`Text3_DrakesDeception`。

只改 `color/vblank.asm`（ROMX）与游戏版号；不改 BANK0 执行代码、任何地图二进制/碰撞/角色格、Warp、存档位、Party Field Move 控制流或自动 Flash。更新直接涉及新行为的专项静态测试，并增设故障注入；旧 374M 审计明确坚持当时的 `$40` 滚动行为，属于历史约束，若运行将按旧要求失败，不应被隐瞒或当成最新行为验收。

## 设备验收

静态测试不能替代手机验证。使用 SAV 副本：在擂钵山固定坐标对瀑布不操作保持 10 秒观察纹理，连续 A→No、A→Yes，再 START→Pokémon 返回，再 Party→Waterfall 成功/非法地点失败，确认 `$40` 原版轮廓稳定、普通水仍有波纹、上行与自然下流正常、无闪白/传送/死机。ROM/MAP/红蓝/TEST 容量和 VBlank 硬件时序需用户构建验证；不自行编译、不 Commit、不 Push。
