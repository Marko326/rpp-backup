# REF-374E@｜黑暗洞穴未照亮时的 Gold 岩石／出口暗色修复（开发候选）

基线：`REF-374D@`（已包含 REF-374A～D、BIKE-01、REF-374C 待办文档）。正式全量基线：REF-373 Git HEAD `c05a4fc9714195983a3c0575c961081e80487ad2`。本轮未编译 ROM、未 Commit/Push，静态检查不能代替用户手机验收。

## 发现与修正

1. 原版 `pokegold_1.01/gfx/overworld/npc_sprites.pal` 的 `dark` 组，RED/BLUE/GREEN/BROWN 等人物颜色 1..3 保留，`rock` 为 `RGB 01,01,02 / 00,00,00 / 00,00,00 / 00,00,00`。RPP 的 `FadePalJohtoDark349 ($FE,$E4,$E4)` 让普通精灵仍亮，石头过亮根因是 `color/sprites.asm::LoadOverworldSpritePalettes` 没有暗洞 ROCK 特例，而不是应把整个 OBP 改成 `$FE`。`REF-374E` 先正常加载夜间 OBJ 色，再只覆盖 `PAL_OW_ROCK`（第 7 槽）8 字节为 Gold 暗色，保留玩家的正常颜色。
2. 原版 `pokegold_1.01/gfx/tilesets/bg_tiles.pal` 的 `dark` 组：GRAY/RED/GREEN/WATER/BROWN/ROOF 的色 0 取近黑 `RGB 01,01,02`，YELLOW 的色 0 例外为 `RGB 30,30,11`（RGB555 `$2BDE`），其他色均为黑。RPP 在未照亮时用 `BGP=$FE`，即源色 2 给 BG 色 0、源色 3 给 BG 色 1..3。修复只在 `LoadTilesetPalette` 载入后重写 0..6 号 BG 槽的源色 2（非 YELLOW 为 `$0821`，YELLOW 为 `$2BDE`）；保留 Textbox 槽 7，BGP=$FE、非暗地图调色及整个 Gold 地形／Warp 原样。
3. 两处 helper 都要求 `JOHTO_RUNTIME_MAP_HANDLE`、城都 region、`JOHTO_DARK_CAVE` tileset、两个稳定 ID `(190/99)` 之一且 `wMapPalOffset=12`，否则不写。数据保存于原有 WRAM2 调色工作区，`rSVBK` 入退一致，且在 bank2 操作期间不读取调用方在原 bank 压入的栈值（先恢复 bank 再 pop/ret）；两处变动均设 ForceBGP/ForceOBP update。Flash 改回 `wMapPalOffset=0` 后下一次 `SetPal_Overworld` 重载普通调色：不得让岩石长久保持黑色。关东岩山隧道仍走 `$06` 及旧 `FadePal2`，其他山洞、烧焦塔、冰之通路无需继承本特例。
4. 在颜色修复中不修改碰撞、岩石隐藏状态、碎岩、ROM0、震动、Warp、地图图块、字体或存档。

## 检查与验收

- `tools/johto_dark_cave_gold_dark_374e_audit.py`：源码调色分派、两块地图范围、Gold RGB5 数值、`BGP FE` 映射、WRAM bank 保存、Kanto 隔离；带 7 种错误注入，接入 `tools/validate_current_project.py` 首部。
- 必测：黑暗洞穴桔梗侧四块可碎岩石未用 Flash 时不亮，主角可见；洞口原版黄色提示可见；Flash 后石头和普通洞口恢复；重新入洞暗场重建。烟墨侧同类洞口需要检查；黑暗洞穴外的 Rock Smash 石头保持原样。
- 视频 `374A.mp4` 只验收落洞震动；`69695/69696.png` 仅支持用户报告的视觉现象，不能冒充 REF-374E 新补丁实测。
- 用户已明确验收 `REF-374D`：烧焦塔 1F 禁骑、B1F 地面可骑、跳崖是自动越过、楼梯不能骑，无需重复录像。现有 ESCAPE-01、WHIRL-01 等待办不变。

## 风险提示

- 这里按 Gold CGB 暗场色表设计；RPP 用 `$FE` 映射 RGB555 源色，与 Gold 原生时间调色的实现方式不同，需要实际设备核对过场淡入时是否出现颜色瞬闪。
- 未运行 RGBDS 四目标 ROM/MAP 空间验收；ROM0 必须尽量保留。若跳过 `SetPal_Overworld` 的独立调色恢复路径存在，需通过用户 Flash 视频再补覆盖，而不是在本轮无证据下更改通用菜单/战斗调色。
