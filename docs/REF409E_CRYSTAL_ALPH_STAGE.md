> 历史开发记录：已纳入 [CLEAN REF-409 正式收口](CLEAN_REF409_FINAL_ACCEPTANCE.md)。下方候选版号及测试范围为当时状态；遗迹仍仅离线。

# REF-409E：Crystal 阿露福遗迹隐藏房间离线准备

## 基线和边界

用户已确认 REF-409B 百货屋顶风格修复和 REF-409C 湛蓝占卜屋。本次接受保留 Gold 铃铛塔后入口的决定；不保留 409D 三贤者改图。当前游戏实际运行状态（除版本字符串 REF-409E@）应与 409C 相同：226 张活动地图、768 条登记 Warp。尚未分配或激活隐藏房间稳定 ID，也未新增 ROMX/WRAM/SRAM 资源占用。此阶段不宣称新增地图可玩，不编译 ROM、不生成 MAP、不提供实机验收结论。

## 原版新增房间与金版优先

四个系列（Kabuto、Omanyte、Aerodactyl、Ho-Oh）各一间 Item Room 与 Word Room，共 8 张新图、5 个独立布局。道具房原版共享 4×5 个地图块（8×10 角色格）；文字房宽 10 个地图块，高分别为 7、8、7、12。数据保存在 `data/johto_alph_crystal_stage/`，仅用于离线接入准备。

- 对照原版共享两组 96 tile 的 Crystal 遗迹图集以及现有 Gold 图集。现有 Gold 遗迹使用的 57 个 tile 图形及标签与 Crystal 一致；同图形、同配色标签的素材全部优先取 Gold，未找到对应图形的新增字形/洞口资源保留 Crystal。
- 对候选使用的 Gray/Brown/Yellow/Water 四种标签比较两版原始 DAY RGB5 色值，并与项目现有 Gold 遗迹配色核对，均相同。不导入新的色值。像素与配色标签作为去重键；每一项新组合都做源像素与候选逐像素回读。
- Item Room：42→42（Gold 31、Crystal 11）；Kabuto Word Room：94→92（Gold 26、Crystal 66）；Omanyte Word Room：98→93（Gold 26、Crystal 67）；Aerodactyl Word Room：98→92（Gold 26、Crystal 66）；Ho-Oh Word Room：102→95（Gold 26、Crystal 69）。各独立候选均不超过 96 tile；共享图集与活动地图资源完全不动。
- `source/` 保留本轮原版输入；`candidate/` 提供可继续接入的独立 96 tile 图集、2bpp、metatile、palette、地图块和离线角色网格。`contract.json` 记录完整映射、SHA-256、颜色和原版事件目标坐标。角色编码为离线 ABI，不可直接当作现有移动角色值。

## 为什么未开放入口

当前 Gold 遗迹的拼图采用未解锁地板状态，尚未实现原版掉落和四个隐藏墙条件。Crystal 四个原拼图房都新增 (4,0) 的条件入口，原版闭墙块 `$2e`、开墙块 `$30`；相对 Gold 的原始 `.blk` 两个块发生变化。原版共有 32 个相关 Warp **事件记录**（4 条条件隐藏入口、8 条下向地毯、12 条 PIT、8 个文字房 FLOOR 记录）。8 个 FLOOR 记录不能未经原版触发语义验证就当作可步行反向 Warp。四个落入中央大厅的目标在现有 Gold 布局都是 FLOOR；这不是实际 Warp 执行或落地动画验收。候选原版事件格的离线连通性已检查。

后续需要：独立候选图集加载和 BANK 容量评估；稳定 ID/头描述表；精确的隐藏墙与 PIT 到达、二次坠落防止、存读档及逃脱路径；原版隐藏条件事件；道具、未知图腾文字读取等。未完成前不开放四个入口，不能让普通玩家落入无回程的测试区域。现有 Gold 拼图房及中央大厅不改布局、碰撞或路由。

## 验证

```
python tools/johto_alph_crystal_409e.py
python tools/johto_alph_crystal_409e.py --reference /path/to/RPP_MAP_REFERENCE_VERIFIED
python -m pytest -q tools/tests/test_ref409e_alph_crystal_stage.py tools/tests/test_ref390a_alph.py
```

离线门禁同时核对已有 390A 遗迹原版审计及 226/768 登记表，不允许 candidate 路径进入任何运行 ASM。若本地需要编译，仅核对版本和旧 Gold 遗迹、屋顶及占卜屋回归，不需要寻找新隐藏入口。本轮的资源预览是直接按候选地图块、图集及 Gold RGB5 颜色渲染，并非 ROM 实机截图。
