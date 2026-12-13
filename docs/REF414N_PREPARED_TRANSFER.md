# REF-414N-001 — 高页身份转移适配器（局部开发候选）

## 基线与本轮限制
- 本轮可访问上次 `REF-414M_HIGH_SNAPSHOT.zip` 中两份补丁及五份维护文档，但完整 `REF-414L(1).zip` 在当前环境没有可下载 backing file。不能重新构建整棵源码，也不能验证完整工作区的调用链。本轮仅从413→414M累计补丁恢复完整新增模块及审计工具，并以对应Git blob校验五份现有文档。不是新的正式Git提交。
- 为降低风险，不修改原有 AddPartyMon、MoveMon、PC、战斗和存档调用入口，不开启高页可玩登记。游戏版本字符串保留 REF-414M@；本包标记为 REF-414N-001 局部开发候选。现有208物种及地区形态的代码不变。未改变 WRAM/SRAM 布局。

## BANK $70 同银行接口
新增代码位于已被 main.asm 纳入 BANK $70 的 `engine/species_high_snapshot_414m.asm`，放在旧 `SpeciesHighSnapshotEnd414M` 断言之后，另设 `$180` 字节大小断言。这样无需修改未能完整恢复的 main.asm。全部入口为同银行直接 CALL ABI；不能将 HL/A/C 参数直接交给会覆盖它们的 callba 跳板。

| 入口 | 输入 | 输出 / 行为 |
|---|---|---|
| LocatePreparedRosterSlot414N | A=0基槽位，B=0队伍/1箱，DE=原生count/list/struct基址，HL=sidecar数组 | 检查容量、活动槽、名单$ff终止符、选中名单与原生struct的低字节；A=低字节、HL=sidecar槽地址；不写内存。该定位器本身不验证物种登记。 |
| ReadPreparedRosterSpecies414N | 同上 | HL=完整身份，C=五位sidecar；经过414M存储登记门，不回落为低字节。 |
| WritePreparedPartySpecies414N / WritePreparedBoxSpecies414N | A=目标槽，B=已验证来源的低字节，C=来源完整sidecar，DE=已准备的目标原生块，HL=目标sidecar数组 | 核对目标原生低字节与来源一致，检查完整登记身份；成功仅写一个sidecar字节，返回HL=该地址，CY清。失败不写内存。 |
| ReadPreparedDayCareSpecies414N | DE=Lady packed occupancy起点 | 检查Lady占用并解包，返回HL=完整身份、C=完整sidecar；不写内存。 |
| WritePreparedDayCareSpecies414N | DE=已准备的Lady原生块，B=来源低字节，C=完整sidecar | 检查占用、native低字节与身份；保留bit0..2，替换bit3高页及bit4..7招式；成功只写packed byte，HL=完整身份。 |
| ReplacePreparedSpeciesMoveMask414N | A=新四位招式掩码，B=低字节，C=旧完整sidecar | 校验旧身份及新掩码；成功HL=完整身份、C=保留物种位的新版sidecar；无内存写入。 |

- 所有错误返回CY=1且HL=0；读取接口额外C=0，招式掩码替换失败保留输入C。其余未明确约定的寄存器可被破坏。
- 支持原1..208以及已导入的$101/$102。拒绝高页未登记样本、保留位及非法低字节。低页$001与高页$101同低字节也保留来源bit4，不通过目标旧sidecar推断身份。
- 输入必须为调用者提供的可读/可写、范围充足、互不重叠的缓冲区；调用者负责选定RAM bank且调用期间不变化。定位器仅核对选中槽，并不校验整箱其余成员或存档CRC。不能用它替代414M高页快照完整验证。
- 写入器只针对已复制并验证的目标临时原生数据与sidecar。必须先校验来源及目标容量、完成目标原生复制、执行完整身份写入与整体一致性检查，成功后才可移除来源。该接口不搬移原生struct、姓名、OT、PP，不调整名单或count，不做SRAM提交、回滚或旧格式迁移。不能直接对旧入口的正式队伍或SRAM使用，尤其不能调用旧 Ensure/FinalizeExtendedCurrentBoxFlags 掩掉bit4。
- 未来战斗调用者必须持有完整身份；高页时使用414L原生头部接口，不能将$101传给旧 GetMonHeader 的8位索引。当前尚未接入战斗。

## 验证与后续
- `python -m pytest -q tools/tests/test_ref414_prepared_transfer.py`：5项通过（本轮在恢复的模块与基于414M补丁确认的常量夹具上执行）。使用已有CPU.run源码指令解释器；不是RGBDS或真实MBC仿真。
- 测试覆盖队伍6槽与箱20槽双向转移、同低字节不同高位、边界计数和名单/struct/来源错配、全256种sidecar值、育成屋保留占用位，以及招式掩码更新不擦除高位。以实际写入轨迹确认失败无写入，成功仅写预期字节。
- 没有完整工程，因此无法复跑此前62项全回归、2342份全工程静态预检或链接检查。无新MAP，不执行ROM编译、Git Commit/Push。不能将本轮视作完整的高页队伍/PC运行实现。
- 下轮需要完整的414M工作区（或完整414L源码+已交付414M增量）。先应用本候选增量并核对，然后审计真正的 AddPartyMon / MoveMon / ExtendedPC / RemovePokemon 与战斗身份消费者，接入正式运行链，补齐原生复制失败回滚、完整存档事务和正式Dex，再开启高页可玩。
