# CLEAN REF-376@ — 当前功能清单

## 漩涡列岛（ID 52–59）

- 八张 Gold 1.01 原版物理地图、tileset、地图块、边框及逐格碰撞。
- 17 对双向 Warp（34 个方向），包含四个 Route41 外部入口、内部梯子、洞口及向下地毯。
- 正确到达语义：CAVE 洞口自动向下步出一格；LADDER 和 WARP_CARPET_DOWN 保持原地。
- Surf 水域、Gold Whirlpool 四帧环境动画、踩入未消除漩涡后的强制旋转退回、Whirlpool 消障。
- B2F 24 格 Waterfall、攀瀑、自然下冲及安全 VBlank 瀑布动画。
- B1F Gold 原版 Strength 石头及安全推石碰撞。
- 八张地图自行车地面资格判断；Flash 手动使用、自动询问、暗洞配色和跨层照明保持。
- Dig／Escape Rope 四入口回程记录，跨层及存档保持入口来源。
- 1F/B1F/B2F 地点牌楼层后缀；同层切换不重复弹牌，跨层重新显示。
- Gold 原版音乐、地图地名、存读档地点名称及原有地图接缝修复。

## 共享洞穴底座

- 黑暗穴：同层双区域连接、洞口步出、Flash、Surf、自行车、Dig／Escape Rope 与有限边界。
- 联合洞穴：多层楼梯/地毯/洞口触发、地点牌及跨层行为。
- 冰之通路：楼层切换、自行车、Strength、冰面/落洞机制及相关边界审计。
- 擂钵山：多入口回程、Flash、Surf、Waterfall、Strength、自行车及多层地点牌。
- 公共地图边界、方向连接、Warp 到达及 ROM Bank ABI 检查继续保留。

## 全局运行优化

- `GetMonHeader` 的资料读取主体迁入 BaseStats 同 Bank `$30`，保留 HOME 入口及 Bank/寄存器恢复路径，以释放紧张 ROM0 空间。
- 当前项目活动地图 82 张，登记方向 Warp 248 条。

## 明确未包含

- NPC、道具、训练师、剧情、洛奇亚/银色羽毛事件、野生遇敌及钓鱼遭遇。
- 城都战斗返回（待战斗系统接入）。
- 按住 B 加速冲浪（`SURF-SPEED-01` 待开发）。

Gold 差异、验收边界、缺失资源及构建证据见 [最终验收记录](docs/CLEAN_REF376_FINAL_ACCEPTANCE.md)。

历史功能开发记录见 `docs/history/REF376_PRE_CLEAN_FEATURES.md` 和各阶段 `docs/REF376*.md`。
