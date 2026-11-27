# REF-376N@ — 漩涡列岛完整楼层地点牌（开发候选）

## 源码及依据

正式基线为用户 REF-375 干净 HEAD 导出 `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`，以已交付 REF-376M 全量补丁准确重建增量起点。未收到手机最新 376M Worktree、ROM、MAP 或本轮实机录像；不将重建源码冒充手机实际状态。不自行编译 ROM、不正式清理、不提交/推送。

八图均使用 `UpdateMapNameSign.ResolvePhysicalLandmark` 的现有城都稳定 ID 分派、同一 `.JohtoWhirlIslandsName`、独立 B 楼层标记及通用单行后缀渲染。原版 Gold 1.01 `constants/map_constants.asm` / `data/maps/maps.asm` / 八个 `maps/WhirlIsland*.asm` 与冻结的逐格 Warp 合同核对。Gold 明确命名 B1F、B2F；四个地表入口直接连接 Route41，采用 1F。其余两图原版只有名称和 Warp，没有明确楼层数字，以下为本项目推定显示归属（并非 Gold 原始明文楼层）：

| 地图 | ID | 地点牌 | 依据 |
|---|---:|---|---|
| NW | 52 | Whirl Islands 1F | Route41 外口 |
| NE | 53 | Whirl Islands 1F | Route41 外口 |
| SW | 54 | Whirl Islands 1F | Route41 外口 |
| CAVE | 55 | Whirl Islands B1F | NW 梯子；B1F (17,21) CAVE 与本图 (7,5) DOWN carpet 互通，推定同层 |
| SE | 56 | Whirl Islands 1F | Route41 外口 |
| B1F | 57 | Whirl Islands B1F | Gold 明名 |
| B2F | 58 | Whirl Islands B2F | Gold 明名 |
| LUGIA_CHAMBER | 59 | Whirl Islands B2F | B2F (7,25) CAVE 与本图 (9,13) DOWN carpet 互通，推定同层 |

既有地点牌通过 name pointer + floor tag 比较决定是否再次弹牌；换楼层重显、同层子图不重复。保留当前读档初次初始化不弹牌的行为，保留通用 20 列边框及 18 列内部居中（1F=16 列，B1F/B2F=17 列）。Save/Continue 及 Town Map 仍使用共同地标 Whirl Islands，与其他多层洞穴的既有项目策略一致；不把楼层后缀写入公共地名或存档。

## 防回归与范围

- 82 个活动地图策略中，69 个 named 均新增显式 floor_tag，13 个 neutral gate 保留原策略。解析实际分派、名称、B 返回及共享零楼层路径，不凭标签名推断；检查名称+楼层的重复弹牌比较。24 个非零身份（包含两种 Mt.Mortar 1F 私有标签）；普通地点明确为 0。冻结联合洞穴、呆呆兽井、烧焦塔、冰之通路、擂钵山及黑暗穴原策略；关东既有楼层表不改。
- 地名审计增至 323 项。专项测试包括八图预期、单行宽度、表面层后缀缺失、连接洞错误、Lugia chamber 错层、旧洞楼层退化、楼层比较丢失及合同字段缺失；已将原专项测试纳入现行门禁。
- 仅改地点牌运行时和等长版本字符串；`Map Name Sign` 浮动 ROMX handler 指令净长度不变（JP 3B -> LD B,n + RET 3B），ROM0 指令/版本字节不增加；实际链接余量须新 MAP。地图资源、Warp、角色碰撞、存档布局、Field Moves、事件和公共地名不改。
- 376L 用户已实测除战斗返回外各项。376M Dig/Rope、怪力、376N 楼层牌及骑车跨层仍须统一实机验收；尚无城都战斗系统，战斗返回/钓鱼遭遇保留后续待办。SURF-SPEED-01 按 B 加速冲浪未实施。

## 缺失资料与签收（N 原交付时）

O 整改已收到实际 N Worktree 和匹配的 Red MAP：ROM0 29 B；原 N 文档中缺失 MAP 的说明仅为当时历史状态。O 编译日志/新 MAP、Blue/TEST 和实机验收仍缺，详见 `REF376O_AUDIT_AND_ROM0_RELIEF.md`。

1. 手机目前完整 376M 项目 ZIP/未提交差异及真实 HEAD 状态（增量由已交付补丁重建，非现场导出）。
2. 最新成功编译 Red MAP 与编译日志；附带历史 MAP 仅 REF-375，不能当作本版空间证明。
3. 连接洞穴/Lugia chamber 的明确楼层依据（若有原版官方地图或用户指定命名，以后可修正，不强称目前推定为原版明文）。
4. 376M/N 新增功能的手机录像/签收：四岛口 1F、进 B1F/B2F 跨层弹牌、同层 CAVE/Lugia 不重复弹牌、Flash 前后、菜单返回/存读档、Dig/Rope/怪力/骑车；不纳入尚未接入的战斗回程。

以上均为明确的资料/验收边界，不阻塞本轮开发候选交付；未签收不制作正式清理包。

## P 后续资料状态

N 实际 Worktree 与29 B余量的 Red MAP 已于 O 收到；O Red MAP 已于 P 收到，ROM0 110 B。历史缺失说明不再代表最新资料状态。P 新编译证据及统一实机验收仍待取得。两子洞楼层归属继续为拓扑推定。
