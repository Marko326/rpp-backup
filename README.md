# REF-380@ — 27号道路、都城瀑布及住宅正式收口

正式 REF-379 HEAD `10c94a0ceac865eb4664439f5dc4c1e02fcc9f4a`；分支 `常规功能备份`。增量以最后实际导出 REF-380F.zip 加已交付的380G增量重放的源码树为基线；用户本次明确要求正式清理，但没有另行上传380G完整工作区或MAP。 本轮不修改游戏行为，仅去候选字母、合并维护记录及准备双提交。88张城都活动地图、264条方向 Warp、54条直接连接。三张新图使用 Crystal 原版物理地图，若叶镇东侧双向 Surf 连接开放，26号道路保持封闭。

模式 A：`01_REF-380G_to_CLEAN_REF-380_INCREMENTAL.patch`（380G）或 `03_HEAD_10c94a0c_to_CLEAN_REF-380_FULL.patch`（干净379 HEAD）二选一；再应用 `02_CLEAN_REF-380_TOOL_REVERSE.patch` 隔离工具与维护文档，提交功能；`git apply -R 02_CLEAN_REF-380_TOOL_REVERSE.patch` 恢复工具后提交第二笔。实际工作区如有额外本地修改，先检查，不强制覆盖。详见 [安装说明](INSTALL.md) 和 [正式记录](docs/CLEAN_REF380_ROUTE27_FINAL_ACCEPTANCE.md)。

保留用户本地招式表及冰路长跳转修正；最近实际 MAP 是380F（ROM0 69 B），正式版预计70 B，仍需真实构建。未取得380G实机验收单独结果，不以正式收口替代实测。以下为历史交接。

---

# REF-379@ — 龙之穴物理地图正式收口

正式基线：分支 `常规功能备份`，REF-378 HEAD `e58d714f0c85872b814d96f0162ba94cef271d48`。用户已应用 REF-379C 并反馈实机未见问题；本轮仅正式收口，不改变已验收玩法。烟墨市入口、龙之穴1F/B1F（ID100/101）和水晶版龙之祠堂（ID222）完整接入，合计85张城都活动图、257条方向 Warp。详见 [正式收口记录](docs/CLEAN_REF379_DRAGONS_DEN_FINAL_ACCEPTANCE.md)。

模式 A 双提交：01 当前379C→正式379 或 03 干净378 HEAD→正式379 二选一；02 正式完整状态→仅游戏功能。先应用所选正向补丁，再应用02并提交功能；`git apply -R 02_CLEAN_REF-379_TOOL_REVERSE.patch` 恢复工具与维护文档后提交第二笔。使用 ZIP 内两份中文提交日志。具体文件名见 [INSTALL.md](INSTALL.md)。用户真实 MAP（379C）ROM0 67 B、Bank $42 2 B；正式379须生成自己的 MAP，预计68 B并非实测。AI 不编译、不提交或 Push。

下文为历史交接，不是当前操作步骤。

---

# REF-378@ — 离线工具治理正式收口

本次以用户 2026-11-29 导出的 `REF-378B.zip` 实际 Worktree（97 个累计未提交路径）为增量基线，正式 Git HEAD `e4e67edc90c27037221afda8a5a26c373a683b59` 为全量基线。REF-377 的冲浪皮卡丘功能已经提交并实机验收，不重复提交。最终只更新游戏版本标识及离线工具、测试和配套文档，不修改玩法、地图、图形、WRAM/SRAM。

**单笔工具提交**（纯工具治理含正式版号，无独立玩法改动），交付 ZIP 仅两份互斥补丁及一份中文提交日志。当前 REF-378B 工作区使用 `01_REF-378B_to_REF-378_INCREMENTAL.patch`；干净已确认 HEAD 使用 `02_HEAD_e4e67edc_to_REF-378_FULL.patch`。应用前检查真实 HEAD、工作区和 `git apply --check`；禁止叠加、强制覆盖或擅自重置。真实 Commit/Push、ROM 编译和 MAP 生成由用户执行。详见 [治理记录](docs/REF377_VERSION_GATE_MAINTENANCE.md) 和 [安装入口](INSTALL.md)。

本次专项收口以现行门禁、仅升版回归及两项已复现漏洞为限；历史阶段测试、尚未新增的洞穴及缺失真实数据等按 TODO 延后，不要求全历史套件通过。

以下为历史交接，不代表当前版号或本轮补丁操作步骤。

# CLEAN REF-376@ — Johto Whirl Islands 物理洞穴收口

本次功能正式目标：`REF-377@`（由 REF-377B 验收候选收口）。导出基线分支：`常规功能备份`，HEAD：`6b00dd5f4feec98bb1631e158120df098cde2904`（REF-376）；下文为已完成的 REF-376 洞穴交接。真实 Git 提交由用户执行，最新 HEAD 以其实际仓库为准。

本次收口完成 Gold 1.01 漩涡列岛八张物理地图（固定 ID 52–59）的 R2 地形与非剧情通行层：原版地图块、边框、逐格碰撞、17 对双向 Warp、洞口/楼梯/地毯到达语义、Surf、Whirlpool、Waterfall、Strength、自行车、Flash、Dig／Escape Rope、多入口回程、楼层地点牌和存读档地名。全项目当前登记 82 张活动地图、248 条方向 Warp。

## REF-376 历史结论

- Gold 1.01 八图物理合同及 34 条漩涡列岛方向 Warp 对照通过。
- 洞口到达：`CAVE` 自动模拟 DOWN 一格；`LADDER` 和 `WARP_CARPET_DOWN` 不自动迈步。
- B2F 的 24 格瀑布动画复用 Gold tileframe，并使用 RPP 的安全 VBlank 写入路径。
- 其他城都洞穴公共行为已复核；黑暗穴、联合洞穴、冰之通路、擂钵山的相关现行审计通过。
- 用户此前已完成游戏功能验收；不要求重复验收已通过项目。城都战斗返回因战斗系统尚未接入而保留待办。

## 明确范围与差异

- 不移植 NPC、道具拾取、训练师、剧情、洛奇亚事件及野生/钓鱼遭遇；Gold 原版物件层不属于本次 R2 范围。
- Gold 的 Whirlpool 要求 Glacier Badge；项目按此前确认的队伍招式资格策略，不额外要求该徽章。
- 自动 Flash 询问与楼层后缀是 RPP 对原版的便利扩展；Connecting Cave=B1F、Lugia Chamber=B2F 为按 Gold 连接拓扑作出的项目归属推定。
- `SURF-SPEED-01` / `SURF-PIKACHU-SPEED-01`：REF-377B 的皮卡丘按 B 加速、其他冲浪按 B 不加速已由用户实机确认；正式目标 REF-377@。原有强制移动保护和存档标识不变。静态审计及升版治理见 [专项记录](docs/REF377_VERSION_GATE_MAINTENANCE.md)。正式版号的 MAP 仍须用户重新生成。

## REF-377 历史交付（已完成第一笔，勿按此段重复操作）

REF-377 不额外清理游戏功能；正式提交按模式 A：01 当前工作区→最终或 03 HEAD→最终二选一，应用 02 反向隔离工具及文档后先提交游戏功能与正式版号，再 `git apply -R 02` 恢复工具及文档并提交第二笔；ZIP 同附两份中文提交日志。不由助手编译 ROM 或虚构 Git Commit/Push。REF-376 历史交付流程见 [INSTALL.md](INSTALL.md) 和 [docs/CLEAN_REF376_FINAL_ACCEPTANCE.md](docs/CLEAN_REF376_FINAL_ACCEPTANCE.md)。

## 历史记录

REF-376A 至 REF-376P 的开发阶段说明保留在 `docs/REF376*.md`；清理前根目录长篇记录另存于 `docs/history/`。REF-376 历史正式状态以 `docs/CLEAN_REF376_FINAL_ACCEPTANCE.md` 为准；旧候选标签不代表独立正式版本。
