# CLEAN REF-376@ — Johto Whirl Islands 物理洞穴收口

当前正式候选版本：`REF-376@`。基线分支：`常规功能备份`，导出 HEAD：`fccc6d636eb66c309aa4d817f42cbebc16d1bb00`（REF-375）。

本次收口完成 Gold 1.01 漩涡列岛八张物理地图（固定 ID 52–59）的 R2 地形与非剧情通行层：原版地图块、边框、逐格碰撞、17 对双向 Warp、洞口/楼梯/地毯到达语义、Surf、Whirlpool、Waterfall、Strength、自行车、Flash、Dig／Escape Rope、多入口回程、楼层地点牌和存读档地名。全项目当前登记 82 张活动地图、248 条方向 Warp。

## 当前结论

- Gold 1.01 八图物理合同及 34 条漩涡列岛方向 Warp 对照通过。
- 洞口到达：`CAVE` 自动模拟 DOWN 一格；`LADDER` 和 `WARP_CARPET_DOWN` 不自动迈步。
- B2F 的 24 格瀑布动画复用 Gold tileframe，并使用 RPP 的安全 VBlank 写入路径。
- 其他城都洞穴公共行为已复核；黑暗穴、联合洞穴、冰之通路、擂钵山的相关现行审计通过。
- 用户此前已完成游戏功能验收；不要求重复验收已通过项目。城都战斗返回因战斗系统尚未接入而保留待办。

## 明确范围与差异

- 不移植 NPC、道具拾取、训练师、剧情、洛奇亚事件及野生/钓鱼遭遇；Gold 原版物件层不属于本次 R2 范围。
- Gold 的 Whirlpool 要求 Glacier Badge；项目按此前确认的队伍招式资格策略，不额外要求该徽章。
- 自动 Flash 询问与楼层后缀是 RPP 对原版的便利扩展；Connecting Cave=B1F、Lugia Chamber=B2F 为按 Gold 连接拓扑作出的项目归属推定。
- `SURF-SPEED-01`（按住 B 加速冲浪）仍为独立 TODO，未实施。

## 正式交付

正式清理材料为三份互斥/配套补丁与两份中文提交日志，应用顺序见 [INSTALL.md](INSTALL.md) 和 [docs/CLEAN_REF376_FINAL_ACCEPTANCE.md](docs/CLEAN_REF376_FINAL_ACCEPTANCE.md)。本项目不由助手编译 ROM、不执行 Git Commit/Push；用户在真实仓库完成两笔提交。

## 历史记录

REF-376A 至 REF-376P 的开发阶段说明保留在 `docs/REF376*.md`；清理前根目录长篇记录另存于 `docs/history/`。当前正式状态以 `docs/CLEAN_REF376_FINAL_ACCEPTANCE.md` 为准；旧候选标签不代表独立正式版本。
