# REF-411D — 对战塔电梯底部门格横向通行

基线：REF-410 / 651768aa3facaec6fa6ada76f3ff605d0e6a8763；增量从当前 REF-411C 工作区开始。

## 根因与修复

电梯（ID229）为4×4角色格，底行 y=3 为 `FLOOR, DOOR, DOOR, FLOOR`（角色值0,1,1,0）。原版门格不属于普通 FLOOR。411A 只登记从 (1,2)/(2,2) 向下进入门格的 STEP_ON 规则，漏掉了底行左右回入及门间换位。保留原版 role / blk / GFX / palette 和两个不同的 Warp；采用已存在的 vertical gate BeforeStep / AfterStep 配置，四条横向入口放行、四条对应 E=3 安全站立。门间及两侧地面均可双向通行，横向不会 Warp；原有向下从 y=2 进入 y=3 的 E=2 立即 Warp 保留。从横向站到门格后，如需离开，仍按原 STEP_ON 逻辑先退到上方再向下进入。边界、NPC碰撞优先级、411C 同步移动脚本和 WRAM/SRAM 均不变。

BANK $6B 配置数据增加 36B（4×4 + 4×5），表长度断言同步；ROM0 仅等长版本字符串替换。附件411C红版MAP ROM0剩69B、$6B剩8170B，预计新$6B剩8134B，须新MAP确认。

## 审计

原411A审计只检查上下入口及对战房双格地毯，没有检查电梯底行横向。将电梯专用检查纳入 `tools/johto_battle_tower_411a.py` 原有现行门禁，核对实际角色数据、精确方向表、六条有向横向步、外边界、原下向E=2和抵达配置。单元测试破坏入口坐标/将安全站立改为立即或碰撞Warp，必须失败。属于源码配置语义检查，不执行GB CPU。

已执行 `python tools/johto_battle_tower_411a.py`（PASS_STATIC_ONLY）和 `python tools/johto_tower_guide_411c.py`（36组同步步）。`python -m pytest -q tools/tests/test_ref411a_tower.py tools/tests/test_ref411c_tower_guide.py`：15 passed, 1 skipped（无原版参考包）。未自行编译或链接ROM，原版参考包未随本次ZIP附带。

手机最小复测：无引导状态下在电梯底行从左到右、从右到左，反复离开/回入两门格；不得横向Warp或穿越边界；从上一行分别向下进入两个门格，核对大厅和走廊的原有目的地；测试一条完整411C自动引导。建议塔外备份存档。挑战结束事件仍后置。
