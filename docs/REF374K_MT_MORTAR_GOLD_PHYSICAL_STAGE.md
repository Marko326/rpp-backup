# REF-374K 擂钵山原版物理地图预备（本包不启用地图）

## 范围和版本

本轮仅冻结 Gold 的两张地图 `MountMortar1FOutside`（稳定 ID91，20×18 block）和 `MountMortar1FInside`（稳定 ID92，20×27 block）。原始 32×32 block 图、每 16×16 格角色与原版 Warp 参考信息分别置于 `data/johto_mount_mortar_stage/`。游戏仍是 **REF-374J@、70 张活动地图**。没有新增任何路由、装备、技能、野怪、NPC、剧情或活动地图；42 号道路的三处洞口仍封闭。这是尚未激活的资源预备阶段，**不是完成 R1/R2 的游戏开发补丁**。

## Gold 入口合同

| 原版 42 号道路洞口 (X,Y) | 进入 1FOutside 的 Gold Warp | 返回外部的 1FOutside 格 (X,Y) | 目标 Route42 Gold Warp |
|---|---:|---|---:|
| (10,5) | #1 | (3,33) | #3 |
| (28,9) | #2 | (17,33) | #4 |
| (46,7) | #3 | (37,33) | #5 |

注意 Gold Warp 序号从 1 开始，RPP 运行序号从 0 开始。1FOutside 其余 6 条内部传送（2F 1 条、1FInside 4 条、B1F 1 条）此阶段不注册，后续开放时必须成对检查。1FInside 的 6 条原版传送也已记录但未开放。

## 关键碰撞风险

- `MountMortar1FOutside` 40×36 个角色格：普通地面 419、墙 629、水 268、UP_WALL 67、**瀑布 48**、洞口 3、梯子 3、向下离开地毯 3。当前没有 Waterfall 野外入口，不得把瀑布错误转成普通水面或墙洞捷径。
- `MountMortar1FInside` 40×54：有上下崖壁、多种跳崖方向、楼梯和两处下向地毯。不能只复用 1FOutside 简单走路判定。
- Gold `TILESET_DARK_CAVE` 的图块资源别名指向 `cave_metatiles.bin`；它与项目现有 `johto_dark_cave_violet_gold.bst` 字节一致，但不能据此推断地图上允许冲浪、蹬车、飞翔、Dig、禁用项和出入口安全均已接好。

## 下一个可玩开发批次（R1→R2）

1. 1FOutside 注册唯一固定 ID91、Append-only 活动槽、Header/Bank、Gold 图块／碰撞、夜间调色、洞穴音乐、非室外 Flying 标志。
2. 路线中仅开放真实 Gold 42 号道路的三处洞口与 1FOutside 的三条返回口；Gold 1基→运行0基正确换算，保持已有 Route42 西门房 warp0/1 不变。
3. 区分普通地面、UP_WALL、水面和 Waterfall。尚未完成的内部 CAVE/LADDER 和 2F/B1F 出口不应触发错误 Warp；新的地图必须可退回到原来的 Route42 安全地面。
4. 对照 Gold 逐格碰撞、Warp、边缘、地图连接、Surf/飞翔/Dig、骑车、音乐和旧存档；最后由用户在本地构建 Red/Blue/TEST Red/TEST Blue 并查看 MAP/BANK0≥64B，再做手机验收。未经这一步不宣布可玩。

## 可复现审计

`python tools/johto_mount_mortar_stage_374k_audit.py --root . --gold-root /path/to/pokegold`

`python -m pytest -q tools/tests/test_johto_mount_mortar_stage_374k.py`

`--gold-root` 强化为对用户原版源码逐字节读取；未指定时依然校验冻结哈希、尺寸、事件角色与未激活保护。新审计已进入统一入口最前列，但历史 REF-369 版本/地图数量断言仍可阻断完整门禁。未编译 ROM，未 Commit/Push。
