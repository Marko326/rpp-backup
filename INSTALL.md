# CLEAN REF-410@ — 对战塔物理地图第一阶段收口

用户反馈410E画面比410C/D明显正常，未报告新的明显问题，要求复核后清理；不视为所有通行、存读档及设备场景逐项通过。以正式409（410D导出HEAD `532ca236410e72aa9e061423dbc7366c5f09b225`）为记录基线，保留410E运行行为，仅去掉版本字母；模式A功能、工具分两笔。当前未能取回完整源码及原版参考包，已核对累计410D及410E增量补丁可读内容、完整二进制与既存原版SHA256、补丁变更范围；不宣称全工程门禁或重新编译通过。实际工作区需按交付指引再核对。

新增对战塔门房、室外、大厅三张物理图（ID226–228），活动地图229、方向Warp779。40号道路采用Crystal完整布局（34/180块差异，430水格），复用Gold普通素材和配色；碎岩(7,11)、(6,9)、(7,8)及路牌(14,10)遵循Crystal位置。对战塔独立室外图集在VBlank分发中跳过不兼容的旧动画；不影响普通道路动画。保持96图块窗口，塔身仍简化而非完整Crystal还原；大厅专用色板、剩余三张室内图待独立物理地图专项，NPC、道具及对战事件不开发。不新增WRAM/SRAM和存档结构。

后续移植遵循：选定区域先采用完整Crystal布局及物件坐标；同类图形/配色优先Gold，Crystal独有图形及专用配色优先保留Crystal；独立复核metatile、碰撞、Warp、图块动画、VRAM占用、菜单恢复及旧档坐标。不得把静态图集渲染等同于设备验证。

详见 [正式收口记录](docs/CLEAN_REF410_FINAL_ACCEPTANCE.md)。

---

正式提交前核对实际HEAD/工作区，依次执行 `git apply --check`、相关专项及 `python tools/validate_current_project.py --reference-root /实际参考包解压根目录 --skip-pytest`，本机构建Red/Blue及检查新MAP（ROM0≥64B、受影响BANK）。01清理增量与03基线全量互斥；02用于隔离工具文档，第一笔功能提交后反向恢复02。升级或回退前离开40号道路及新增地图并备份存档。

# CLEAN REF-409@ — 水晶补充地图及资源准备正式收口

按实际累计差异及项目模式A拆两笔，上一轮408单提交例外不沿用。01清理增量409E→409，02工具反向隔离409完整→仅功能，03正式408→完整409。01和03互斥；应用01或03后应用02、提交功能，再git apply -R恢复02并提交工具。先git apply --check；保护导出之外的本地修改。

升级或回退前备份存档，先离开新增屋顶、占卜屋及湛蓝市改造区；有13个旧可站立格变为障碍。正式版由用户本机 `make map`，核对新红蓝MAP、ROM0≥64B及$6A资源区；旧408红版ROM0余70B不证明409链接结果。

现行双版原始资料门禁：`python tools/validate_current_project.py --reference-root /实际参考包解压根目录 --skip-pytest`。完整双版参考门禁68/68通过；地点牌1099项、Warp/Field Move 357项通过；Gold边界226张0错误（27条审阅提示）；相关pytest 52项及12子测试通过。完整历史pytest未运行；本轮未链接ROM。

---

# CLEAN REF-408@ — 城都地点牌显示策略正式收口

本次实际导出 `REF-408D.patch`，分支“常规功能备份”，基线正式407 HEAD `0e7820a8696811a6e40f5473d4c05cafd9258d9a`。8个文件的旧/新Git Blob全部核验一致。用户明确要求功能、工具及维护文档合并单笔提交，沿用382单提交例外，仅限本轮，不改变长期模式A/B判定。交付01清理增量408D→408、02基线全量407→408及一份中文提交日志；01/02互斥，先 `git apply --check`，再应用其中一份；保护选定导出之外的本地修改。不制作工具反向隔离补丁，不代编译、Commit或Push。

正式构建由用户执行；使用 `make map` 后核对新红蓝MAP及ROM0≥64B（407红版70B仅为旧版参考），必要时复测地点牌与存读档，不以旧MAP代替新链接结果。

详见 [正式收口记录](docs/CLEAN_REF408_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-407@ — 城都剩余固定地图登记及歌舞厅正式收口

实际导出分支“常规功能备份”，HEAD `8c4a9e15ec9c5cfa79d5dfbbc60f655da17a2695`（正式401）。140项累计差异双向Blob验证通过，历史两笔提交的131项最新目标Blob与重建基线一致。用户要求收口，沿用401等多候选累计收口先例，去除407C字母后缀，正式REF-407@。模式A：01当前407C→正式407；02最终→仅功能（撤回工具、离线合同及文档）；03正式401→完整407。01/03互斥；先检查后应用01或03，再应用02并由用户提交功能，`git apply -R` 恢复02、核对执行位并提交工具。自动导出目录、MAP和参考包均不进入补丁。AI不编译、不Commit/Push；实际仓库有额外修改须自行保护。

详见 [正式收口记录](docs/CLEAN_REF407_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-401@ — 吉花、桔梗、桧皮、满金及34号道路正式收口

实际用户选定工作区导出 REF-401A.patch（130文件），基线正式397 HEAD `8e172f1d7630151b6e11314e2166c4eaf5d88fdc`；基线由397A源码和正式397清理准确重建，上传补丁全部130个文件的内容哈希匹配。正式目标REF-401@，模式A。01清理增量401A→401；02工具反向隔离401→仅功能；03全量正式397→401。01与03互斥，先 `git apply --check`；应用01/02后提交功能，`git apply -R` 恢复02后提交工具。选定导出不保证包含未选文件，勿强制覆盖。用户自行编译、MAP、实机、Commit及Push。

详见 [正式收口记录](docs/CLEAN_REF401_FINAL_ACCEPTANCE.md)。

---

# CLEAN REF-397@ — 城都道馆及若叶镇正式收口

实际基线正式395 HEAD `0feb3186f44dac524403001df4b0728f835fa1b1`，分支“常规功能备份”；当前为用户实际397A工作区，附对应红版MAP（ROM0余69B）。用户明确要求累计清理，目标REF-397@，模式A双提交；不推定逐项实机通过。

01清理增量：397A→正式397；02工具反向隔离：正式397→仅功能；03基线全量：正式395→正式397。01与03互斥，先 `git apply --check`。应用01及02后按第一份日志提交功能，`git apply -R` 恢复02后按第二份日志提交工具。由用户自行编译、核对新MAP及Commit/Push。

升级前建议在道馆外正常存档，旧即时存档不作为兼容目标。正式397构建后核对ROM0≥64B及$2C余量。

详见 [正式收口记录](docs/CLEAN_REF397_FINAL_ACCEPTANCE.md) 与 [长期路线图](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-395@ — 正式收口交付

基线为实际工作区导出所记 HEAD `eae0c651b1a09041829e7ac368aa5e6808c80237`（正式393）。当前395B使用01清理增量；02暂时隔离脚本及离线参考资料，功能提交后反向恢复02并提交脚本；03仅供干净393恢复完整395，勿叠加。应用前执行 `git apply --check`，恢复脚本后检查权限。

累计收口394A–395B：满金百货1–6F及电梯七图、浅葱/枯叶港与高速船九图，共16图、64条新增方向Warp；165活动地图、552方向Warp、58连接、51地标，Gold固定登记163/222（73.42%），59张待登记。保留百货16处楼梯自动下行、B1F双格电梯口及七层动态选层；港口船舱保留原版碰撞、楼梯/梯子、配色、地点牌及BANK迁移。浅葱登船仅原港返回；枯叶港两图暂独立保留，旧关都渡轮站及圣特安努号不改，不开放跨地区轮渡。存档长度不变。

用户确认394A编译成功，并要求395B累计收口；未提供395B完整编译/MAP及逐项实机记录。正式395以本次实际工作区导出为依据，保留既有运行逻辑，版本号由REF-395B@改为REF-395@。下一阶段396城都八座道馆九图；跨地区交通、航班、船票和二世代剧情由用户后续确定。

---

# CLEAN REF-393@ — 四组地图及楼梯、配色、地点牌正式收口

用户反馈393C看过、无太大问题，并明确要求累计正式收口为两笔提交，不逐版本提交。当前基线为用户上传393A.patch（BASE `b36277e49a0b651101ba37b0aa67f13b13e9bdb6`）加已交付393C累计修正；由388A导出与388/389清理重建正式389源码。未取得手机端Git对象、393C最新完整工作区导出或新MAP；不推定逐项实机测试均通过。

- `01_REF-393C_to_CLEAN_REF-393_INCREMENTAL.patch`：当前393C工作区→完整正式393。
- `02_CLEAN_REF-393_TOOL_REVERSE.patch`：完整393→仅功能；第一笔功能提交后 `git apply -R 02_CLEAN_REF-393_TOOL_REVERSE.patch` 恢复脚本、测试、离线资料及维护文档，再执行 `chmod +x tools/johto_radio_392a.py`（Git反向恢复新建可执行脚本可能丢失权限），进行第二笔脚本提交。两笔版号均为REF-393@。
- `03_HEAD_b36277e4_RECONSTRUCTED_to_CLEAN_REF-393_FULL.patch`：重建正式389→完整393；01/03互斥，不能叠加。先核对实际HEAD、工作区及 `git apply --check`；保护未导出的本地修改。
- 用户自行构建、核对新MAP（ROM0≥64B）及Commit/Push；不使用旧MAP证明新链接余量。

详见 [正式收口记录](docs/CLEAN_REF393_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

以下开发候选及更早记录为历史。

---

# REF-393C@ — 全活动地图地点牌补漏

01_REF-393B_to_REF-393C_INCREMENTAL.patch用于已应用393B工作区；02_REF-393A_to_REF-393C_FULL_FIX.patch用于仍为393A的工作区（包含393B配色与楼梯修正），二选一，先git apply --check。源自用户393A导出及已交付393B补丁重建，未持有手机端Git对象，不提前清理。

---

# REF-393B@ — 广播塔楼梯与城都背景配色复核

01_REF-393A_to_REF-393B_INCREMENTAL.patch仅用于用户本次导出的393A工作区。先git apply --check，不重复叠加旧累计包，不清理或提交。实际导出BASE b36277e49a0b651101ba37b0aa67f13b13e9bdb6；本地按原导出和清理包重建，未持有该Git对象/新MAP。

---

# REF-393A@ — 连续开发交付

01_REF-392A_to_REF-393A_INCREMENTAL.patch用于已应用392A的工作区；02_REF-389_RECONSTRUCTED_to_REF-393A_FULL.patch用于正式389工作区（包含390A–393A）。两份互斥，先git apply --check。逐批应用验收，不提前清理。最新手机端HEAD及MAP未取得，用户自行编译和验收。详见docs/REF393A_UNDERGROUND.md。

---

# REF-392A@ — 连续开发交付

390A/391A/392A共同验收，不提前清理。01_REF-391A_to_REF-392A_INCREMENTAL.patch用于已应用391A的工作区；02_REF-389_RECONSTRUCTED_to_REF-392A_FULL.patch用于正式389工作区（包含390A+391A+392A）。两份互斥，先git apply --check。未取得手机端最新HEAD/MAP，用户自行编译和验收。详见docs/REF392A_RADIO.md。

---

# REF-391A@ — 连续开发交付

390A与391A共同验收，不提前清理。01_REF-390A_to_REF-391A_INCREMENTAL.patch用于已应用390A的工作区；02_REF-389_RECONSTRUCTED_to_REF-391A_FULL.patch用于重建正式389的工作区（包含390A+391A）。二选一，先git apply --check。未取得手机端最新HEAD及MAP；不冒用重建仓库提交号，用户自行编译和验收。详见docs/REF391A_ROCKET.md。

---

# CLEAN REF-389@ — 浅葱灯塔六层正式收口

用户确认已提交REF-388；使用原388A导出及388清理增量重建正式388源码，未获得实际新HEAD哈希/MAP或389A手机端导出。清理前置为已交付389A源码，用户反馈没问题。模式A双提交。先核对实际HEAD、工作区及 `git apply --check`，保护本地额外差异。

- `01_REF-389A_to_CLEAN_REF-389_INCREMENTAL.patch`：389A→完整389。
- `03_REF-388_RECONSTRUCTED_to_CLEAN_REF-389_FULL.patch`：重建388源码→完整389。01/03互斥；03未核实手机端实际HEAD，使用前须确认基线一致。
- `02_CLEAN_REF-389_TOOL_REVERSE.patch`：完整389→仅功能；第一笔功能提交后 `git apply -R 02_CLEAN_REF-389_TOOL_REVERSE.patch` 恢复离线工具及维护文档，再提交第二笔。
- 用户自行构建、核对新MAP（ROM0≥64B）及Commit/Push；不将旧MAP当作389链接证据。

详见 [正式收口记录](docs/CLEAN_REF389_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

---

# CLEAN REF-388@ — 铃铛塔12图正式收口

正式基线 REF-387，HEAD `20cb6c32d1018c39e718ad108dd5c81a19cf4e63`，分支 `常规功能备份`；清理前置为用户实际导出的 REF-388A Worktree（121文件累计差异）。正式目标 REF-388@，模式A双提交。

- `01_REF-388A_to_CLEAN_REF-388_INCREMENTAL.patch`：当前388A→完整388；`03_HEAD_20cb6c32_to_CLEAN_REF-388_FULL.patch`：干净387 HEAD→同一完整388。01与03互斥。
- `02_CLEAN_REF-388_TOOL_REVERSE.patch`：完整388→仅功能；按第一份日志提交后，`git apply -R 02_CLEAN_REF-388_TOOL_REVERSE.patch` 恢复工具、离线参考及维护文档，按第二份日志提交。
- 用户自行核对HEAD及工作区、构建/MAP（ROM0≥64B）、必要设备复测和Commit/Push。候选MAP余69B，正式MAP未生成。

详见 [正式收口记录](docs/CLEAN_REF388_FINAL_ACCEPTANCE.md) 与 [长期开发计划](docs/JOHTO_CONTENT_BACKLOG.md)。

以下为历史记录。

---

# CLEAN REF-387@ 正式收口安装入口

正式基线：用户上传干净REF-386.zip，分支 `常规功能备份`，HEAD `e8d320ad656ed2f359dc33b4278a8ccc5363a8a4`，含386 MAP。清理增量使用用户实际选定导出 `REF-387B.patch`（110文件），保留用户本地Route31门分派JP修正。正式目标REF-387@，模式A（3 PATCH + 2 TXT）。

- `01_REF-387B_to_CLEAN_REF-387_INCREMENTAL.patch`：当前387B→完整387；`03_HEAD_e8d320ad_to_CLEAN_REF-387_FULL.patch`：干净386 HEAD→同一完整387。两份互斥，不能叠加。
- `02_CLEAN_REF-387_TOOL_REVERSE.patch`：完整387→仅功能，保留全部运行资源和正式版号；功能Commit后 `git apply -R 02_CLEAN_REF-387_TOOL_REVERSE.patch` 恢复工具，进行第二笔工具Commit。
- 先核对HEAD、`git status --short`及 `git apply --check`；保护选定导出之外的本地差异。用户自行构建、链接、新MAP、设备验收和Commit/Push；新MAP须确认ROM0≥64B。

详见 `docs/CLEAN_REF387_FINAL_ACCEPTANCE.md`。

以下为历史记录。

---

# CLEAN REF-386@ 正式收口安装入口

正式基线：用户已完成385两笔提交，分支 `常规功能备份`，HEAD `15f7a28b5c9952ec859a13b07b260925b770e72a`。以原384及实际385提交对应补丁重建树，使用最新用户选定导出 `REF-385(2).patch`（60文件）作为增量起点。恢复原始用户385F运行内容，不将撤销01恢复的旧维护说明作为现行规范。正式386，模式A。

- `01_REF-385_WORKTREE_to_CLEAN_REF-386_INCREMENTAL.patch`：当前60文件工作区→完整386；`03_HEAD_15f7a28b_to_CLEAN_REF-386_FULL.patch`：干净385 HEAD→同一状态。两者互斥。
- `02_CLEAN_REF-386_TOOL_REVERSE.patch`：完整386→仅洞内功能；应用后第一笔功能Commit，再 `git apply -R 02_CLEAN_REF-386_TOOL_REVERSE.patch` 恢复工具，第二笔工具Commit。均为REF-386@。已提交的385外围不重复提交。
- 核对HEAD、`git status --short`及 `git apply --check`。用户自行构建、链接、新MAP（ROM0≥64B）、设备复测、Commit/Push。选定导出无法证明没有未选中的本地差异。

详见 `docs/CLEAN_REF386_FINAL_ACCEPTANCE.md`。

以下为历史记录。

---

# CLEAN REF-385@ 正式收口安装入口

本次仅完成已经开始的模式A第二笔工具提交，不重做第一笔功能。实际第一笔功能提交 HEAD `fbe6e992e39947d534fa2375c3e4db91f093f07f`，分支 `常规功能备份`，版号保持REF-385@；当前未提交基线为用户选择导出的 `REF-385.patch`。第一阶段仅外围四图；洞内专属原版参考、运行和工具归入后续386两笔提交。

- `01_REF-385_TOOL_SCOPE_INCREMENTAL.patch`：当前130文件工具工作区→仅外围85文件工具工作区。当前用户直接使用01；不重新应用旧清理三件套。
- `02_HEAD_fbe6e992_to_REF-385_TOOL_SCOPE_FULL.patch`：已核实第一笔功能HEAD干净状态→同一外围工具工作区。两份互斥，不能叠加；先确认HEAD、`git status --short`及 `git apply --check`，保护未导出的本地差异。
- 第一笔已提交，仅剩工具和文档，依项目纯工具特殊情况交付2 PATCH + 1 TXT。用户自己提交第二笔，完成后导出新正式385 HEAD，386以该HEAD为新基线。未编译、链接、生成MAP、Commit/Push；本机核对ROM0≥64B。

详见 `docs/CLEAN_REF385_FINAL_ACCEPTANCE.md`。

以下为历史记录。

---

# CLEAN REF-384@ 正式收口安装入口

正式基线为用户上传的干净 REF-383.zip，分支 `常规功能备份`，HEAD `2b4dce31a30ea29b2c96472bd6ca6a6aff3bfbf7`。增量基线由全量与B–H逐次增量两种方式重建并核对192个累计文件字节/权限；未取得手机最新384H工作区导出，不假定无其它本地变更。用户确认一树的关闭出口符合预期并要求正式收口，后续房间未能实机进入。模式A（3 PATCH + 2 TXT），不代编译/链接/生成MAP/Commit/Push。

- `01_REF-384H_to_CLEAN_REF-384_INCREMENTAL.patch`：已应用384H且无冲突的工作区→正式清理。
- `03_HEAD_2b4dce31_to_CLEAN_REF-384_FULL.patch`：干净383 HEAD→同一清理态。01/03互斥，先 `git apply --check`。
- `02_CLEAN_REF-384_TOOL_REVERSE.patch`：清理态→仅功能。应用后按功能日志提交，再 `git apply -R 02_CLEAN_REF-384_TOOL_REVERSE.patch` 恢复离线工具、参考合同和维护文档，按工具日志提交；两笔均保留REF-384@。
- 用户自行核对HEAD、工作区和新ROM/MAP（ROM0≥64B），执行Commit/Push。

详见 `docs/CLEAN_REF384_FINAL_ACCEPTANCE.md`。以下为历史安装入口。

---

# CLEAN REF-383@ 正式收口安装入口

实际用户 REF-383M.patch，分支 `常规功能备份`，正式 HEAD REF-382 `a192fdbd90ef7cd3a68c8672f21783f87a3bea7b`；88 个文件目标 blob 与已交付383M一致。正式目标 REF-383@；模式 A（3 PATCH + 2 TXT），不代编译、链接、Commit/Push。

- `01_REF-383M_to_CLEAN_REF-383_INCREMENTAL.patch`：已应用383M的实际工作区→完整清理。
- `03_HEAD_a192fdbd_to_CLEAN_REF-383_FULL.patch`：干净382 HEAD→同一完整清理。01/03互斥，先 `git apply --check` 再应用其一。
- `02_CLEAN_REF-383_TOOL_REVERSE.patch`：完整清理→仅功能，暂撤离线审计、测试、参考资料与维护文档；按功能日志提交，再 `git apply -R 02_CLEAN_REF-383_TOOL_REVERSE.patch` 恢复工具，按工具日志提交。两笔均保留 REF-383@。
- 用户自行核对 `git rev-parse HEAD`、`git status --short`、新 ROM/MAP、ROM0≥64B 和设备回归。

详见 `docs/CLEAN_REF383_FINAL_ACCEPTANCE.md`。以下为历史安装入口。

---

# CLEAN REF-382@ 正式收口安装入口（单笔提交）

本轮以用户上传的 REF-382A Worktree 为当前状态，正式基线为分支 `常规功能备份`、HEAD `f0e46be893eb3c54dab8ee9dd3809a09dea99418`（REF-381）。用户明确要求将本轮功能、专项测试与配套清理文档合并为一笔提交，因此本轮按单提交例外执行，不制作工具反向隔离补丁。

- `01_REF-382A_to_CLEAN_REF-382_INCREMENTAL.patch`：准确的 REF-382A 当前 Worktree → CLEAN REF-382@。
- `02_HEAD_f0e46be8_to_CLEAN_REF-382_FULL.patch`：已核实 HEAD `f0e46be893eb3c54dab8ee9dd3809a09dea99418` → 同一 CLEAN REF-382@。
- 两份补丁互斥，**只能选择其中一份**；不得叠加。应用前先核对 `git rev-parse HEAD`、`git status --short`，再执行 `git apply --check <patch>`。
- 应用后检查完整 `git diff`，按 ZIP 内 `commit-message.txt` 一次性提交。无需执行工具反向隔离或第二次提交。
- AI 不编译/链接 ROM，不执行 Git Commit/Push。用户需本机生成 REF-382@ 新 ROM/MAP；当前随包 MAP 对应 REF-382A，不能作为正式 REF-382@ 的新鲜构建证据。
- 本轮未应用 REF-382B WRAM 候选补丁；Flash 误判已撤销，WRAM 生命周期疑点仍独立待审。详见 `docs/CLEAN_REF382_FINAL_ACCEPTANCE.md`。

---

## CLEAN REF-381@ — 历史正式收口安装入口

- `01_REF-381G_to_CLEAN_REF-381_INCREMENTAL.patch`：本次上传的381G工作区（含旧白屏补丁）→完整清理状态；不要预先手动反向应用旧补丁。
- `03_HEAD_35096bc5_to_CLEAN_REF-381_FULL.patch`：干净 REF-380 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f` →同一完整清理状态。
- 01/03互斥，先核对HEAD、状态，执行 `git apply --check` 再应用其一。
- `02_CLEAN_REF-381_TOOL_REVERSE.patch`：完整清理状态→仅功能状态。应用02后按功能日志提交；执行 `git apply -R 02_CLEAN_REF-381_TOOL_REVERSE.patch` 恢复工具及文档，再按工具日志提交。两笔均保留REF-381@。
- AI不编译、不Commit/Push。正式构建、MAP及白屏诊断后续由用户提供。详见 docs/CLEAN_REF381_ROUTE26_FINAL_ACCEPTANCE.md。以下均为历史安装入口。

---

## REF-381F@ 开发候选安装入口（当前）

- `01_REF-381E_to_REF-381F_INCREMENTAL.patch`：准确已应用381E且无额外冲突的工作区。
- `02_HEAD_35096bc5_to_REF-381F_FULL.patch`：干净正式380 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，累计381A–F。
- 两份互斥，核对实际HEAD及工作区后先 `git apply --check`；不得叠加或强行覆盖。AI不编译、不Commit/Push。实机以381F版号及新版MAP验收，其他验收要求见 docs/REF381E_ROUTE26_LIVE.md。

---

## REF-381E@ 开发候选安装入口（历史）

- `01_REF-381D_to_REF-381E_INCREMENTAL.patch`：准确已应用381D且无冲突的工作区。
- `02_HEAD_35096bc5_to_REF-381E_FULL.patch`：正式380干净HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，累计381A–E。
- 两份互斥，先核对HEAD、工作区并 `git apply --check`；不叠加、不强制覆盖。未确认用户应用381D。AI不编译、不Commit/Push。用户构建后应提交新版MAP、按照 docs/REF381E_ROUTE26_LIVE.md 实机验收全部功能（包括旧地图与存档）。

---

## REF-381D@ 开发候选安装入口（历史）

- `01_REF-381C_to_REF-381D_INCREMENTAL.patch`：准确已应用381C的工作区。
- `02_HEAD_35096bc5_to_REF-381D_FULL.patch`：正式380干净HEAD，累计381A/B/C/D。
- 两份互斥，先核对HEAD与当前工作区并 `git apply --check`；不叠加，不强制覆盖。未确认用户已应用381C。AI不编译、不Commit/Push。手机最小检查：381D版号、启动/旧存档、27东仍封闭、原有技能和地图正常；新MAP核对ROM0≥64 B、$54/$55。新图未激活。

---

## REF-381C@ 开发候选安装入口（历史）

- `01_REF-381B_to_REF-381C_INCREMENTAL.patch`：准确已应用381B且无冲突的工作区。
- `02_HEAD_35096bc5_to_REF-381C_FULL.patch`：正式380干净 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，累计381A/B/C。
- 二选一，先核对HEAD及工作区、`git apply --check`；不叠加，不强制覆盖。没有用户新工作区，未确认381B安装。AI不编译ROM、不Commit/Push。新策略仍未激活；最小设备检查：REF-381C@、启动/读档、27号道路东仍封闭、旧地图和原有技能正常。用户构建后提供实际MAP核对ROM0≥64 B及$55候选段。

---

## REF-381B@ 开发候选安装入口（历史）

- `01_REF-381A_to_REF-381B_INCREMENTAL.patch`：准确已应用381A且无额外冲突的工作区。
- `02_HEAD_35096bc5_to_REF-381B_FULL.patch`：正式380干净 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，累计381A及381B。
- 两者二选一，先核对 `git rev-parse HEAD`、`git status --short`、`git apply --check`；不叠加、不强制覆盖。不确认用户已应用381A。AI不编译ROM、不Commit/Push。本候选不激活四张地图，最小设备检查：REF-381B@、正常启动/读档、27号道路东仍封闭、原有地图/门房正常；提供真实新MAP核对ROM0≥64 B与$55段。以下为历史步骤。

---

## REF-381A@ 开发候选安装入口（历史）

- `01_REF-380_to_REF-381A_INCREMENTAL.patch`：当前干净380工作区。
- `02_HEAD_35096bc5_to_REF-381A_FULL.patch`：干净正式380 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`。
- 本次两者基线相同，内容相同，只能任选一份。核对 `git rev-parse HEAD`、`git status --short`、`git apply --check` 后应用；勿叠加或强制覆盖。AI未编译ROM、未Commit/Push。用户最小复测为版号、启动/读档、27号道路原有边界及ROM0余量。以下为历史步骤。

---

## CLEAN REF-380@ 正式收口安装入口（当前）

- `01_REF-380G_to_CLEAN_REF-380_INCREMENTAL.patch`：已应用380G且无其他修改的工作区 → 正式380。380G基线由实际380F导出和已交付380G增量重放；若尚在380F，先应用此前380G开发增量，不能直接叠加正式全量。
- `03_HEAD_10c94a0c_to_CLEAN_REF-380_FULL.patch`：干净 REF-379 HEAD `10c94a0ceac865eb4664439f5dc4c1e02fcc9f4a` → 同一正式380完整状态。
- 01与03二选一；先核实 `git rev-parse HEAD`、`git status --short` 和 `git apply --check`，再应用所选补丁。勿使用强制覆盖或擅自重置。
- 应用 `02_CLEAN_REF-380_TOOL_REVERSE.patch`，按功能日志执行第一次 Git Commit；随后 `git apply -R 02_CLEAN_REF-380_TOOL_REVERSE.patch` 恢复工具、审计合同及文档，按工具日志执行第二次 Commit。两笔均保留正式版号380。
- 实际编译、MAP、Commit、Push由用户执行。正式版最小复测见 [docs/CLEAN_REF380_ROUTE27_FINAL_ACCEPTANCE.md](docs/CLEAN_REF380_ROUTE27_FINAL_ACCEPTANCE.md)。以下历史安装步骤不适用于本轮。

---

## CLEAN REF-379@ 正式收口安装入口（当前）

- `01_REF-379C_to_CLEAN_REF-379_INCREMENTAL.patch`：当前已应用 REF-379C 工作区 → 正式完整状态。
- `03_HEAD_e58d714f_to_CLEAN_REF-379_FULL.patch`：干净 REF-378 HEAD `e58d714f0c85872b814d96f0162ba94cef271d48` → 同一完整状态。
- 01/03 二选一，不叠加。先核对 `git rev-parse HEAD`、`git status --short`、`git apply --check`。再应用 `02_CLEAN_REF-379_TOOL_REVERSE.patch`，按功能日志提交第一笔；`git apply -R 02_CLEAN_REF-379_TOOL_REVERSE.patch` 恢复工具和文档后按工具日志提交第二笔。每步检查工作区，不强制覆盖。
- 游戏运行时 ASM、图形、地图及版本号均留在功能提交；离线审计、冻结 JSON 合同及维护文档为第二笔。两笔最终均为 REF-379@。真实提交、编译和 MAP 由用户执行；正式版最低复测为版本显示、启动/读档、新 MAP ROM0 ≥64 B，已验收候选行为不重复开发。

以下为历史安装说明，不适用于本轮。

---

## REF-378@ 正式收口安装入口（当前）

- 当前实际开发状态：REF-378B，97 路径未提交差异；正式 HEAD：`e4e67edc90c27037221afda8a5a26c373a683b59`。
- `01_REF-378B_to_REF-378_INCREMENTAL.patch`：仅在上述实际工作区应用。
- `02_HEAD_e4e67edc_to_REF-378_FULL.patch`：仅在干净的上述 HEAD 应用。
- 两份互斥，不得叠加；不需要反向隔离。先检查 `git rev-parse HEAD`、`git status --short`、`git apply --check`，应用后 `git diff --check`。核对仅有版本定义、离线工具/测试和配套文档差异，按 ZIP 内唯一中文提交日志执行单笔提交。
- 版本去候选字母，用户在完整环境生成正式 REF-378 ROM/MAP，检查 ROM0 ≥64 B；只需确认显示版号及基本启动/读档，既有玩法验收不重做。严格 MAP 指纹仅在真实用户构建后采集。不要伪造版本说明或构建证据。

以下旧版本安装入口仅作历史记录，不适用于本次操作。

## CLEAN REF-376@ 当前安装入口

清理 ZIP 固定包含三份补丁和两份中文提交日志：

- `01_REF-376P_to_CLEAN_REF-376_INCREMENTAL.patch`：仅适用于已经应用 REF-376P 的当前工作区。
- `02_CLEAN_REF-376_TOOL_REVERSE.patch`：在完整 CLEAN 状态上临时撤下工具、测试及维护文档，用于先提交游戏功能。
- `03_GIT_fccc6d63_to_CLEAN_REF-376_FULL.patch`：适用于干净正式 HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`。

**01 与 03 二选一，不能叠加。** 应用所选补丁后，先应用 02 并按第一份中文日志提交游戏；再执行 `git apply -R 02_CLEAN_REF-376_TOOL_REVERSE.patch` 恢复工具/文档，按第二份日志提交工具。AI 不编译 ROM、不执行 Commit/Push。

应用前必须在真实仓库核对 `git rev-parse HEAD`、`git status --short`，运行 `git apply --check` 和 `git diff --check`。ZIP 不含 `.git`，不能替代真实 HEAD 身份检查。完整步骤、Gold 差异、缺失资源及验收边界见 `docs/CLEAN_REF376_FINAL_ACCEPTANCE.md`。

## REF-365A@ 黑暗洞穴开发候选｜基于实际工作区的补丁说明

本开发阶段只交一个 ZIP，内含两份互斥 `.patch`。这里的 01 以用户上传的 `REF-364.patch` **已应用**工作区为起点（此补丁为需求文档修改，不是 REF-365 功能版）；02 以 Git HEAD `9b3609c5345248d09a6849a393019edbf7869a5e` 干净源码为起点。**只能选择一个补丁，不能叠加。**

使用前执行 `git status --short`、`git rev-parse HEAD`、`git apply --check 所选补丁.patch`。如果工作区已有本候选的部分文件或其他未记录修改，必须先核对差异，不强制覆盖。项目要求不允许 AI 自行编译 ROM 或 Commit/Push；用户通过本机 ROM/MAP/设备测试后再正式清理。

本期接通黑暗洞穴 ID190↔ID99、ID99↔Route45，Surf/Flash/Bike/HOP/方向墙及 Dig/离洞绳来源；**Rock Smash 技能与四块碎岩石头全部延期，不实现。** 详见 `docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md`。

---

## REF-5.62.312 / DEV-314｜REF-311 测试合同与纵向门房共享运行逻辑

- 基线：用户上传的 REF-311.zip；仅在该源码副本上增量修改。游戏版本提升为 REF-312，因为本轮改动了运行 ASM。
- 将 ID65 原先按地图复制的五类阈值/落点/边界判断改为 Bank $53 的共享表驱动函数；Mahogany Town 与 ID65 只保留各自坐标/方向/结果行。ID66 仍 inactive，Route43 室外与愤怒之湖仍关闭。
- 统一地图 ID allowlist：所有五个运行 hook 调用同一个 helper；未来兼容门房只需在中央 allowlist 和各配置表增加记录，不复制五套分支。
- 修正 REF-311 新增第39张地图后的历史测试合同、Gold/active-header registry、门房数量/门毯数量、Surf 无水图声明、版本断言与测试夹具。Warp 工具按实际运行表的历史 append 顺序推导，ID65 路由追加在 Ecruteak east gate 后；不重排 ASM 路由表。
- 仅源码/静态回归；AI 不编译/链接 ROM、不 Commit/Push。无 REF-312 新 MAP，ROM0/Bank 余量和设备行为仍待用户本机构建验证。
- 维护说明：`docs/JOHTO_VERTICAL_GATE_RUNTIME_314.md`；未来兼容门房只加配置，不复制阈值 ASM。

## MAP-5.62.268｜城都南线六图批量运行接入（开发候选，待本机验收）

- 基线：用户最新干净 HEAD `b4148ccb783bdf734d621d0b8e8419f24ffe72da`、分支“常规功能备份”、正式版本 `FIX-5.62.267`；一份完整补丁直接覆盖从 `.267` 到 `.268` 的全部新增源码与资源，**不需要先安装曾交付的资源／几何中间包**。
- 新增六张活动地图：`AzaleaTown`（桧皮镇）、`IlexForestAzaleaGate`（南门房）、`IlexForest`（桐树林）、`Route34IlexForestGate`（北门房）、`Route34`（34号道路）、`GoldenrodCity`（满金市）。活动地图 15→21；与既有33号道路组成连续南线。按 Gold/成熟 NPC 分支核对图块源、区块、碰撞、地图接缝、15 条六图内部 Warp、来源方向、音乐、地点名称及骑车许可；原有北洞口及关都不变。
- 场地技能：新增三张图共342格 Surf 水域（桐树林32、34号路226、满金市84），加桐树林1棵 Cut 树及桐树林/桧皮镇的精确方向跳崖规则。城都21张活动地图合计水格1098、Cut树8、跳崖碰撞格116；一切以 Gold 静态参考审计为准，不代替 ROM 实测。
- 资源：仅跟踪 PNG 图形源以及 Gold `.blk`、`.bst`、碰撞/角色数据；`.2bpp` 由 Makefile 的 PNG 转换规则在本机构建时生成，**禁止放进 Git 补丁**。保留用户已编译修改过的 `jp`，不做 `jp→jr` 回退；TEST 版本 `TEST-231` 不变。
- 边界：通往仍未接入的建筑／房间、联合洞窟地下层、Route32/33 直连及剧情 NPC/遭遇仍封闭；本轮不擅自把全部 Gold Warp 开放，也不新增存档字段。
- 验证：含 Gold 来源的完整 Python 测试267项中266通过、1项因用户侧新 MAP 不在本 ZIP 而跳过、0失败；城都迁移237/237、Warp到达18/18、ASM标签2081文件、三张表长及南线空间 Surf／资源审计通过。**未运行 RGBDS 编译、链接、ROM、手机测试，不把开发候选写成实机验收通过。** 只有用户本机成功编译并跑通整条路线之后，才制作正式清理三件套／中文提交日志。
- 开发交付：单 ZIP 中仅两份互斥 `.patch`（`.267→.268` 增量、同一已确认干净 HEAD→`.268` 全量）。两份从同一干净基线生成，不能叠加。用户本地如已装旧 `.268` 中间包，必须先还原到 `.267`，不要直接叠加完整补丁。

# Instructions

These instructions explain how to set up the tools required to build **Pokémon Red++ v3**, including [**rgbds**](https://github.com/gbdev/rgbds), which assembles the source files into a ROM.

This repository expects **RGBDS 0.5.2** (also recorded in `.rgbds-version`). The Makefile uses RGBDS from your `PATH` by default, or a separate local installation when `RGBDS=...` is provided.

If you run into trouble, ask for help on IRC or Discord (see [README.md](README.md)).


## Windows 10

Download and install [**Windows Subsystem for Linux**](https://docs.microsoft.com/en-us/windows/wsl/install-win10). Then open the **WSL terminal**.

Update WSL's software before continuing. If you chose Debian, Ubuntu, or another distribution that uses `apt-get`, then enter this command:

```bash
apt-get update && apt-get upgrade
```

WSL has its own file system that's not accessible from Windows, but Windows files *are* accessible from WSL. So you're going to want to install pokered within Windows. You'll have to change the **current working directory** every time you open WSL.

For example, if you want to store pokered in **C:\Users\\*\<user>*\Desktop**, enter this command:

```bash
cd /mnt/c/Users/<user>/Desktop
```

(The Windows `C:\` drive is called `/mnt/c/` in WSL. Replace *\<user>* in the example path with your username.)

If this works, then follow [the instructions for **Linux**](#linux) below for whatever distribution you installed for WSL.

Otherwise, continue reading below for [the older Windows instructions](#windows).


## Windows

Download [**Cygwin**](http://cygwin.com/install.html): **setup-x86_64.exe** for 64-bit Windows, **setup-x86.exe** for 32-bit.

Run setup and leave the default settings. At the "**Select Packages**" step, choose to install the following, all of which are in the "**Devel**" category:

- `make`
- `git`
- `gcc-core`

Double click on the text that says "**Skip**" next to each package to select the most recent version to install.

Then follow the [**rgbds** install instructions](https://rgbds.gbdev.io/install/windows) for Windows with Cygwin to install **rgbds 0.5.2**.

**Note:** If you already have an older rgbds, you will need to update to 0.5.2. Ignore this if you have never installed rgbds before. If a version newer than 0.5.2 does not work, try downloading 0.5.2.

Now open the **Cygwin terminal** and enter the following commands.

Cygwin has its own file system that's within Windows, at **C:\cygwin64\home\\*\<user>***. If you don't want to store pokered there, you'll have to change the **current working directory** every time you open Cygwin.

For example, if you want to store pokered in **C:\Users\\*\<user>*\Desktop**:

```bash
cd /cygdrive/c/Users/<user>/Desktop
```

(The Windows `C:\` drive is called `/cygdrive/c/` in Cygwin. Replace *\<user>* in the example path with your username.)

Now you're ready to [build **pokered**](#build-pokered).


## macOS

Install [**Homebrew**](https://brew.sh/). Follow the official instructions.

Open **Terminal** and prepare to enter commands.

Then follow the [**rgbds** instructions](https://rgbds.gbdev.io/install/macos) for macOS to install **rgbds 0.5.2**.

Now you're ready to [build **pokered**](#build-pokered).


## Linux

Open **Terminal** and enter the following commands, depending on which distro you're using.

### Debian or Ubuntu

To install the software required for **pokered**:

```bash
sudo apt-get install make gcc git
```

Then follow the [**rgbds** instructions](https://rgbds.gbdev.io/install/source) to build **rgbds 0.5.2** from source.

### OpenSUSE

To install the software required for **pokered**:

```bash
sudo zypper install make gcc git
```

Then follow the [**rgbds** instructions](https://rgbds.gbdev.io/install/source) to build **rgbds 0.5.2** from source.

### Arch Linux

To install the software required for **pokered**:

```bash
sudo pacman -S make gcc git
```

Then follow the [**rgbds** instructions](https://rgbds.gbdev.io/install/arch) for Arch Linux to install **rgbds 0.5.2**.

If you want to compile and install **rgbds** yourself instead, then follow the [**rgbds** instructions](https://rgbds.gbdev.io/install/source) to build **rgbds 0.5.2** from source.

### Termux

To install the software required for **pokered**:

```bash
sudo apt install make clang git sed
```

To install **rgbds**:

```bash
sudo apt install rgbds
```

If you want to compile and install **rgbds** yourself instead, then follow the [**rgbds** instructions](https://rgbds.gbdev.io/install/source) to build **rgbds 0.5.2** from source.

### Other distros

If your distro is not listed here, try to find the required software in its repositories:

- `make`
- `gcc` (or `clang`)
- `git`
- `rgbds`

If `rgbds` is not available, you'll need to follow the [**rgbds** instructions](https://rgbds.gbdev.io/install/source) to build **rgbds 0.5.2** from source.

Now you're ready to the rom(s).


## Build Red++ v3

To download the source files:

```bash
git clone https://github.com/JustRegularLuna/rpp-backup
cd rpp-backup
```

To build **patches/rppred.gbc** and **patches/rppblue.gbc**:

```bash
make
```

`make` uses `rgbasm`, `rgblink`, `rgbfix`, and `rgbgfx` from your `PATH` unless you set `RGBDS`. The small helper programs in `tools/` are compiled locally using your system C compiler. You can override it when needed, for example with `make CC=gcc` or `make CC=clang`.

### Build with a local rgbds version

If you have different projects that require different versions of `rgbds`, it might not be convenient to install RGBDS 0.5.2 globally. Instead, keep RGBDS 0.5.2 in a separate directory, for example `rgbds-0.5.2/`, and specify that directory when you run `make`:

```bash
make RGBDS=rgbds-0.5.2/
```

All four RGBDS programs used by the build (`rgbasm`, `rgblink`, `rgbfix`, and `rgbgfx`) will then come from that directory, so they cannot accidentally mix with another RGBDS version installed in `PATH`.

A directory named `rgbds/` at the repository root is ignored by Git, so it can also be used for a private local installation:

```bash
make RGBDS=rgbds/
```

Do not copy `make`, `gcc`, or other system build tools into `rgbds/`; install those through your operating system or build environment instead.
