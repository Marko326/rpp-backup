# REF-376M@ — 漩涡列岛洞穴共用功能补齐（开发候选）

## 验收交接与范围

用户反馈 376L 清单除战斗返回外均已实测（当前城都尚未接入战斗）；本轮继续修改、统一验收，尚未正式签收。不重复修改已验收的洞口 DOWN 步出、B2F 瀑布及其他 376L 表现。以导出正式 HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00` 和上一轮实际交付全量补丁重建 376L；未取得新的手机完整 Worktree/MAP。仅开发物理机制，无 NPC、剧情、道具拾取、隐藏道具、训练师、野生遇敌、洛奇亚及 HM 获得事件。

## 1. Dig / Escape Rope

Gold `engine/events/overworld.asm` 的 Dig/Rope 允许 CAVE/DUNGEON 且具有有效的保存回程；八张 Gold Whirl Island 地图均为 CAVE。复用 RPP `CanUseEscapeRope` / `JohtoEscapeAllowed374G` / `JohtoEscapeApply374G` 的资格及特殊传送链，沿用项目既有演出，而非另写菜单/动画。只在 Route41 进入对应外岛的真实注册 Warp 时记录源入口，内部梯子、洞口不覆盖。ID52..59 均受同一 stable-ID 检查保护。源 D、目标 E 经过 Bank trampoline，不能从 C 读取源 ID。

| Gold Route41 Warp | 岛口 | 洞口 (X,Y) | 回程地面 (X,Y) |
|---|---|---|---|
| 1 | NW | 12,17 | 12,18 |
| 2 | NE | 36,19 | 36,20 |
| 3 | SW | 12,37 | 12,38 |
| 4 | SE | 36,45 | 36,46 |

Gold 原始 `.blk` 逐格角色与 RPP 的 `Route41.roles.bin` 都确认四个回程格为 FLOOR；特殊传送按项目原逻辑恢复步行。既有存档区 D845 原未引用的 `EVENT_802..806` 五位重命名为三位来源+双有效标记，保持 D845 bits0/1/7 不变（bit1 为关东 Mansion trainer）。不增加 WRAM/SRAM 大小、事件总数或剧情位。无有效锚点的旧存档在洞内禁止 Dig/Rope，且资格检查先于消耗；须正常出洞再由任一 Route41 洞口进入一次才能写入有效锚点。四种标记的有效性及保留其他位做全 256 字节静态检查。

## 2. Strength 原版物理石头

Gold `maps/WhirlIslandB1F.asm` 的唯一 Strength boulder 为 `(23,26)`，FLOOR，东西邻格 WALL，南北 FLOOR；仅接入该物理对象，不接入该图的道具或其他事件。复用既有 A 键/队伍 Strength 资格、文字、推动、音效及 Gold 烟尘。推石分派搬到原 Mount Mortar 的 floating ROMX section，Bank $03 入口只做 `jpab`，不增加 ROM0。目标坐标从旧 helper 的石头格再推进一格，以 DE 传跨 Bank 坐标、E 回传 FLOOR 判定；非 FLOOR、墙、梯子、边界、其他 sprite 均阻挡。石头采用普通地图对象生命周期，不追加落坑/持久状态。已保存于 B1F 的旧档建议先离开重进以重建对象。静态有向回程模型增加石头初始占位的三种技能条件检查；不将模型当作所有推石状态或设备模拟。

## 3. 其余洞穴功能矩阵

- 已有：八图地形、17 对双向 Warp、CAVE/DOWN/梯子区分、跳崖、Flash 自动及手动/跨层照明、四水图 Surf、B2F Waterfall/下冲、水纹及瀑布、可骑车地面判定、室内 Fly 禁用、原版音乐、存读档名称和边框。原地图资源不改。
- 本轮补齐：八图 Dig/Rope、B1F 唯一 Strength 对象、B1F/B2F 地点牌的 basement floor 标记（保留 Town Map/Save 的共同 landmark；不臆造连接洞穴或 Lugia chamber 的楼层号）。
- Gold 八图无原版 Rock Smash 岩石、Cut 树、ICE/PIT 角色；不人为增加。钓鱼鱼群/遇敌和战斗返回验收留在战斗系统接入之后。SURF-SPEED-01 按住 B 加速保留全局独立 TODO。

## 4. 验收边界

源码审计、负向测试和补丁正反向验证；不编译 ROM、不正式清理、不提交/推送。手机需测试四外口分别进入后 Dig/Rope、跨层及存读档保留来源、旧档退出重进、B1F 石头推动与碰撞及 B1F/B2F 地点牌。此前用户已实测 376L 清单除战斗返回外各项，记录在 TODO；最终验收由用户统一进行。最新 MAP 未提供，ROMX 实际分配与 ROM0 余量不能据此确认。
