# REF-375A@ — 擂钵山 Flash 单项开发候选

本轮只收口 Flash，基线 REF-374Z@。上一版尚未交付的 Waterfall 综合草稿**未纳入本补丁**，后续单独开发。

- 擂钵山 1F Outside / 1F Inside / 2F / B1F 均加入 `PALETTE_DARK` 专用 BG、岩石精灵调色判定。
- 进入擂钵山从室外初始化黑暗 `wMapPalOffset=12`；同一洞穴四层切换保留已有照明；离洞按既有预 LCD 安全通路恢复。保留原来两张 Dark Cave 的路径。
- Flash 资格限定真实暗洞，并沿用城都 Zephyr Badge／旧存档 Boulder Badge 兼容；不修改关东 Rock Tunnel 资格。
- 不动 Waterfall、Surf、楼梯、Dig／逃脱绳、1F 地点牌、Landmark、地图原版文件、道具和 NPC。

## 验收边界

当前仅完成源码层静态检查、故障注入以及补丁重放；没有 ROM/Bank/MAP 或手机实际照明验证。需要玩家分别从 42 号道路西/中/东入口进入，在四层测试使用 Flash 前后画面，跨层保持及离洞恢复。

项目历史测试会把当前 74 图误判为旧的 70 图，并写死若干历史版号，不能将其阻断作为本轮 Flash 失败或完成证据。
