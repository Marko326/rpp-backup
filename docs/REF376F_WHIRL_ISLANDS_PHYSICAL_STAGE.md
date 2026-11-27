# REF-376F 漩涡列岛 Gold 1.01 物理资源预备

增量基线：由干净 REF-375 + REF-376E 全量补丁重建的 376E；全量基线：正式 REF-375 HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`。没有手机实际 376E ZIP 或新 MAP，不能推断工作区无额外修改。用户要求继续地图和记录 B 键加速冲浪；不进入正式清理，不编 ROM，不改事件。

参照 REF-374K 擂钵山资源预备阶段，本包仅增加离线数据和审计，运行版号仍 REF-376E@，活动地图 74、登记方向 Warp 214。未改变任何运行 ASM、Makefile、存档、BANK0 或碰撞逻辑。新文件没有被 INCBIN/INCLUDE 到 ROM。

| ID | Gold 地图 | block 尺寸 | Gold border | Warp 数 | 特殊地形 |
|---|---|---|---|---|---|---|
|52|WhirlIslandNW|5×9|$09|4|3 梯子、下向出口|
|53|WhirlIslandNE|10×9|$09|3|2 梯子、8 向右跳崖|
|54|WhirlIslandSW|10×9|$09|5|4 梯子、40 水格|
|55|WhirlIslandCave|5×9|$09|2|1 梯子、下向出口|
|56|WhirlIslandSE|5×9|$0F|2|1 梯子、40 水格|
|57|WhirlIslandB1F|20×18|$09|9|8 梯子、18 定向跳崖格、1 洞口|
|58|WhirlIslandB2F|10×18|$2E|4|156 水格、24 瀑布格、3 梯子、1 洞口|
|59|WhirlIslandLugiaChamber|10×9|$0F|1|112 水格、下向出口|

八图均为 TILESET_DARK_CAVE / CAVE / LANDMARK_WHIRL_ISLANDS / MUSIC_UNION_CAVE / PALETTE_DARK。Gold DARK_CAVE 的实际 metatiles 与现有 RPP `johto_dark_cave_violet_gold.bst` 字节一致，不能因此直接推断 palette、动画、碰撞、Flash 或 Dig/Rope 已接好。特别注意 B2F 的 $2E border 和 24 瀑布格；不能套用其他层 $09 或统一当普通水。八图共 30 条 Warp，Route41 四条外口为 (12,17)→NW#1、(36,19)→NE#1、(12,37)→SW#1、(36,45)→SE#1；均有一一对应回程，34 方向/17 双向对。Route41 四格 CAVE、南北 FLOOR、东西 WALL；接入时复核原版触发方向及回程自动一步，Gold 1 基 ordinal 映射到 RPP 0 基运行序号。离线冻结资源不含 NPC、剧情、道具、训练师或野生遇敌脚本。

## 下一批运行实施

先单独接 NW（ID52）及 Route41 #1 双向外口；确保其余三条 NW 梯子保持封闭。再按安全回程逐层登记其他外口、B1F、连接洞和 B2F；每批核对地图尺寸、边框、碰撞、楼梯、定向跳崖、Surf、Flash、Dig/Rope、飞翔禁用、地点牌、菜单/存读档与跨 Bank ABI，最后接 Lugia 房间的物理地形，不实现洛奇亚事件。376E 的实机潮旋验收仍未有新录像；新增活动地图前需要最新 MAP 空间和运行审核。

## SURF-SPEED-01（独立待办）

正常自主冲浪时按住 B 加速、松开恢复原速。后续核对关东和城都、皮卡丘/拉普拉斯/普通坐骑、入水上岸、换图、钓鱼以及潮旋/攀瀑/脚本强制移动；不在本轮改速度或存档，具体速度倍率未定。

## 检查

`python tools/johto_whirl_islands_stage_376f.py --gold-root /path/to/pokegold`

`python tools/validate_current_project.py --gold-root /path/to/pokegold`

专项可无 Gold 源运行冻结哈希、尺寸、Warp 双向、活动 ID 和封口门禁；提供 Gold 后重读八图、原版碰撞表和 Warp 行做逐字节核对。静态门禁不是设备验收。
