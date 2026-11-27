# REF-376A@ — WHIRL-01 Route41 潮旋开发候选

基线：用户导出干净 HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`（常规功能备份 / REF-375@）。本轮增量、全量同基线，互斥使用。保持开发候选，不做正式清理、Git Commit/Push。

## 运行设计与范围

- Gold 1.01 `data/collision/field_move_blocks.asm` 中 `WhirlpoolBlockPointers` 定义 `$07 -> $36`。四个目标 `(22,12)/(42,24)/(6,30)/(28,48)` 为左上碰撞格，原始四格 `WHIRLPOOL, BUOY, WATER, BUOY`，消除后为 `WATER, BUOY, WATER, BUOY`。保留原版 `.blk`、成熟 role grid 及四处洞口封闭状态，不将整块改成 WATER。
- Route41 专用 ROMX 活动地图地块查询同时供 A 键、队伍菜单和现役 Surf / 陆地空间碰撞使用。A 键要求 Surf 与队伍真实 WHIRLPOOL 招式，Yes 使用真实昵称，No 不改地块，无招式只提示。队伍菜单只在城都显示真实 WHIRLPOOL 招式；错误地形留在菜单，成功沿用标准 START 关闭路径，不重复进入或 CALL CloseTextDisplay。
- 暂不要求 Glacier Badge（Gold 原版要求），沿用本项目城都 Waterfall 与自动 Flash 的临时招式资格设计；不做徽章、HM 获得、NPC、道具、训练师、野生遇敌及其他事件。以后是否添加徽章条件由用户决定。
- 地块仅修改 `wOverworldMap` 现有缓冲，地图重建（包括 LoadTileBlockMap）恢复原版布局；普通菜单刷新不重新加载 block map。无新增 WRAM 或 SRAM 字段，不改变存档布局。新运行代码主要位于既有 Bank $52，其他 ROMX 入口少量增加；版本字符串增加 1 字节 ROM0。复用 Gold 1.01 的 SFX_SURF 等价已链接三声道序列，不复制音频。
- 41 号水路原连接和岛屿洞口 Warp 保持不变。活动地图仍为 74 张。没有引入临时宝可梦测试夹具。

## 实际源码检查

- `PYTHONPATH=. python tools/validate_current_project.py --gold-root ../gold`：19 组现行源码检查全部通过；pytest 229 + 150 = 379 passed，0 failed，1 skipped。跳过是原有 Waterfall 外部工程依赖测试。新增 15 项潮旋测试（含 Gold 对照与 13 项负向注入）；原先仅版本断言与门禁计数需要同步，保留原有测试语义。
- `python tools/johto_surf_coverage_audit.py --root . --gold ../gold --require-map Route41`：Route41 原有 1699 格 WATER 注册正常。新增 4 格动态 WATER 不计入原始 Gold 水域统计。
- 静态检查不等于 ROM 执行。未编译或链接 ROM、未生成新 MAP、未进行手机实测，也未运行全仓历史冻结测试。旧 MAP 中 ROM0 剩余 38B；版本字符串增加一字节，预计约 37B，真实空间以用户编译后的 MAP 为准。旧 Bank 1/2 空间紧，需要链接器重新安排浮动段；编译结果未验证。若链接溢出，先检查浮动段而非扩大 ROM0。

## 手机验收清单

1. 在 41 号水路使用已掌握 WHIRLPOOL 的现有宝可梦；非 Surf、普通水、浮标、其他地图不可触发潮旋。
2. 四处分别面向原版潮旋格按 A：No 保持图块和碰撞；Yes 显示昵称、消除目标、播放音效并能 Surf 通过该格。无招式时只有提示，不能通过。
3. 各目标未消除时用队伍菜单选择 Whirlpool；成功回地图，失败留在菜单；检查画面、音效与碰撞同步。已消除格不能重复消除，旁边两个浮标永远不能通过。
4. 普通菜单开关不应恢复潮旋；出地图再进入应恢复；保存与加载按原地图重建逻辑，验证无异常。四处洞口继续关闭。
5. 复查其他地图的 Surf、Cut、Strength、Rock Smash、Waterfall、Flash 及正常进出菜单，确认 Red/Blue/TEST 构建与实机状态；更新 MAP 并检查 BANK0。

后续只做非事件类地图通行与底层机制；潮旋候选未获设备验收前不开放漩涡列岛内部。
