# REF-411E — 对战塔跨地图引导初始化、门房自行车许可

基线：REF-410 / 651768aa3facaec6fa6ada76f3ff605d0e6a8763；增量从 REF-411D 工作区开始（附件411C + 411D增量已重放）。

## 根因与修复

411D录像约7秒进入电梯及11.5秒进入走廊时，接待员从屏幕左上角异常出现，最终又回到正确格子。LoadMapHeader 清空 C110/C210 的运行数据，普通 NPC 的首轮更新只初始化状态；第二轮才通过 InitializeSpriteScreenPosition 计算画面像素坐标。同步移动入口通过 wNPCMovementScriptSpriteOffset 直接选中 DoScriptedNPCMovement，跳过普通像素投影，故逻辑格坐标正确并不足以保证实际动画。原来的终点 CommitNPC 又重新写入地图格坐标，可能掩盖中间错误。

在 JohtoTowerGuideStartPair 发布同步移动选择器之前，验证 NPC 图形槽有效，保存两条流指针，按原生公式从当前玩家格与 NPC 格（后者含 +4 偏移）计算 X/Y 像素位置，初始化站立方向、图形索引、位移和动画计数，再按原有60FPS相位和流缓冲启动同步移动。不依赖固定延迟，不改公共移动引擎、路线、四个原版点位、CommitNPC 机制、411D 横向地毯、地图资源、Warp、存档布局。四次启动场景（大厅、电梯进、电梯出、走廊进）都重建初始像素。

Crystal `data/maps/maps.asm`（https://github.com/pret/pokecrystal/blob/master/data/maps/maps.asm）将 Route40BattleTowerGate 标为 GATE，固定 MUSIC_ROUTE_36；BattleTowerOutside 为 ROUTE、MUSIC_BATTLE_TOWER_THEME；内部为 INDOOR。门房 ID226 在 BANK $2A 的 IsBikeRidingAllowed 增加精确许可，保留原有骑车状态及标准骑车道具/快捷键许可，塔内部不放行，不扩大共享 JOHTO_GATE 图集权限。门房现有音乐配置保留；Crystal 专有固定音乐门房与 Gold 继承音乐门房分别登记。原版电梯 MUSIC_NONE 与当前候选音乐差异不在本次修复范围。

## 验证

新增 `johto_tower_guide_411e.py` 执行初始化函数的实际汇编指令子集：4个起点×3种残留值×2个图形槽=24例，检查像素、方向、图形帧、计数、位移及地图坐标不变；检查调用先于选择器/缓冲区发布、指针恢复及零槽失败保护。另检查门房稳定ID许可和负例、原有36组同步路径。此为源指令级验证，不是完整GB CPU、逐帧渲染或实际自行车实测。专项pytest 25通过、1跳过（无原版参考包）。当前门禁新增初始化审计和对应pytest。旧 Gold 门房审计尚有3项历史掩码、许可列表及跳转正则失败，未在本轮重写。

ROM0仅等长版本替换，WRAM/SRAM不增。附带的是411C红版MAP：ROM0 69B、$2A 7B、$6B 8170B；411D预计$6B减少36B；411E的$2A新增5B预计仅剩2B，$6B新增初始化代码。没有 RGBDS 0.5.2 / 411E MAP，未编译链接，须实际确认容量。未运行全量pytest。

手机复测：重点录制进电梯时接待员在(1,2)的初始转位、电梯震动后离场、进走廊从(11,2)连续带路至房门。不得从左上角出现、消失或跳变。再测左右地毯往返、两个出口、40号道路→门房→室外及反向骑车继承，进入大厅应下车。未完成的挑战结束事件仍后置；不修改本轮引导重复触发语义。
