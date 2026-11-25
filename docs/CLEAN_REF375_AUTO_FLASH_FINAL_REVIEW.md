# CLEAN REF-375｜自动 Flash 静态审查与交付记录

## 基线及范围
- `常规功能备份`，导出 HEAD `011370c65f458ffd6481bc0caa3702926f29388d`，正式 REF-374@；本轮输入 `REF-375S.patch` 与 ZIP 内 Worktree patch 字节一致。47 个变更路径的旧/新 Git blob 均已核对。无 `.git` 对象，不能独立证实真实仓库 HEAD；应用前用户核对 `git rev-parse HEAD`。
- 用户认可 375S 平滑过渡，明确要求不进行设备验证而静态审查后清理。保留 375S 游戏逻辑，仅正式版号 REF-375@ 与一处错误的位分配注释修正。不带入 375T Pokey Flash 测试夹具；原战斗测试模式保留。

## 运行链核对
- `WarpFound2` / Johto registered warp 设置照明，`LoadMapHeader` 经 `JohtoPilotSyncMapIdentity` 按物理地图 ID 登记，普通 `UpdateMapNameSign` 消耗 pending。Rock Tunnel 两层需要 offset 6、Boulder bit0 及队伍实际 Flash；Dark Cave 两图与 Mt. Mortar 四层需要 offset 12 及实际 Flash，无自动徽章门槛；非目标地图清空访问状态。已照明及同一家族重复访问不问。
- 队伍计数 1..6，逐只扫描四个槽，第一只匹配返回零基索引/carry；不修改 `wWhichPokemon`。Yes 再检查队伍，昵称由 `GetPartyMonName` 复制；No 跳过音效及照明。手动 Flash 的 Johto Zephyr/Boulder 兼容及 Kanto Boulder 条件保持旧代码。
- Yes：Gold 1.01 Flash pulse/sweep 数据附加于现有表尾，不改变旧音效编号；等待音效、渐白、清光照偏移、刷新场景调色板、全白峰值绘制地点牌、渐显。No：直接绘制地点牌。`FlashPromptPrepareMapNameSign375Q` 停止自动 BG 传输，仅进入地点解析/绘制分支；成功才置 bit6，无有效地点牌走原关闭。HOME 先切地图 Bank，消耗 bit6 后继续完整地图及精灵恢复，按原 `push af` / `jp CloseTextDisplay` ABI 恢复 Bank；不递归。Warp Pad pending 时延后预地点牌，Fly 特例不改。
- `wFlashCaveVisitState` 占用原匿名 `$CC95`，`$CC96` 后续地址不变，非 SRAM。CGB palette7 在 `$FE` 映射时独立保留 UI，0..6 和 DMG 映射不变。没有新增地图、连接、Warp、碰撞、Waterfall、Party 或 SAV 布局变化；不改变原有正式运行指令。最终版号较 375S 缩短一字节；相对 HEAD 的 HOME 新分支11 字节（静态指令估算），实际 BANK0 容量未核实。

## 审计历史及新增防回归
早期 N/O 版本在 Flash 回调内递归地点牌并绕过正常关闭，旧审计反而要求该结构；P 回到标准关闭，Q 使用纯绘制和一次性 bit6，R 提前隐藏窗口造成二次显隐，S 把交接移到全白峰值。旧 R 时序断言不足以检测地点牌出现过晚；现行检查禁止递归、遗漏 Bank 保存、错误位清除、提前隐藏和渐显后绘制。清理时发现原资格检查主要比对指令片段，不能保证跳转方向；新增对去注释的完整资格分支序列检查和四项负向注入（地区分支颠倒、城都误走关东、招式 carry 反转、同洞 guard 反转）。其他现行版本门禁对齐 REF-375@，历史冻结合同不改游戏行为。

## 实际执行结果
- `PYTHONPATH=. python tools/validate_current_project.py`：18 组实际源码审计全部通过；现行 pytest 两组分别 229 passed 与 135 passed / 1 skipped（合计 364 passed、0 failed、1 skipped）。跳过为外部 Gold 1.01 工程依赖的 Waterfall 对照。
- `PYTHONPATH=. python -m pytest -q tools/tests/test_ref375n_auto_flash.py tools/tests/test_ref375r_flash_ui_palette.py tools/tests/test_ref375s_flash_white_peak.py`：90 passed（包含新增四项负向注入；属于现行测试子集）。
- `PYTHONPATH=. python -m pytest -q tools/tests -ra`：包含历史冻结测试，139 failed、1737 passed、200 skipped、94 subtests passed；与 375S 先前记录的 139 failed、1733 passed、200 skipped、94 subtests passed 对比，失败总数不变，新增四项通过。两次 FAILED 节点名称集合完全一致。 历史失败包含旧地图数量、Warp、旧版本和旧执行合同，不等价于现行门禁失败；未逐项修复。
- 375S ZIP 内 3396 文件字节及执行位与本次实际前置工作树一致；47 个累计变更文件的旧/新 Git blob 校验通过。与 375S 相比，1870 个 ASM 中仅版本文件与洞穴状态注释改变。

## 风险与后续
仅静态审查，不保证 ROM 链接、JR/Bank 容量、真实 VRAM/VBlank、音频时长或设备表现。用户提供的 375S 视频和反馈仅支持擂钵山过渡观感；全场景运行未验收。用户本轮不做手机测试；如以后需最小复核，建议本地 Red/Blue 构建、MAP/BANK0，Rock Tunnel 有无 Boulder、城都无徽章且有 Flash、No/Yes、同洞跨层、出洞重进、Warp Pad、无地点牌、CGB/DMG、SAVE/CONTINUE、战斗及手动 Flash。既有历史失败和外部 Gold 1.01 对照缺失保留；Gold NPC/事件/道具/HM07 未在本轮实现。以后新增暗洞应按真实地图 ID、照明时序、Bank 和 Window 所有权审计，不借用存档或音频位，不用静态 PASS 代替设备验收。

## 交付
模式 A：01 当前 S→CLEAN 或 03 HEAD→CLEAN 二选一；02 CLEAN→仅功能（撤回工具、测试及维护文档）；第一笔提交后 `git apply -R 02` 恢复，再提交工具。AI 不编译、链接、Commit/Push；自动导出的 `RPP_PROJECT_CONTEXT` 不进入补丁。
