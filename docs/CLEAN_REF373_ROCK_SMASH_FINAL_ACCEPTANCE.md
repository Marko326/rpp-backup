# CLEAN REF-373｜Rock Smash 碎岩与动态纵向震动边缘正式交接

## 1. 来源、版本、提交边界

- 用户当前真实状态依据新上传 `REF-373O.patch`；分支 `常规功能备份`，导出正式 HEAD `d6ddd32ecf2d44e8476ea7a6afaa55ee00678523`（REF-372@）。开发版 `REF-373O@` 清理为正式 `REF-373@`。未声称已完成用户Git提交。
- 此补丁涵盖 REF-373A～O 的净效果，而不是每个已撤销的实验版本。`7号路.patch` 被导出明确排除；不包含该覆盖文件的修改。
- 累计包含游戏源码／资源及 `tools/` 审计，按模式A两笔提交。第一笔：运行 ASM、地图角色／原图／调色、战斗招式与版号；第二笔：审计脚本及README/TODO/维护/收口资料。不可把运行时 `scripts/*.asm` 归工具提交。

## 2. 保留的最终游戏行为

- 将未使用 Dive 编号 `$FB` 用作 Rock Smash：格斗、威力40、命中100、PP15、50%降低防御1级；TM08仍为 Body Slam，HM05仍是 Flash，无旧存档迁移。
- Route36 `(44,9)` 增加使用现有 Move Tutor #12 的碎岩教学 NPC，费用500，学习资格在普通宝可梦及已许可地区形态的 `baseStats`／相关表中配置；不把技能自动加入Party field menu。
- 战斗碎岩参考 Gold 原版十枚石块两批、六帧HIT预效果与已确认的38帧主时长，音效在两批出现的第0和第6帧分别触发一次；MoveDex说明改为不超宽的三行并使用已映射百分号字形。打中时复用Shadow Ball的攻击方向受击反馈。
- 野外石头独立 `SPRITE_SMASHABLE_ROCK` `$65` 和 `$11` 移动类型，使用与Gold一致的 `gfx/sprites/rock.png` 及 ROCK 调色，不覆盖怪力石头；湛蓝市6块、黑暗洞穴桔梗入口4块、冰之通路B3F1块。碎岩后隐藏、不新增存档标志，出入地图可重生，无随机碎岩遇敌或掉落物。
- 野外按A面对岩石确认，关对话框后播放Strength源音效；±2px的19步×每步2显示帧震动，原位恢复后4帧过渡，10次交替×每次2帧闪烁后移除对象；避免早期一帧一拍和额外20帧休止的错误解释。
- 373O在确认框彻底关闭且地图WRAM视图恢复后，基于当前 `wMapViewVRAMPointer` 给上下各2行准备重复边缘Tile，通过引擎已有 `REDRAW_ROW` VBlank更新图块和CGB属性。仅用于 Rock Smash；若镜头不对齐或重绘占用，依代码保护处理。不是Gold黑边填充，也不保证所有隐藏图块都是真实相邻地图内容。

## 3. 避免重新引入已撤销试验

- J/K/L：运行中写黑Tile、重写CGB属性、使用`wTileMapBackup2`等方案曾导致对话框污染；不再接入。
- M：改成±1像素会偏离已接受的Gold震动冲击力；未作为正式实现。
- N：地图加载时把屏幕边缘填进固定BG Map行，走动后行地址不对应，录像中有新紫色横条；不作为正式实现。
- O：当前录像中对话框和数处碎岩边缘显示改善，但不等于全地图／DMG／CGB／跨地图连续操作已完全验收。

## 4. 检查入口、结果与未覆盖项

- `python tools/verify_ref373o_dynamic_shake_guard.py`：动态图块位置、WRAM/Window隔离、Gold节奏约束与上下偏一行故障注入通过（静态）。
- `python tools/asm_symbol_preflight.py`：2135份ASM的本地标签预检通过；`python tools/johto_table_assert_preflight.py --root .`、`python tools/johto_warp_field_entry_gate.py --root .`的项目固定表及实时入口检查通过。
- `python tools/johto_pilot_migration_audit.py --project .`：373O开发态1560项中1522通过、38失败，与373I逐项相同；正式清理为1560项中1527通过、33失败，5项旧版本条件恢复通过，**没有新增失败**，遗留33项仍主要是历史冻结地图/路由合同。**不能写作通过全部**。
- `python tools/validate_current_project.py --skip-pytest`：在`johto_ice_path_1f_367e_audit.py`的旧`REF-369@`版本断言停止；没有后续检查全通过的证据。
- `python -m pytest -x -q`：首个失败为旧`test_alph_north_257.py`把Route36 NPC锁定为0，但实际新增Tutor 1名；此前全仓测试已出现大量类似过时合同。未完成全部pytest全绿，未冒充通过。
- Git补丁反向和正向回放可恢复用户373O工作区全部3552文件；旧Blob索引中`lugia.asm`有单个异常，应在用户本地以真正Git HEAD执行 `git apply --check`、`git diff` 检查，不能省略。
- 未运行RGBDS ROM汇编/链接，未获得当前Red/Blue/TEST的最新MAP，BANK0余量、战斗声音、地图重进/菜单/旧存档与夜间调色需用户实机核验。

## 5. 为什么旧检查没有拦截新问题、未来防回归

- 早期测试仅断言固定地图状态与版本字符串，未跟踪动态滚动位置；373N错误的固定行仍可能通过纯地址范围检查。
- 当前专项使用当前`wMapViewVRAMPointer`环形32×32地址验证；所有偶数起点两行不得进入18行可见区。对顶部偏一行(-1)和底部偏一行(+17)做故障注入，必须被失败条件拦截；同时确认未调用Window/共享文本备份。未来修改 `DrawMapRow`、VBlank队列、地图滚动起点时须重跑。
- 新增 Rock Smash 角色或教学NPC后，老里程碑测试需逐条核对真实改动后更新，不可删除整套检查只为消除红色结果。
- 最小手机复测：湛蓝市连续6块（含走动后确认）、夜间/洞穴至少各1块、取消/无技能、重新进入、打开关闭Start/YesNo、怪力原石、战斗中双方碎岩受击音效。未执行的内容不得在提交日志写成已实测。

## 6. 模式A三补丁两日志操作

`01`：当前已应用373O→CLEAN；`03`：真实干净REF-372 HEAD→完整CLEAN，二者互斥不可叠加。成功后应用`02`暂撤工具和维护文档，只保留游戏功能与正式版号用于第一次Commit；再`git apply -R 02`恢复工具和文档，第二次Commit。实际Commit／Push只能由用户决定并执行。
