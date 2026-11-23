# REF-374Z@｜擂钵山 1F 内外区名称整体右移一字符格（开发候选）

- **前置状态**：已应用 REF-374Y@ 的未提交工作树。正式 Git HEAD 仍以已重建确认的 REF-373 `c05a4fc9714195983a3c0575c961081e80487ad2` 为全量基线，分支 `常规功能备份`；没有新 Git 提交证据。
- **用户反馈**：截图 `72639.png`/`72640.png` 中两张 1F 地点牌已同列对齐，但希望 `Mt.Mortar` 和 `Outside / Inside` 的全部英文字符统一向右移动一格。用户明确要求改 ASM 代码、不做效果图。
- **唯一的游戏行为变更**：`engine/overworld/map_name_sign.asm` `.BuildMapNameSign` 中两个专用身份 `MAP_NAME_SIGN_MORTAR_OUTSIDE` 和 `MAP_NAME_SIGN_MORTAR_INSIDE` 使用 `ld c, 2`（原来 `ld c, 1`）。其中 Outside 17 字符占 x=2..18；Inside 16 字符占 x=2..17，均不覆盖右边框 x=19；两个名称的 `Mt.` 从 x=2、I/O 从 x=12 开始。
- **不变**：两条名称字符串、专用身份、按区域弹框逻辑及标准 20x4 窗口；B1F 的 `Mt.Mortar B1F` x=3，2F 的 `Mt.Mortar 2F` x=4，继续走原 `(20-len)//2` 居中；其他地点、Warp、Dig、逃脱绳、怪力、Surf、ROM0/WRAM/SRAM/地图不变。
- **审计**：将 REF-374Y 固定列审计强化为 x=2/后缀 x=12，保留对 x=1 回退、x=3 越框、身份错配、通用居中被改的负向防回归；此前阶段审计允许新版 REF-374Z 开发标签，不放宽功能内容检查。
- **验收范围**：代码与静态验证、补丁重放不代表真机显示已过；需用户自行构建新版 ROM 并看 Outside/Inside 整体右移一格、两者仍对齐，以及 B1F/2F 及其他地点不动。ROM/MAP/BANK0 空间及旧 SAV 未由本轮验收。没有编译 ROM、Commit 或 Push。
- **开发补丁**：单 ZIP 两份互斥 `.patch`：01 从 REF-374Y 工作树增量，02 从干净 REF-373 正式 HEAD 全量，不能叠加。
