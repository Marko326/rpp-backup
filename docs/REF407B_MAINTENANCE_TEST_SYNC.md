# REF-407B@ 维护测试基线同步与 Gold 环境修复

> 历史开发候选记录；用户已明确要求累计正式收口，现行版本及最新检查以 [CLEAN REF-407](CLEAN_REF407_FINAL_ACCEPTANCE.md) 为准。以下候选阶段的验证范围保留，不冒称正式版结果。

## 范围与基线

本记录对应 `常规功能备份` 分支的 REF-407B 开发候选，基于 REF-407A 修复。导出记录的最近已提交 HEAD 为 `8c4a9e15ec9c5cfa79d5dfbbc60f655da17a2695`；REF-402A 至 REF-407A 及本次修复均属于其后的未提交 Worktree，不把候选版号视为 Git 提交。

REF-402A–407A 新增24张活动地图：圆朱市4张、浅葱市/39号道路8张、湛蓝市4张、卡吉镇/愤怒之湖3张、烟墨市4张、捕虫大会公园1张。当前总表为224张活动地图、763条方向 Warp、58条活动地图连接和51个 Town Map 地标。

本轮同步修复维护测试基线与审计登记，并修正两处 Gold 室外标志。由于修改了运行时 ASM，按项目规则将开发版号从 REF-407A 升为 REF-407B；没有重新生成地图资源，也没有扩展捕虫大会玩法。

## 原问题与修复

### 1. 维护测试仍引用 REF-401/REF-384 旧数量

地图和 Warp 总表已经扩展到224/763，但当前维护测试仍硬编码174/165张地图及612条 Warp。单独的地图专项检查通过，并不能证明旧维护测试已同步；必须运行 `validate_current_project.py` 的110文件当前测试集才能暴露这类断言漂移。

已同步以下检查：

- Warp/活动地图总表及新活动地图负向注入：224张、763条；负向测试改为定位下一个未登记稳定 ID，不再使用已被占用的旧 `$70-$7f` 行文本。
- Gold 户外边界审计：覆盖224个活动槽，并固定检查槽200–223的24张地图名称及 `$00` 运行边界。
- Town Map、Save/Continue、Mt. Mortar 旧合同：保留历史槽位断言，同时补齐槽140–223的当前列表；旧槽位70–139仍单独锁定。
- Route26、Victory Road、Indigo Plateau、Dragon Den 等当前专项：更新活动地图/ Warp 总数，不降低原有路径、碰撞、到达及负向检查。
- 当前工具门禁测试：从旧的46项更新到不带 Gold 参数时的64项，并显式要求 REF-402A 至 REF-407A 六个地图工具进入当前门禁；REF-407B 只修复既有合同及运行环境。

### 2. Gold 港口环境标志不一致

Gold `data/maps/maps.asm` 将 `OlivinePort` 和 `VermilionPort` 都定义为 `ROUTE`。Gold `CheckOutdoorMap` 接受 `ROUTE`/`TOWN`；Gold `map` 宏的第六字段是电话服务标志，不是 Fly 权限。

项目 `johto_map_profile` 第一字段表示室外标志，之前两个港口都误登记为0。现改为1，并在 Fly 环境测试中固定验证槽156/158分别为 OlivinePort/VermilionPort。没有放宽其他室内、洞穴或门房的限制。

## 审计与负向验证

当前验证入口：

```sh
python tools/validate_current_project.py --gold-root /path/to/RPP_MAP_REFERENCE_VERIFIED/gold --diagnose --timeout-seconds 600 --jobs 4
```

本轮实际执行使用上传的 `RPP_MAP_REFERENCE_VERIFIED/gold`。结果：

- REF-407A 完整基线验证（已包含本轮两处港口室外标志修正，但在 REF-407B 版号递增前执行）：源码门禁65/65通过；当前维护测试110个文件分6组，6/6组通过，1472 passed、53 skipped、8项子测试通过，0失败、0超时。
- REF-407B 版号递增后复核：12个变更测试文件及版本工具测试分组执行，合计150 passed、8项子测试通过、1项全量源码门禁集成测试 deselected，已执行部分0失败。完整源码门禁重跑与110文件全量复跑未能在本轮执行时完成；不得把 REF-407A 的完整结果冒称为 REF-407B 的全量复验。
- Gold Fly 环境：477项源/Gold合同，40张室外、184张非室外，11项负向变异均被拦截。
- Warp/Field Move：355项通过，0失败。
- 地点牌与 SAVE/Continue：1126项检查通过，0错误。
- Gold 活动地图边界：224张地图、28张共用 tileset 地图、142个 Cherrygrove Surf 视口，0错误；27条既有 remap review notes 仍保留为审阅提示，不计作错误。
- Gold 注册连接几何：58条连接，11条既有 clipped strip 合同，0错误；潜在可见视口未发现缺失的非边界 Gold 图块。

## 容量和验收边界

ROM0 静态空间检查没有发现源码问题；随包 MAP 摘要显示 ROM0 余量69字节，项目下限64字节，仅多5字节。但当前缺少 `patches/RPP_MAP_版本说明.md` 和 owner-build fingerprint，静态预检不能证明该 MAP 与本轮源码为同一次构建。必须由用户本机重新构建/链接并生成新 MAP，再核对 ROM0 余量及版本指纹。

本轮没有执行 ROM 编译/链接、没有生成新 MAP、没有模拟器/手机实测。导出元数据标注附带 MAP 为 REF-407A，但缺少 `patches/RPP_MAP_版本说明.md` 和 owner-build fingerprint，不能证明其与 REF-407B 源码同次构建。脚本 PASS 不等于 ROM 或设备验收 PASS。

捕虫大会公园目前只完成独立地图注册和边界/返回检查，入口保持关闭；星期、队伍、计时、捕虫、奖品及相关事件均未实现。新增室内地图的 NPC、商店/药店/照片服务、道具与剧情事件也不应由“地图已接入”推定为完成。

## 后续地图防回归要求

1. 新增活动地图时，同步更新224/763当前基线、Town Map、Save/Continue、Gold边界和地点牌合同。
2. 新稳定 ID 的负向测试必须从当前活动表计算下一个未登记 ID，不依赖旧槽行的固定文本。
3. 每个新活动地图都要对照 Gold 的 environment、地图头、尺寸、碰撞、Warp/到达、Field Moves、音乐、边界与入口策略。
4. Fly/Teleport 室外标志以 Gold `ROUTE`/`TOWN` 环境为依据；不要把 Gold map 宏的电话服务字段误读为 Fly 标志。
5. 修改当前门禁检查数量或增加审计脚本时，同步更新 `test_ref374_current_tool_gate.py` 的登记断言。
6. ROM0 余量接近64字节下限时，新增逻辑优先评估 ROMX 迁移；不以减少审计覆盖来换取容量通过。
