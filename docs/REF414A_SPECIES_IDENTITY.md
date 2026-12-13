# REF-414A@ — 9位物种身份底层候选（未开放新增物种）

## 1. 基线与目标

- 分支：常规功能备份；用户确认工作区干净。实际导出基线：正式 REF-413@，HEAD `847fefdc5f547a647fbffcfc8e020fe13b9dbf43`（`REF-413.zip` 内源码及导出信息）。本轮增量和全量基线相同。
- 对照用户提供的 `polishedcrystal-master.zip`：`constants/pokemon_data_constants.asm` 的 `EXTSPECIES_MASK = %00100000`、`FORM_MASK = %00011111` 说明扩展物种位与形态位分离；`constants/pokemon_constants.asm` 的 `NUM_SPECIES = $123`、`NUM_POKEMON = $121`。RPP 不照搬 Crystal 的 Personality/存档结构。
- 对照 `pokecrystal-master.zip` 的前251个物种常量，统一 `FARFETCH_D`/`FARFETCHD`、`MR__MIME`/`MR_MIME` 等命名差异（以原名对应物种，不改RPP常量），现有208只中的城都35只，仍缺65只。目标保留现有208只并补齐65只至273只，不删除煤炭龟、水都或其他物种，不合并不同进化阶段/分支，不重排现有编号，不改变地区形态。

## 2. 本轮实际代码

- 新建 `engine/species_identity_414a.asm`，固定放在 REF-413 Red MAP 空闲的 ROMX `$70`（新MAP尚未生成）。纯寄存器编解码：`DecodeCandidateSpeciesIdentity414A`、`EncodeCandidateSpeciesIdentity414A`、`ResolveRegisteredSpeciesIdentity414A`。无运行消费者、无数据写入；注册门仅接受1～208，未注册值和第9位为1的值返回无效，不允许低8位别名误入旧数据表。
- 编码候选采用普通低字节 `$01..$f9`，两个页分别 `$001..$0f9` / `$101..$1f9`。两个页的低字节 `$00`、`$fa..$ff` 均保留，保护当前训练家、列表结束及特殊身份协议。理论498个编码，当前208个已注册；剩余290个只是编码候选，非实际可用宝可梦。后续若依次使用低页41个空位再使用高页24个，可容纳目标273只；本轮不分配这些ID。
- 研究使用已有 Party/Box 的扩展招式 sidecar 字节：低4位保持招式，bit4 为候选物种第9位，bit5～7 保留。`wExtendedBattleMoveFlags` 不属于此编码；其高半字节已经是敌方四个招式标志，禁止借用。
- `extended_party_flags.asm`、`extended_pc_flags.asm` 中旧持久化验证/写入的 `$f0` / `$0f` 改为同值符号。仍拒绝所有高位并保存低4位，既有存档字节行为不变；**不启用 bit4 的持久化**。现有移除招式的候选辅助例程掩码改为保留bit4，但原合法输入0..15结果不变。扫描未见该例程当前调用点，不宣称修复了实机招式删除。
- 直接同BANK CALL ABI（非 `callba`）：后者会覆盖HL，且BANK trampoline可能破坏A/flags；后续须为跨BANK调用另设适配器。
- 保留现有208个物种/图鉴编号顺序、FORM 0～6、CatchRate标记 `$f9..$fe`。`wram.asm`、`sram.asm`、实际种族值、图鉴位表、进化、训练家、野生、地图与资源均不改。版本 `REF-413@` → `REF-414A@` 多1字节ROM0；旧MAP余70B，静态预算69B，仍须本机核对≥64B。新ROMX codec 设256B汇编上限，非实测字节数。

## 3. 必须先解决的实际阻断项

- sidecar 不是每个宝可梦数据结构的内置字段：队伍6槽、当前PC20槽、12个存储盒子各20槽已有独立记录。育成屋、名人堂、战斗临时对象和通信等还需要明确持久/瞬时身份来源。不能仅修改两个校验掩码就开放高位。
- `LoadExtendedPartyFlagsFromSRAM` 及盒子校验在缺失/坏记录时回零。这适合旧招式扩展机制，但对于未来高位物种会导致低字节别名；必须设计新格式签名、校验及失效处理，在允许任何高位物种存档之前验证旧档读取、新档损坏处理、拒绝旧版覆盖新档的实际边界。不保证旧版 ROM 能正确读取未来新档。
- `wExtendedBattleMoveFlags` 高低两个半字节均有用途；独立规划战斗双方身份、Transform及复制路径。禁止随意借用常驻WRAM（Red MAP中WRAM0无余量、WRAMX bank1仅1B）。先审查可安全复用的生命周期或新增BANK工作区以及保存边界。
- 当前 `NUM_POKEMON=208`，Seen/Owned各26B。若后续以273个稠密图鉴序号登记，各35B，净增18B；不能直接扩大并移动旧存档字段。原始9位ID与独立图鉴序号须明确映射。
- 选择性符号扫描（非完整调用图）发现79份ASM文件、329处涉及 `wPartySpecies/wBoxSpecies/wCurSpecies/wEnemyMonSpecies/wBattleMonSpecies/wPokedexNum/wcf91/wPartyMon[1-6]Species` 的引用。真实消费者还包括间接指针、查表、宏、脚本、旧版/通信协议、捕捉/进化/育成屋等，不以此作为全覆盖证明。

## 4. 实际验证（离线）

- `python tools/ref414_species_identity_audit.py`：263,552组源码指令语义/掩码模型通过（候选解码65,536；已注册门65,536；候选编码132,352；删除招式掩码128）。包含所有256种低字节×256种sidecar、全部512种9位值×256种sidecar及5个超范围16位值。寄存器保持、非法输入不别名、现有208个常量顺序哈希、形态标记、活跃持久化掩码和无外部调用约束均检查。非RGBDS、非CPU/ROM实机模拟。
- `python -m pytest -q tools/tests/test_ref414_species_identity.py`：4通过，包含高位丢失错误注入检查及非法身份、编码保留招式位用例。
- 另运行 `tools/tests/test_asm_symbol_preflight_242.py`：7通过、1失败。失败是历史用例固定要求旧行号2079，而当前源正确报告5213；同样用例在原始REF-413也失败。未改旧地图或该测试，不掩盖失败。全ASM语法预检用例通过，但非汇编器。
- 项目明确禁止AI自行编译/链接ROM，且导出缺少pic PNG，故未运行RGBDS或实机，不声称新MAP成功。未对用户仓库执行Git Commit/Push。

## 5. 下一轮开发门槛

本轮只交付真实的隔离底层和防回归检查，不宣布扩容完成。后续优先以队伍/PC/存档的完整身份协议、失败关闭路径与持久化为一批，再接图鉴/种族值/图片/名称/叫声、进化/战斗/野生/训练家。全部关键消费者接通后才引入一个高页真实物种，检查与同低字节旧物种同时存在时的捕捉、排序、进化、战斗、PC、保存和读档；之后再补齐65只城都。避免为测试制造可保存的临时伪物种或提前修改现有208只的编号。

用户最小验收：应用一个开发补丁，按原流程构建Red/Blue/TEST及MAP，检查版本与ROM0/BANK `$70`；用现有档确认队伍及PC中的原有物种/地区形态、扩展招式、保存与读取正常即可。本轮不需要回归全部城都地图，也没有新物种实机入口。
