# REF-414M — 高页身份强制快照与旧读档/换箱保护（未开放高页可玩）

## 基线与边界
- 用户新导出 `REF-414L(1).zip` 是实际 Worktree；正式 REF-413 HEAD `847fefdc5f547a647fbffcfc8e020fe13b9dbf43`，分支“常规功能备份”。附带 current_worktree.patch 可反向应用后再正向还原；新增包补齐208个原有 baseStats 子文件及 PNG。未变更任何原有物种编号/地区形态。
- 本批实现高页身份存储协议及真实旧入口保护，不将其误当成完整高页游戏存档功能。旧 `ResolveRegisteredSpeciesIdentity414A`、捕捉、队伍创建、战斗、图鉴登记及旧 sidecar 写入仍仅低页。没有高页正式生产者；正常旧存档不会生成新格式。

## 新接口（BANK $70，同银行直接 CALL）
- `ResolveStorageSpeciesIdentity414M`: A=低字节、C=完整 sidecar；保留 BC/DE，返回 HL=完整身份或 HL=0/CY。只接受已登记低页1..208或原生资料样本 $101/$102；拒绝保留位、空值、未导入编号及低字节别名。该接口不是可玩登记门。
- `BeginHighSpeciesSnapshot414M`: HL=单独4B头，在任何原生/记录写入前设置 pending `$e6,$4d`。`BuildHighSpeciesSnapshot414M`: A=域0..14、HL=44B记录、DE=完整原生块、BC=完整sidecar数组（Lady直接使用原生packed byte）；要求至少一个高页身份，核对count/list/terminator/native structs，Lady同时核对占用及完整packed位。成功返回HL=原记录、DE=绑定CRC；失败CY，不得seal。
- `SealHighSpeciesSnapshot414M`: HL=头、DE=成功构建得到的绑定CRC；仅接受pending，先写CRC低/高字节，最后写完成标记 `$e5`。记录CRC依旧由414B生成，绑定CRC覆盖全部原生队伍404B、完整盒1122B或Lady56B，再覆盖44B记录，原生块包括姓名、OT、招式等。两种CRC均为CRC16/CCITT-FALSE。头和记录可分开，复用现有保留区域，不修改旧布局。
- `ValidateHighSpeciesSnapshot414M`: A=预期域、HL=记录、DE=原生块、BC=头地址；无写入，核对完整身份、原生字节、记录CRC、绑定CRC及完整提交标记。`ReadHighSpeciesSnapshotPairs414M` 使用同一输入，成功返回HL=首个(low,sidecar)对、A=活动数量；失败HL=0/A=0/CY，不返回低字节替身。仅供高页感知的调用者在独立缓冲区恢复，不直接改写真实队伍或PC。
- 所有缓冲区须由调用者提供，互不重叠，且调用期间SRAM银行不变。Begin/Build/Seal为独立原语，调用者负责事务顺序和错误处理；本阶段不声称覆盖整机断电事务。未来正式写入还须设计独立格式识别冗余、回退与回收规则，处理魔数自身损坏及旧版本重新保存。CRC不是认证校验。

## 本次真实运行入口
- `LoadSAV0/1/2` 在旧主校验通过后、复制原生块前检查队伍、当前箱及Lady的高页完成/pending标记；发现标记直接走原损坏存档路径，不进入旧低页身份恢复。旧 `$e4` 快照路径不变。当前阶段不能读取新高页存档进入游戏，这是有意的保护。
- `ChangeBox` 在确认后、首次清空及任何native copy前检查BANK2/3共12个存储盒的头；发现高页完成或pending标记则取消换箱，不清空或搬移箱数据；保留原音频挂起状态，关闭SRAM。普通旧盒仍走既有逻辑。此时高页盒即使不在目标箱也会阻止换箱，属于临时保护策略。
- 只拦截可识别的两字节格式标记。任意破坏魔数、旧ROM忽略扩展数据、随机旧尾部恰好命中魔数等风险尚未解决；没有高页正式写入，不把临时保护宣称为完整损坏恢复方案。

## 空间
- 414L Red MAP：BANK $70 剩10380B，BANK $1C 剩12B，ROM0剩69B。将旧45B `LoadSAV1` 迁入$70，保留原$1C `jpba` 8B跳板；在$1C增加两个9B读档门禁及7B换箱门禁，按指令长度估算净减少12B。新增BANK $70代码设 `$300` 上界断言，未增加WRAM/SRAM、ROM0版号等长。实际新MAP、分支范围和链接仍由用户设备构建确认。

## 验证
- `python -m pytest -q tools/tests/test_ref414_high_snapshot.py`：4项通过，覆盖15域同低字节不同高位、绑定CRC独立Python对照、pending不可读、错误域/损坏原生或记录/CRC、存储身份门、主存档保护、六个同布局stored header位置只读扫描，以及读档/换箱入口顺序与原checksum代码保持一致。
- 新测试执行汇编源指令模型，不模拟MBC银行物理切换或整个SaveSAV/ChangeBox过程；实机未验收。旧测试的调用者白名单仅新增本独立模块，旧 live 登记门保持关闭。
- `python tools/asm_symbol_preflight.py engine/species_high_snapshot_414m.asm engine/save.asm main.asm`：3份静态预检通过；不替代RGBDS构建/链接。
- `python -m pytest -q tools/tests/test_ref414*.py`：最终62项通过（58.53s）；`python tools/asm_symbol_preflight.py`：全工程2342份ASM静态预检通过。原包累计补丁131个非零Git blob索引哈希与重建前/后对应内容均一致。
- 后续：将完整身份接入高页感知队伍/PC转移、战斗、正式Dex、捕捉和进化，再建立正式存档写入/读出事务及旧存档兼容策略。当前原208只可玩目标未变，高页新可玩数仍0。
