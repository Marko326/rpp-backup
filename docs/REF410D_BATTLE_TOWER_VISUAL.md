# REF-410D 对战塔视觉修订体验版

以用户实机反馈的410C为基础，不新增地图。保留229张地图、779条方向Warp。仅替换独立室外图集的三份运行资源与本图集的WATER色槽；版本号更新为410D。无新增VRAM窗口、WRAM、SRAM、ROM0执行代码或动态图块逻辑。门房、道路、室外地图块、碰撞、Warp、大厅图形、音乐、地点牌不改。

## 视觉取舍

原始121槽压进96槽需要有意识的简化，不追求逐像素还原。410C的逐块近似合并撤销，改为建筑结构成组重绘：两侧完整蓝色窗格不改；顶部屋檐改成连贯横带，左右立面使用连续墙面；原中央紫色窗格的完整两行图案压成一行重复，底部紫色饰带统一；原入口、庭院、门房金版屋顶、树木、围栏等非改造区域保持原始资源。与采用Gold屋顶的未压缩原版相比，156处8×8图块位置发生变化，仅10种建筑metatile受影响，不能视作无损移植。保留Gold既有紫色屋顶RGB。

室外WATER色槽改用项目已有 JOHTO_GOLD_DUNGEON_DAY_WATER（Gold/Crystal DAY WATER RGB5: 31,31,31 / 8,12,31 / 1,4,31 / 7,7,7），不改共享色板定义。大厅非文字框7个槽与Gold及Crystal室内色值一致，故不改大厅资源。预览图从实际打包的2bpp/metatiles/palette数据静态渲染，不是模拟器截图，文字框和屏幕滤镜不模拟。

## 实机测试

1. 应用01增量（410C→410D）或从正式409使用02累计，两份互斥。先 git apply --check。版本号同长度，运行资产长度不变。
2. `make map`，检查红蓝MAP，ROM0至少64字节，BANK $66/$6B正常链接。
3. 从40号道路通过门房到塔前，重点看左右窗户、中央紫色立柱、屋檐、门房及原有道路颜色；蓝玻璃应明显恢复深蓝，窗格连续。上方屋檐为容量折衷，与原版不同。
4. 绕塔行走，打开/关闭菜单，在室外安全地板保存后重启；检查滚动、图形、颜色及地点牌。
5. 从两扇门进入大厅并返回门房/40号道路，确认上一版通行无回归。大厅入口/电梯状态不变，不需要测试尚未实现的对战服务。
6. 若不满意，可先备份存档，反向撤销同一份增量补丁；本轮不改变地图坐标。若撤回到409须先退出新增地图。

## 本地静态检查

```
python tools/johto_battle_tower_facade_410d.py --reference /path/to/reference
python tools/johto_battle_tower_410c.py --reference /path/to/reference
RPP_MAP_REFERENCE_ROOT=/path/to/reference python -m pytest -q tools/tests/test_ref410c_tower.py tools/tests/test_ref410d_tower_facade.py
```

环境未提供RGBDS，未编译或实机。整轮门禁未重跑；历史410A/B是冻结的离线合同，不作为现行运行测试。

> 历史体验记录。正式410实际运行状态、验收边界及后续待办见 `CLEAN_REF410_FINAL_ACCEPTANCE.md`。
