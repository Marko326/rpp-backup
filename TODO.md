# CLEAN REF-376@ — 剩余待办

## 功能待办

- [ ] `SURF-SPEED-01`：冲浪时按住 B 加速，松开恢复；需同时保护上岸、地图切换、菜单及 Waterfall/Whirlpool 强制移动速度。
- [ ] 城都战斗系统接入后，补测洞穴内战斗返回、Flash 访问状态和楼层地点牌恢复。
- [ ] 如取得 Gold 对 Connecting Cave、Lugia Chamber 的明确楼层命名依据，再复核目前按连接拓扑推定的 B1F/B2F 归属。

## 构建/资料待办（不是要求重复游戏验收）

- [ ] 用户在完整构建环境生成正式 `REF-376@` Red MAP/版本说明；上一份真实编译证据为 REF-376O MAP，ROM0 余量 110 B，不能冒充 376@ 新链接证据。
- [ ] 如项目要求 Red/Blue/TEST 三目标一致发布，保留各自完整编译日志与 MAP。
- [ ] RPP ZIP 导出需确认是否排除 `gfx/tilemaps/slotmachine.map`、`gfx/red/sgbborder.map`、`gfx/blue/sgbborder.map`；不要用空文件或伪造数据替代。

## 已完成并沿用用户验收

- [x] 漩涡列岛八张物理地图及 17 对双向 Warp。
- [x] 洞口自动向下步出、楼梯与地毯独立触发。
- [x] Whirlpool、Surf、Waterfall、Strength、自行车、Flash、Dig／Escape Rope。
- [x] B2F 瀑布动画、海水动画、楼层地点牌、地图边界与接缝。
- [x] 376M/N/O 已有功能按用户此前确认的结果沿用，不重复要求游戏内验收。

事件类内容继续不改。历史开发阶段记录见 `docs/REF376*.md`；正式状态以 `docs/CLEAN_REF376_FINAL_ACCEPTANCE.md` 为准。

历史长期待办与阶段记录已归档至 `docs/history/REF376_PRE_CLEAN_TODO.md`；当前执行优先级以本文件顶部为准。
