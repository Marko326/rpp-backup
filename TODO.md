# REF-378@ — 正式收口后的剩余待办

本次离线脚本专项治理到此收口，不再为了历史测试全通过无限扩展。

## 后续按需处理（不阻断本次离线专项收口）

- [ ] 移植新的洞穴家族时，再补独立活动登记、Gold 角色与真实分派覆盖；现有19洞穴合同不撤销。
- [ ] 取得真实红版 `data/wildPokemon/`、`data/baseStats/` 后复核图鉴容量、REF-372 技能策略，不伪造资料。
- [ ] 旧阶段 L/N、冰路激活、固定旧地图数及历史测试分类按相关功能开发需要处理；历史诊断已有14失败、1超时（旧候选记录），未完成全历史 pytest，不能宣称通过。保留历史冻结合同、测试和诊断入口。
- [ ] 新增现行测试时明确登记；无需改成不受控地收集全部历史测试。

## 功能待办

- [ ] 城都战斗系统接入后，补测洞穴内战斗返回、Flash 访问状态和楼层地点牌恢复。
- [ ] 如取得 Gold 对 Connecting Cave、Lugia Chamber 的明确楼层命名依据，再复核目前按连接拓扑推定的 B1F/B2F 归属。

## 构建/资料待办（不是要求重复游戏验收）

- [ ] 用户在完整构建环境生成正式 `REF-378@` Red MAP/版本说明及构建指纹；最新 REF-378B 实际 MAP 的 ROM0 余量为75 B，不能冒充正式版证据。
- [ ] 如项目要求 Red/Blue/TEST 三目标一致发布，保留各自完整编译日志与 MAP。
- [ ] RPP ZIP 导出需确认是否排除 `gfx/tilemaps/slotmachine.map`、`gfx/red/sgbborder.map`、`gfx/blue/sgbborder.map`；不要用空文件或伪造数据替代。

## 已完成并沿用用户验收

- [x] `SURF-SPEED-01 / SURF-PIKACHU-SPEED-01`：用户实机确认皮卡丘冲浪按 B 加速，普通冲浪按 B 不加速；正式目标 REF-377@，不再重复该已验收项。

- [x] 漩涡列岛八张物理地图及 17 对双向 Warp。
- [x] 洞口自动向下步出、楼梯与地毯独立触发。
- [x] Whirlpool、Surf、Waterfall、Strength、自行车、Flash、Dig／Escape Rope。
- [x] B2F 瀑布动画、海水动画、楼层地点牌、地图边界与接缝。
- [x] 376M/N/O 已有功能按用户此前确认的结果沿用，不重复要求游戏内验收。

现行审计已解除 REF 递增依赖，保留历史冻结合同独立运行；后续仅在功能/合同变化时修改相应脚本。事件类内容继续不改。历史开发阶段记录见 `docs/REF376*.md`；REF-376 历史状态以 `docs/CLEAN_REF376_FINAL_ACCEPTANCE.md` 为准；REF-377 见 `docs/REF377_VERSION_GATE_MAINTENANCE.md`。

历史长期待办与阶段记录已归档至 `docs/history/REF376_PRE_CLEAN_TODO.md`；当前执行优先级以本文件顶部为准。
