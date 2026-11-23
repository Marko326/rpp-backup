# REF-374V@｜擂钵山 Field Moves 恢复与山洞通用技能对照（开发候选）

## 来源与范围

以用户已完成的 REF-374U@ 工作区为增量基线，对照 Gold 原版 `maps/MountMortar*.asm` 的对象事件、地形角色与本工程已有的 Johto FIELD MOVE 路由。**保持此前 10 处楼梯、Warp、逐格地形、地图尺寸等已修正内容**。当前未在手机构建/启动新版 ROM。

## 实际改动

- **Strength（怪力）**：Gold 原版 `MountMortar1FInside (21,43)` 与 `MountMortarB1F (9,10)` 各恢复一块 `SPRITE_BOULDER`；两张活动地图均使用现有推石对话、START 菜单、移动、声音与 Gold 烟尘流程。石头目的地必须是 Gold `FLOOR=0`，不可穿墙、推入水面、梯子、单向跳崖、WATERFALL 或越界；保留其他精灵占位阻挡。
- **跨 Bank 传参**：`engine/overworld/player_state.asm` 的 ROM0 分派仅向上述两张地图派发新 ROMX 碰撞 helper；Inside 可以本 Bank 读 role。B1F 需再一次跨 Bank 调用；`callab → Bankswitch` 覆盖 BC/HL，因此发送**D=Y, E=X**，B1F helper 还原 B/C 后以 E=0/1 返回是否是地板；不能像一般近调用一样直接用 BC 传目标坐标。两种场景都读取**石头前方第二个角色格**，并保留 sprite collision、carry、原始结果字节的 ABI。
- **资格/徽章**：在城都活动地图且 Region=Johto 时，怪力接受 Gold **Plain Badge**；同时保留已有 Kanto **Rainbow Badge** 对旧存档的兼容。对 START 菜单与面对怪力石头按 A 的两条入口执行相同规则。需要队伍有对应招式且玩家主动使用；**没有擅自赋予招式、徽章或跳过剧情**。
- **Surf（冲浪）**：擂钵山 1FOutside、2FInside、B1F 已有 Surf 实际路由与 Gold WATER 格（分别 268/172/412），1FInside 没有原版 WATER。当前工具原将上述与两张黑暗洞穴错误列为 `MISSING_SURF`，已依照真实分派、Gold 逐格水面、上/下水及路由严格重新审计并修正库存判定。Gold **Fog Badge** 资格在原 Dark Cave tileset 外扩至现役 Union/Slowpoke tileset，仅限 Johto 活动地图；旧存档 Kanto Soul Badge 兼容保留。非城都地图仍走历史原逻辑。
- **其他技能**：既有黑暗洞穴 Flash、Rock Smash、联合洞穴的 Strength、冰之通路 Strength 落石保持原有专用实现；没有给不需要的地图虚加事件和技能。擂钵山原版 4 图的两个 Strength 对象之外未发现原版 Rock Smash 脆岩对象，因此不制造额外碎岩点。Dig／Escape Rope 继续使用以前的共用流程，没有未经确认的场景落点修正。
- **Waterfall 未解锁**：原版 1FOutside 有 **48 格 `WATERFALL=9`**，本项目还没有可以复用的完整 Waterfall 场地动作链（技能调用资格、上/下瀑布移动、动画及碰撞时序）。本版只保持水流动画与阻挡，不把瀑布误变 FLOOR 或普通 Surf；待独立实现和手机验证。

## 测试与限制

- `GOLD_SOURCE_ROOT=/mnt/data/audit_gold python tools/johto_mortar_field_moves_374v_audit.py --gold /mnt/data/audit_gold` —— 通过（基于 Gold 原版地图/格子参考；纯静态）。
- `GOLD_SOURCE_ROOT=/mnt/data/audit_gold JOHTO_GOLD_SOURCE=/mnt/data/audit_gold python -m pytest -q ...` —— 精选擂钵山/怪力/冲浪/边界/历史技能相关 **132 项通过**（包括两处 Bank ABI 错传坐标的负向测试）。
- `python tools/asm_symbol_preflight.py` —— 1,870 ASM 文件本地符号预检通过。`tools/validate_current_project.py` 中新版技能、楼梯、外围、Warp/场地入口 **175 项**等检查通过，但之后停在旧冰之通路审计，其固定 `NUM_JOHTO_ACTIVE_MAPS=70`／`REF-369@` 与现有 74 图／374V 不兼容。某些较早 Surf 296 和 Dark Cave 349 里程碑快照测试同样因历史地图数和旧资源断言失败；此类不属于本次新增游戏功能的通过证明。
- **未执行** RGBDS ROM 构建／链接、MAP 各 Bank 余量核验、四目标 ROM/MAP、手机实际推石（上下左右）、冲浪落水和回岸、旧 SAV、瀑布实际功能。尤其 BANK0 的新分派增加少量指令，项目 BANK0 紧张，须以用户编译 MAP 为准；源审计不能证明容量。

## 用户设备验收顺序

1. 准备拥有怪力招式及 Plain Badge 的 Johto 存档（或已有 Rainbow Badge 的兼容档）；进入 1FInside `(21,43)` 与 B1F `(9,10)`，分别尝试 START→怪力、面向石头按 A、推向原版地板以及试图推向岩壁/水/梯子；检查动作、烟尘和是否可继续移动。
2. 准备已学会 Surf 且获得 Fog Badge 的队伍，在 1FOutside、B1F、2F 的有水位置尝试上水和回岸；不要把 1FInside 没有水面当故障。
3. 复测 REF-374U 10 座楼梯往返，不应因新石头变化而影响 Warp/空气墙；测试无 Badge、没有招式以及非城都地图是否被正确拒绝。
4. Waterfall 目前仍作为独立未实现内容；从外侧的瀑布地形无法攀登是**已知限制**，不是本次 Surf 验收失败。

## 交付与基线

开发版 `REF-374V@`，已确认本轮增量来源 REF-374U@ 未提交工作树，正式 Git 基线继续沿用分支 `常规功能备份`、HEAD `c05a4fc9714195983a3c0575c961081e80487ad2`。开发 ZIP 包含互斥的 `01_REF-374U_WORKTREE_TO_REF-374V.patch` 和 `02_REF-373_HEAD_c05a4fc_TO_REF-374V.patch`，只选择一份使用，不要叠加；不编译 ROM、不 Commit/Push、不提交正式清理包。接受前不能自称已实机通过。
