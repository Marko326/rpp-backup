# REF-377～REF-378 冲浪功能历史收口 / 离线版本门禁维护

## REF-377 历史基线与提交边界（非当前操作步骤）

- `REF-377B.zip` 的导出元数据：分支 `常规功能备份`，HEAD `6b00dd5f4feec98bb1631e158120df098cde2904`（正式 REF-376）；实际源码是带未提交改动的 REF-377B。ZIP 不含真实 `.git` 仓库，不能在此环境完成用户仓库的 Commit/Push。
- 用户确认皮卡丘冲浪按 B 加速、其他冲浪按 B 无加速；已验收的运行时逻辑保持字节不变。正式标签为 REF-377@；只收口 `data/game_version.asm`，不重复修改运行逻辑，不额外清理临时场景。
- 第一笔提交只选择 `home/overworld.asm`、`data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm`、`data/game_version.asm`。其余原工作区工具/文档差异保留，第二笔提交工具治理及相关文档。依最高优先级项目要求执行模式 A：01 当前 REF-377B→最终与 03 REF-376 HEAD→最终互斥；02 最终→仅功能，第一笔提交后 `git apply -R 02` 恢复，再提交第二笔。ZIP 同附两份独立中文提交日志。应用前核对真实 HEAD 和工作区；不将未提交候选视为新 HEAD。
- 第二笔不修改任何 ASM、图块、地图、碰撞、WRAM/SRAM，不增加 ROM0 占用。游戏版本不再增加。

## 根因与处理方式

原工作区累计补丁 41 个路径，其中此前统计 32 个为纯版本号适配；全工程预扫描 399 个 Python、2 个停用脚本，其中 118 个含条件/断言的候选（不等于 118 个缺陷）。旧版对 REF-378A 的仅升版实验为 9/22 通过。版本白名单、硬编码故障注入目标以及依版本选择功能分支均需处理。

- `tools/rpp_version.py` 统一解析唯一的实际 `db` 字符串，拒绝错误、重复、仅注释的标签；比较最低里程碑，开发字母在正式标签之前。集中记录 375A..M→374 的实际收口顺序（见 `docs/CLEAN_REF374_MT_MORTAR_FINAL_ACCEPTANCE.md`），不按单纯数字排序误判。
- 现行及本轮累计白名单使用最低里程碑；负向测试动态读取 `active_db_literal`，日志动态读取 `active_label`，不新增人工版本列表。`johto_audit_phase.py` 复用公共函数并兼容既有历史 canonical 注释夹具。
- ROM0/MAP 的实际版本读取复用公共解析器，但版本和指纹精确匹配的合同保持原样。不存在新正式 MAP 时不能声称已链接；非严格模式依原规则报告证据不足，不绕过严格模式。
- 已有历史冻结检查（如 `--historical`、`--full-pytest` 中固定旧地图数量、旧运行时状态、精确历史补丁对照）并非现行门禁；本轮不批量放宽这些合同，也不宣称所有旧快照适用新版本。此前扫描包含这些文件。今后若需将其迁入现行验证，应按真实功能合同逐项处理，不能仅改版本判断。
- 新增 `test_rpp_version.py`，测试正常升级、历史收口、旧版本、错误/重复 DB、canonical 一致性，以及在隔离副本中仅更新当前版本、运行 22 项实际源码门禁。`test_johto_audit_phase.py` 纳入默认回归。没有删除有效断言、故障注入或更改默认审计数量。

## 实际验证记录

命令：`python tools/validate_current_project.py`。正式 REF-377 与临时副本（只将 canonical 和 db 改为 REF-378A）分别运行同一完整现行门禁：

| 源码 | 静态审计 | 现行 pytest |
|---|---|---|
| REF-377@ | 22/22 | 606 passed, 0 failed, 9 skipped |
| 模拟 REF-378A@ | 22/22 | 606 passed, 0 failed, 9 skipped |

两个结果均含自动未来版源码门禁测试。9 个跳过保留原逻辑，本轮无独立 Gold 原版源码；未运行全部历史冻结 pytest。旧版本 377B 的预扫描结果不能作为新 MAP。随包 Red MAP 确认为 REF-377B，ROM0 实测 75 B；正式 REF-377@ 仅字符串少一个字符，未编译，不能报正式新 MAP 或确切余量。用户已验收功能无需重复验证整张地图；正式构建后最小确认版号及皮卡丘/普通冲浪的基本行为，生成版本一致 MAP。

## 本次交付格式纠正复核

本次根据用户纠正及 `RPP_PROJECT_CONTEXT/03_PROJECT_REQUIREMENTS.txt` 恢复模式 A 五文件交付；仅调整交付说明及补丁组织，上一轮版本治理工具、游戏运行源码不变。以上 606 passed / 9 skipped 是上一轮验收记录，不是本次复跑的新结果。本次执行 `PYTHONDONTWRITEBYTECODE=1 python tools/validate_current_project.py`，日志已显示 22 项源码审计 PASS、无已报告 FAIL，随后完整 pytest 阶段被执行环境超时中止，未得到完整回归结论。另执行 `PYTHONDONTWRITEBYTECODE=1 python -m pytest -q tools/tests/test_rpp_version.py tools/tests/test_johto_audit_phase.py -k 'not current_source_gates_accept_future_version_without_script_edits' --tb=short`，29 passed、1 deselected（耗时的未来版本全源码门禁测试未在本次快速复查中执行）。未重新编译、链接或运行 ROM，未生成新 MAP。核对导出工作区补丁内全部旧／新 Git Blob；三份交付补丁均正向及反向回放、逐路径比较文件字节及 Git 可执行位；隔离后相对导出 HEAD 恰好仅三个游戏文件，逆向恢复后得到同一最终完整状态。实际手机仓库的 HEAD 与工作区仍应在应用前确认。


## REF-377 离线脚本治理续轮（非游戏开发、未收口）

最新导出 `REF-377.zip`：真实 HEAD `e4e67edc90c27037221afda8a5a26c373a683b59`，45 个原有未提交工具/文档路径；本轮继续在其上维护，不假设第二笔已提交。独立 `pokegold_1.01.zip` 已解压作只读对照，不将 Gold 全工程加入 RPP，不改游戏版本、ASM、地图、图形或存档。

- 六个仍可执行的历史检查（冰之通路空墙、跳崖滑行、烧焦塔自行车、落洞震动边界、碎岩对象、碎岩动态边界）改用 `rpp_version.version_at_least`，不再追加历史白名单。擂钵山旧阶段分支改为最低里程碑；Flash-only 阶段仍使用精确标签，但读取真实 DB。
- 洞穴边界与碎岩负向测试动态变更真实版本 DB。洞穴边界测试要求保留原 11 张和新增 8 张已验收地图的明确 ID，不锁死总数。三套门房测试和双训练师退出测试改用最低版本；门房渐变负向测试分别针对真实 BG/OBJ doorway identity 分支，不能被后加的文字调色板分支掩盖。
- 将上述已恢复的测试加入现行 pytest 入口；未来版测试在提供 Gold 时显式传递 Gold 路径。无 Gold 的默认源码审计仍为 22 项，有 Gold 为 23 项；没有删除旧断言或把历史失败改成跳过。
- 当前 REF-377 和仅改版本的临时 REF-378A：带 Gold 源码审计各 23/23 PASS；指定专项 pytest（不含嵌套全源码升版测试）各 148 passed、1 deselected。完整现行 pytest 本轮在 23 项源码审计通过后执行超时，未取得全套新结论。
- 尚未迁移的历史冻结合同包括固定 74 图的 Fly、旧冰面跳崖 overstep 源码形态、已变更的旧擂钵山阶段合同、依赖缺失 `data/wildPokemon/nomons.asm` 的旧图鉴用例及 REF-372 特定快照策略等。需要按实际功能契约单独迁移，不允许盲目扩大门槛或跳过真实回归；本轮不声称全历史套件通过。
- 本轮只交付开发期两份互斥补丁（当前工作区增量 / 已确认 HEAD 累计全量），不做正式清理或新的游戏提交，不要求重复游戏实机验收。

## 独立审查反馈处理（REF-377，仅工具开发）

依据 `REF377_review_evidence.zip` 中的 `legacy_target.log`、`historical_source.log`、版本扫描及原始 `REF-377.zip`。真实 HEAD 仍以该 ZIP 导出记录 `e4e67edc90c27037221afda8a5a26c373a683b59` 为准；未收到新 Commit 证据。此次增量从该原始 ZIP 起算，累计包含上轮脚本补丁。未修改任何游戏 ASM、资源、版本或 MAP。

- Fly 374F：最低里程碑；按活跃描述符读取实际地图数，保留已验收 82 槽的独立飞翔权限合同，并逐地图对照 Gold ROUTE/TOWN 环境。新增槽必须提供 Gold 对照，不能直接相信运行时自己的 flag。新增洞穴错误开启 Fly、缺行及未来扩展测试。
- Ice 374J / 368F：按真实 `JohtoOverworldInjectSpecialMovement375B` → ICE 注入 → Waterfall 调用路径检查，保留十个跳崖、碰撞及清除滑行状态检查。故障注入针对实际函数（不误改同名指令的其他分支），且补上断开 wrapper 的测试。
- 恢复十二组冰面、推石、烟尘旧功能测试到现行入口；按实际最低里程碑替换版本精确匹配；旧版本故障注入动态读取真实 DB。Gold 文字等待测试取消固定临时路径，提供 Gold 时真正读取原版，无 Gold 则显式报告 skip。
- REF-372 技能策略共享适配器复用 `rpp_version`，保留旧版本拒绝及字母门槛，允许 REF-372 正式和后续版本。适配器已用合成版本输入验证，不代表完整技能策略或所有负向测试已通过；导出缺少 `data/baseStats/` 等数据。
- 图鉴 REF-364：保留 30 B 缓冲区、终止符、两额外逻辑节点、普通/HARD 两分支与去重检查；版本改为最低要求，既有 60 个地图身份必须保留但允许追加；按实际 INCLUDE 解析路径。当前导出的 `data/wild_mons.asm` 共 60 条 INCLUDE，对应文件全部不在 ZIP，原数据审计仍明确失败。未伪造数据、未把失败改成 skip，也未将未验证的整组图鉴用例加入默认门禁。需要完整 RPP `data/wildPokemon/` 原始文件后重新验证。
- 两次完整现行入口 `python tools/validate_current_project.py --gold-root <Gold1.01> --jobs 3`：REF-377 与仅更换版本 DB/canonical 的 REF-378A 各 23 项源码检查、883 pytest passed（另 6 subtests passed）、0 failed、0 skipped。均执行实际 Gold 对照及嵌套未来版源码测试。新窗口的九组专项复跑为 94 passed / 3 failed；三项均明确报真实 RPP 遇敌源码缺失。全历史 pytest 限时诊断超时，已出现失败；未完成全套验证。
- 未治理完成：旧 Ice Path 地图激活阶段、擂钵山冻结阶段、旧固定地图数/路由数及过时功能分支、全量技能策略与其他历史测试。不能把历史快照一律放宽为 >=。保留原失败供后续定位；不得宣布全部脚本已通过。
- 开发阶段两份互斥补丁：最后一次用户上传的原始 REF-377 worktree → 累计最终状态，以及已确认 HEAD → 同一状态。不做提交收口、隔离或清理三件套。实际 Git Commit/Push 仍由用户执行。


## REF-378A 复审修复（历史开发记录）

- 用户要求本轮起每次实际开发均升版。本轮 REF-377@ → REF-378A@，真实正式 HEAD 不变，冲浪功能已验收提交保留。除 `data/game_version.asm` 的 canonical / DB 外不修改运行时代码、资源、存档或 MAP。
- 实际基线：最后收到的 `REF-377.patch` 选定文件导出58路径，RPP-BASE 为 `e4e67edc90c27037221afda8a5a26c373a683b59`；58个新旧 blob 与已交付80路径累计补丁对应一致。剩余22路径没有导出，不能断言手机未应用或已应用。01 从原始ZIP反向恢复导出HEAD后应用最新58路径PATCH重建，02 从同一已确认HEAD起算；仅在实际状态匹配时使用01，应用前 `git apply --check`。不可叠加、强行应用或重置用户仓库。此前45/58/80路径交付是历史记录。
- 修复 P1-01/02/03：小型 ASM 版本文档结构白名单；严格 ASCII、无前导零、保留四位以上版本与 375A..M 历史顺序；现行入口强制 canonical/DB 精确一致；`replace_active_db` 按活动匹配跨度注入，`update_version` 同步 canonical。旧合法标签与非法标签分别负向检查。必需测试清单由显式文件名登记，删除关键测试失败。
- P1-06：项目自有顶层 Python 3 工具中所有普通 assert 改为显式异常，保持原条件和异常类型；pytest 断言保持；统一入口拒绝 -O。第三方 `tools/pokemontools/png.py` 及旧 Python2 `tools/gfx.py` 不纳入这次变更。动态震动与 Fly 以正常/优化模式负向测试拒绝旧版本。
- P1-04/05/11：洞穴现有19个ID、实际分派与源/运行时描述符交叉核验；门房 BG/OBJ 身份分支完整指令序列与跳转绕过负向；冲浪额外像素 helper、最终调用及提前返回真实指令序列负向。上述为源码检查，不是全ROM控制流仿真；其他新洞穴家族及全部角色精确覆盖需继续治理。
- P1-12：strict fresh MAP 缺 owner-build fingerprint 明确失败；普通静态检查保留布局警告。记录模式只检查布局再生成记录，独立于验证模式；不能将记录本身当成真实链接证明。现有 MAP 为 REF-377，不能用作 378A 构建证据。
- P2-02/09/13：Dark Cave 复用实际描述符/稳定ID/独立 Warp 审查合同，不锁死全局82/248；Violet四个已实际添加的原版碎岩坐标替代早期无物件的历史合同，Blackthorn仍无碎岩；Gold buffered waterfall 优先明确传入路径；必需测试文件检查。历史旧阶段合同、REF-372持续策略、完整诊断及缺失真实数据仍待完成，不宣称全历史通过。
- 本轮实际现行门禁结果（有 Gold）：REF-378A 与只更新版本字段的 REF-379A 副本均 23/23 源码检查、933 pytest passed、6 subtests passed、0 failed、0 skipped，进程退出0。严格 MAP 实际退出1：原导出无版本说明及可信 owner-build fingerprint；未生成新 MAP、未链接 ROM。未运行全历史测试，不把现行门禁通过等同全仓验收。此次只在本地隔离比较仓库建立临时基线，未提交或 Push 用户真实仓库。

## REF-378B 擂钵山持续合同与全仓诊断（历史开发记录）

- 已确认真实 HEAD `e4e67edc90c27037221afda8a5a26c373a683b59` 不变。最新实际用户导出 `REF-377(1).patch` 为80路径；上一包 `REF378A_from_worktree80_verified.zip` 目标为93路径。未收到应用378A后的新导出，不假设用户手机状态。隔离副本从原始 ZIP 反向应用原45路径补丁重建已导出HEAD，再分别回放80路径+378A增量、378A全量，两路 Git tree（字节/文件模式）完全一致。当时初版01从378A起算；后续重发包的01已改为80路径→378B，旧说明不可作为重发包操作依据。最终以新上传 REF-378B.zip 的实际97路径工作区为准；每个包的两份补丁互斥。除版本定义外不改游戏ASM/资源/MAP。
- P2-01 部分治理：374K 的原始不可变 staging JSON、15个 Gold warp、角色分布、原版逐字节资源检查保留；未激活 K（REF-374J 游戏身份）继续禁止开放三处 Route42 洞口。L/N 阶段保留71/72的明确历史数量合同，O及以后按实际活动表计数与唯一、同序的源/运行时描述符验证，保留固定ID91–95对应槽位。实际 Route42 对象 Warp 数及五条坐标/序号检查代替只查注释；没有用全局 >= 数字代替实际记录。
- 374O：保留 B1F/2F 四对 Warp、62个 Gold ledge 方向、Surf/Bike、碰撞、楼层、资源注册等原合同；动态活动表校验，按 REF-375L（见 `docs/REF375L_MT_MORTAR_LANDMARK_DEV.md`）区分旧32与新33地标，而不是任意地标；Escape 374W后检查实际深层目标的条件分派。提供 Gold 时，额外逐字节对比原版块、每格碰撞角色和原版 Warp 目标序号；负向用例同时篡改本地角色和本地哈希仍会被独立 Gold 拒绝。新增源/运行时登记不一致、错误坐标、合法旧版本、错误 Fly/地标、错误出口分派等负向测试；合成追加记录仅用于检查表计数合同，不是游戏数据。K/O 两组实际审计和 pytest 登记进入现行入口。L/N 的过时具体阶段合同仍保留待迁移。
- P2-10 部分治理：`validate_current_project.py --diagnose` 在源检查失败后继续执行所有选定源检查及pytest分组，输出各组耗时、退出码和未完成超时（124），最终任何失败均返回1；默认入口仍失败即阻断源门禁。`--timeout-seconds` 为每项/每组上限，诊断默认180秒，POSIX超时终止进程组，pytest分组完成即报告。真实子进程超时、非零返回及合成多组失败继续执行均有回归测试。未完成组不得算通过；历史模式不等于现行验收。诊断示例：`python tools/validate_current_project.py --historical --diagnose --skip-pytest --timeout-seconds 30 --gold-root <Gold>`；如需跑全部历史 pytest 去掉 `--skip-pytest`（可能耗时较长）。
- 实际最终双版本命令：`python tools/validate_current_project.py --gold-root <Gold1.01> --jobs 3 --timeout-seconds 150`。REF-378B 与仅改 canonical/DB 的 REF-379A 副本各25/25源检查、953 pytest passed、6 subtests passed、0 failed、0 skipped，四组均退出0。专项 K/O/入口26 passed。此前本轮首次完整历史源码诊断（12秒每项上限，最终强化 Gold/地标前）62项全部尝试，47 passed、14 failed、1 timeout（current migration audit），整体退出1；未完成历史全量pytest。日志不将超时算通过。Gold原始源码仍作为独立对照，不纳入工程；真实红版遇敌及基础属性文件仍缺失。未生成新版 MAP，未编译、链接、实机测试或执行用户真实 Git Commit/Push。原 REF-377 MAP 的ROM0余量76 B，候选版号相比377长1字节，预计75 B而非真实链接证据，仍需用户构建验证。


## REF-378 正式收口（当前最高优先级交付说明）

- 用户授权结束本次专项并准备正式提交。依据最新 `REF-378B.zip` 的 `RPP_PROJECT_CONTEXT/00_READ_FIRST.txt`、`02_EXPORT_INFO.txt`、`03_PROJECT_REQUIREMENTS.txt`、实际源码与97路径累计 Worktree PATCH，HEAD `e4e67edc90c27037221afda8a5a26c373a683b59`，分支 `常规功能备份`。逆向恢复并逐路径验证新旧 Git blob；ZIP 无真实 Git 仓库。已提交的 REF-377 冲浪皮卡丘不再提交。纯工具治理含版本标识，适用单提交特殊情况。01 从实际 REF-378B 到 REF-378，02 从干净正式 HEAD 到同一目标，互斥。无隔离补丁；真实提交由用户执行。
- 必要：原现行版本门禁解耦、严格版本身份/真实故障注入、现行测试完整性、优化模式防护、实际地图登记/碰撞/已有行为检查。保留既有回归与 Gold 对照，不为减少累计文件数而回滚已有保护。本轮只修三个已确认问题：交付说明、真实版本文件结构、活动描述符结构。版本门槛兼容历史简化夹具，统一真实入口要求 `SECTION "Game Version", ROM0` → `GameVersionText::` → 唯一 DB，canonical 精确一致。原检查只识别可选结构，删 SECTION/标签仍可能通过身份检查；现以真实入口负向测试拒绝。
- 原活动登记辅助函数只抓 ID 行，`IF 0` 包住同一记录或插入 `db 0` 可能绕过；现在逐条检查 4 字节字段、1 字指针及匹配 BANK 字节、runtime 描述符标签及7字节记录 ABI，拒绝表内条件/额外指令/重复标签，仍保留数量、顺序及既有阶段身份检查。用实际登记表注入同时禁用记录、额外字节与 BANK 指针错误，保留合法追加合成记录用例。这不是通用汇编器；表外条件或任意新家族需相关开发时复核，不扩大本次范围。
- 延后：未来新洞穴家族及完整 Gold 角色覆盖、测试自动发现（新现行测试手工登记即可）、REF-372 全量技能策略、图鉴真实数据、历史冻结/持续合同逐项迁移、全历史诊断。历史测试不要求在新版本全部通过；已有14项历史失败及1项超时是此前记录，不代表当前玩法回归，尚未完成分类/全历史 pytest。不得删除有效合同或把历史结果当现行验收。不为风格、测试数量、假想未来情况重写工具。
- 实际新 ZIP 的 RPP MAP 导出说明确认 REF-378B 构建 MAP；ROM0 $004B（75 B），全 ROM 可用 998264 B。正式 REF-378 字符串少一字节，预计76 B，非新链接证据；不生成或篡改 MAP。现有 ZIP 缺真实 `data/wildPokemon/`、`data/baseStats/` 及 `patches/RPP_MAP_版本说明.md`/用户构建指纹，严格新鲜度不能认证。用户构建正式版后核对版本、ROM0 ≥64 B、启动/读档即可；原玩法无变化，不重做已验收项。
- 最终实际验证（Gold 1.01 独立 ZIP 解压目录）：`PYTHONDONTWRITEBYTECODE=1 python tools/validate_current_project.py --gold-root /mnt/data/final378/gold --jobs 3 --timeout-seconds 150`。正式 REF-378 与仅修改 canonical/DB 至 REF-379A 的隔离副本各25/25源码检查通过（含82张地图、Gold 边框/接缝/视野、Warp/Field Move、ASM局部符号、ROM0布局等），63个现行测试文件、4/4 pytest分组通过，分组205（另6子测试）+235+297+221＝958 passed、0失败、0跳过，退出0。首次并行调用中断后以上为重新完整执行的记录；两轮代码一致，随后完成交付文档整理，不宣称全历史通过。专项 `python -m pytest -q --tb=short tools/tests/test_ref374_current_tool_gate.py tools/tests/test_johto_mount_mortar_stage_374k.py tools/tests/test_johto_mount_mortar_deep_374o.py tools/tests/test_rpp_version.py -k 'not current_source_gates'`（环境变量指向同一Gold）74 passed、1 deselected（嵌套测试已在完整门禁执行）。
- 实际 `python tools/johto_rom0_space_preflight.py --root . --require-fresh-map` 退出1：缺正式版本说明/可信构建指纹。布局读取旧378B MAP 75 B，不认证正式378。未编译、链接或运行ROM，未生成指纹或修改MAP，未执行真实仓库Commit/Push。用户构建后可在真实完整工程先采集版本说明，再运行 `python tools/johto_rom0_space_preflight.py --root . --record-build-fingerprint <新的指纹文件>`，然后 `python tools/johto_rom0_space_preflight.py --root . --require-fresh-map --build-fingerprint <该指纹文件>`；记录与验证分开，不能用旧MAP追补。
