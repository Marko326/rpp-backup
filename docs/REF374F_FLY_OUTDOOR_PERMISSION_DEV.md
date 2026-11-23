# REF-374F@｜城都飞翔仅允许室外地图（开发候选）

## 基线与范围

- 正式 Git 分支 `常规功能备份`，导出 HEAD `c05a4fc9714195983a3c0575c961081e80487ad2`，正式游戏 `REF-373@`；本批候选从已验证的 `REF-374E@` 源码制作 `REF-374F@`，无新的 Git 提交。
- 只改飞翔**出发地**许可，绝不修改 Kanto 特殊 Fly、目的地访问位、Johto Fly 列表左右顺序、Teleport 或地图 Warp。没有 ROM0 新代码。

## 根因与修复

`engine/menu/start_sub_menus.asm::.fly` 旧逻辑在雷霆徽章判定后，如果 `wCurMap==$FC` 且 `wCurRegion==Johto` 就无条件跳转 `.canFly`，绕过已经存在的 `CheckIfInOutsideMap`。70 张活动地图公用 `$FC`，该条件无法区分室外与洞穴／室内。删除这条分支之后，保留关东 `MT_MOON_SQUARE`、`VIRIDIAN_FOREST`、`CELADON_MART_ROOF` 三项原例外，其余全部执行原来就存在的 `callab CheckIfInOutsideMap`。

`home/rom0_relief_349.asm` 的原帮助函数对城都查询稳定地图 ID 对应的 `JohtoPilotMapProfiles` 环境字段，返回 Z 允许或 NZ 拒绝；关东仍使用原图块集规则。城都活跃地图 70 张，其中 31 `outdoor=1`，39 `outdoor=0`；洞穴、室内、门房、塔楼和森林按已有 Profile 拒绝。Gold 原版 `engine/events/overworld.asm::.TryFly` 使用 `GetMapEnvironment` + `CheckOutdoorMap`；`home/map.asm::CheckOutdoorMap` 只接受 `ROUTE` 和 `TOWN`。

## 新增门禁、操作与防回归

1. `python tools/johto_fly_environment_374f_audit.py --root . --gold-root /path/to/pokegold`：校验原版和改后代码顺序、徽章／关东三特例、拒绝文字／Fly 目的地、70 个 Profile 环境比特、正确的稳定地图 ID 入口与非法目标拒绝；9 项注入确认能拦截重现漏洞。没有原版目录可不传 `--gold-root`，但仍执行项目内部检查。
2. `python -m pytest -q tools/tests/test_johto_fly_environment_374f.py`：新的 70 图许可和故障注入单测。
3. `python tools/validate_current_project.py --gold-root /path/to/pokegold`：新门禁放在旧冻结里程碑前；已有的历史版本／地图数量断言失败不等同于本批回归成功或失败。
4. 需单独复跑旧 REF-374A～E 关键检查及 `tools/johto_fly_visit_audit_280.py`，确保目的地逻辑没有回归。

之前检查器为什么漏掉：原来的 Fly 访问审计只检查目的地访问信号和落点，未跟随战斗外技能菜单 `.fly` 到 `CheckIfInOutsideMap` 的出发地判定。新增门禁将这两个关注点分开，在新地图注册时同时审查 Profile 的 outdoor 字段。

## 用户手机验收与已知边界

- 室内拒绝：黑暗洞穴桔梗侧与烟墨侧、冰之通路 1F／B1F／B2F／B3F、烧焦塔 1F／B1F、城都宝可梦中心和门房。不需要每层都录长视频，可按场景代表位验证。
- 室外通过：正常城都道路、城镇、湖边且具备原项目要求徽章；未解锁的飞翔目的地仍不可选。
- 关东特例地点和普通关东室外保持原行为；不要为飞翔改 Teleport 以免引入未经授权的功能。
- 本批没有 RGBDS ROM/MAP、BANK0≥64 B 和旧存档运行证据，静态测试 PASS 不代表用户设备 PASS。

## 本轮实际执行（开发阶段）

- `python tools/johto_fly_environment_374f_audit.py --root . --gold-root /mnt/data/fly_audit_gold`：PASS，13 组合同，31 室外／39 非室外，9 类注入全部被拦截。
- `python -m pytest -q tools/tests/test_johto_fly_environment_374f.py`：2 passed。
- `python tools/johto_dark_cave_gold_dark_374e_audit.py --root . --gold-root ...`：11 合同＋7 注入通过。REF-374D B1F 骑车：9＋6 通过。REF-373O、374A～C 相关专项、70 图表长度、168 Warp／Field 入口、2135 ASM 标签检查：通过。
- `python tools/validate_current_project.py --skip-pytest --gold-root ...`：前 9 项含新 Fly 专项 PASS，随后旧 `johto_ice_path_1f_367e_audit.py` 仍要求 `REF-369@` 而失败；不是全项目通过，也不是本次运行时代码造成的失败。
- `pytest tools/tests/test_rom0_relief_349.py tools/tests/test_johto_fly_visit_280.py`：两项历史失败，一项固定旧 bike helper 哈希，一项要求版本号注释 `REF-5.62.374` 但注释仍为正式基线 `REF-5.62.373`。在修改前 REF-374E 原状态复跑也相同（9 passed、2 failed、1 skipped）。没有为全绿修改独立 bike 行为或把正式基线注释冒充新正式提交。
- 本批不调用 rgbasm/rgbfix，不编译／链接任何 ROM；也不做 Git Commit、Push。
