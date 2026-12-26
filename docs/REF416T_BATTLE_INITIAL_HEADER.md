# REF-416T@ — 首次敌方及队伍成长头部分流

## 基线和范围

分支：常规功能备份；正式 HEAD `b64d06a3430954a5e247f47c44dc778a87673ff1`（REF-415）。本次用户明确确认已应用416S。使用上轮从完整416R源码及补丁重建、双基线往返验证的416S树继续；未拿到本机最新S工作区导出或S MAP，假设没有其它本机改动。旧416R普通Red和TEST Red MAP作预算基线，用户已明确蓝版按红版估算、不需全图或蓝版MAP。沿用两份互斥补丁开发交付，不进行正式清理。

## 实现

- `engine/species_battle_identity.asm`：`LoadSelectedPartySpeciesHeader414O` 和 `CalcSelectedPartyLevel414O` 合用 `PrepareSelectedPartyBattleHeader416T`。从实际选中队伍槽位读取并经过原存储门禁，再按完整身份分流；普通208只继续原区域形态头部及原成长计算，原生走416S共享跨BANK适配器，旧三样本仍保留原资料。候选须经过存储门禁（完整名单/记录一致性）及头部正式注册门禁。两处入口仍保存调用者DE；跨BANK回来显式重建Z/NZ，不用A值判断资料路径；拒绝不调用旧头部或等级计算。
- `engine/species_wild_enemy.asm`：`LoadInitialEnemyHeader415F` 首次原生敌方头部改用同一适配器；保留前置 `ValidateHighWildTarget415F` 的实际遭遇场景、注册及旧样本头部预检（新目录不能解除样本限制），失败继续原abort标志。原首次敌方招式/PP/图片路径、旧普通/训练师路径和空 `HighWildSlots415F` 未改。
- `engine/species_party_summary.asm`：`LoadBattleExperienceHeader415A` 原始高页分支通过实际战斗队伍槽位（非菜单、非变身活跃身份）验证，再使用统一适配器；保持原高页判定、区域形态路径以及普通EXP条行为。
- 当前不开放任何新正式身份；非高页原始战斗EXP条、Summary和PC等消费者未改。部分既有实际升级/类型调用点尚未处理头部失败CY，后续正式开启前须补齐；此轮只是安全资料接线，未声称损坏实机存档时整个升级流程已经闭环。首次遭遇仍限旧样本预检且无活动配置，不能称新增65只可遇可玩。
- 未修改图片、音频、文本资料、地图、WRAM/SRAM字段或注册/存储代码。无新增ROM0字节，版本号等长S→T；稳定ASM文件名保持不变。

## 空间预算

项目现有保守指令估算：相对416S，$70的三个变更模块大小（B）分别为408→407、352→355、124→129，合计+7。相对416R累计$70 +13B、$76 +7B、$77 +63B。以416R实际普通/TEST Red MAP估计剩余（B）：

| BANK | 416R 普通/TEST | 416T 预计普通/TEST |
| --- | --- | --- |
| $00 | 76/76 | 76/76 |
| $70 | 912/144 | 899/131 |
| $76 | 829/305 | 822/298 |
| $77 | 16127/15974 | 16064/15911 |

保留原静态128B门槛，并增加以416R真实TEST余量及三个模块累计差值校验的源码测试。$70余量很紧，后续优先迁入其他BANK。以上不是416T真实MAP，蓝版只估算，必须用户实际重新链接确认。

## 回归及验收

- 选中队伍两入口：65个候选×4种独立模拟门禁组合×6槽×2入口，共3120组正/负授权；每组附一条名单/原生记录不一致拒绝检查（再3120组），验证调用者DE、CY、28B头部完整写入、旧3样本原资料保持、无错误等级计算；另测全部208只普通身份的两个旧分支（416组）、invalid slot/identity/sidecar 与候选坏头。
- 原始高页EXP条：24个高页身份×4种独立模拟门禁组合×2活跃页状态=192组；实际槽位独立于菜单和变身，候选门禁不交叉绕过。
- 首次原生敌方：22个其他高页候选即便模拟注册开启、有目录仍不能通过原样本预检。保留416S的780组活动战斗刷新及坏指针、门禁绕过注入用例。
- 模拟器是源码指令模型，含BANK切换寄存器覆盖，不是链接ROM或全战斗模拟。所有未来授权仅在模型中临时替换，不进入实际游戏。
- 用户应用416S→416T增量（或干净正式415→416T累计二选一）；本机重建普通Red及TEST Red，确认旧普通/地区形态战斗、击败后EXP条及升级、切换与变身；TEST预览抽查旧样本和候选。无需所有地图或蓝版MAP。若后续改动涉及$70，先取得实际416T两份红版MAP。

## 真实执行的离线检查

- `python -m pytest -q tools/tests/test_ref414*.py tools/tests/test_ref415*.py tools/tests/test_ref416*.py tools/tests/test_ref364_pokedex_habitat_buffer.py`：295项全部通过，96.39秒。初轮局部测到旧$70静态预算门槛不满足，去除已由存储门禁保证的重复零身份检查并缩短返回标志重建后，最终保留原门槛且新增累计预算检查通过。局部试跑不重复计数。
- `python tools/ref414_species_identity_audit.py` 263552、`python tools/ref414_species_metadata_audit.py` 201204、`python tools/ref414_species_native_audit.py` 8072、`python tools/ref414_species_storage_audit.py` 8519：全通过，合计481347个源模型案例。
- `python tools/asm_symbol_preflight.py`：2375份ASM静态检查通过。未执行RGBDS汇编、链接、生成MAP、Commit或Push；未执行全地图或本机游戏验收。
