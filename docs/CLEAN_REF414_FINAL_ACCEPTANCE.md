# CLEAN REF-414@ — 9位物种扩容基础阶段正式收口记录

## 1. 基线、交付边界与用户确认

- 分支 `常规功能备份`；最近已确认正式版本 REF-413，HEAD `847fefdc5f547a647fbffcfc8e020fe13b9dbf43`，来自用户实际导出记录，ZIP 不含 `.git`。不能将当前版号误认成新提交。
- 输入为用户上传完整 `REF-414S.zip`；ZIP 无损，208份原 baseStats、全树1275张PNG，随包Red MAP 与414S对应。当前补丁130个路径的目标与反向重建基线的原始 Git Blob SHA-1 全部匹配；两笔历史提交中214个最终目标Blob也与重建413一致。ZIP权限按原patch Git模式恢复核对。
- 用户明确要求当前阶段清理三件套，选择阶段性收口为 `REF-414@`；用户此前截图确认414S正式图鉴可显示电击怪239、鸭嘴宝宝240、大奶罐241、幸福蛋242、洛奇亚249、凤王250、乌鸦头头252。不能由该截图推定全图鉴、存档和其他系统均通过实机。
- 仅整理版本及阶段维护文档，不改变414S实际运行行为。版号的Canonical注释原为414N而实际DB为414S，统一为414并移除字母后缀；版号少1字节。其余运行源码及PNG逐字节保持；不新增运行功能、不移除还用于后续验证的TEST预览，不再扩充临时界面。

## 2. 本阶段正式保留的功能

- 9位物种身份与地区形态、扩展招式标记分离；原208种的内部身份不变。未注册高页不能落回低页别名。候选记录、身份索引和原生资料访问边界保留。
- 队伍、PC、育成屋完整身份同步与扩展存储记录、校验和、旧读档/换箱门禁；低页路径维持原生记录，转移失败不删除来源，育成屋成功后才更新占用或扣钱。新增候选高页原语不等于完成正式存档事务。
- 布鲁 `$101`、布鲁皇 `$102` 的原生资料、图形、异色、叫声、等级招式、经验能力构造，实际战斗身份/资料/色板/升级调用接线及真实队伍追加原语。高页可玩门禁仍关闭，不冒充完整战斗、入队或捕捉。
- 全国图鉴显示映射：官方001–251固定，额外22只为项目252–273，完整映射覆盖273个规划身份但未注册者不显示。现有208只按全国号排序，详情、叫声、Area及已见登记仍使用内部身份；地区形态不单独占物种编号，不改旧存档索引。冻结图鉴界面和原有交互，后续只改扩容必需兼容。
- TEST限定预览保留用于后续验证，不进入普通ROM；暂停地图图块动画以避免花朵$03、水流$14等覆盖图片显存，退出恢复状态；不再增加预览页面或美化。用户确认基础数据显示，后续完整功能需实测。

## 3. 静态检查、实际命令与负向验证

本轮使用现有工具，未另写重复的功能审计器，未编译/链接ROM。以下测试均为源指令模型或静态检查：

- `python tools/asm_symbol_preflight.py`：2350份ASM通过，支持的ROMX分派相对跳转跨度通过。
- `python tools/ref414_species_identity_audit.py`：263552个源模型案例通过（含编解码、门禁和槽位删除）。
- `python tools/ref414_species_storage_audit.py`：8519个源模型案例通过（CRC、记录合法性、名单匹配、槽位读取、移除同步）。
- `python tools/ref414_species_metadata_audit.py`：201204个源模型案例通过；100个城都规划身份检查。
- `python tools/ref414_species_native_audit.py`：8072个源模型案例通过；包括原生结构/记录匹配和实际队伍槽位模型。
- `python tools/johto_rom0_space_preflight.py --root .`：PASS_STATIC_ONLY；报告旧MAP仅余56B，低于64B维护目标，缺当前版本MAP说明和owner-build fingerprint，不能认证实际链接。
- `python tools/validate_current_project.py --diagnose --skip-pytest --timeout-seconds 12`：真实全工程维护入口已启动，但缺Gold原始参考根（Park检查报错），八个地图检查达到12秒时限。为本次仅物种收口避免重复等待，主动结束此全工程诊断；已报告25 PASS、9 FAIL/超时，余43项未确认。不得写成总审计通过；本次不改任何地图、Warp或相关检查器，不掩盖既存边界。
- 版本合同：使用已有 `tools.rpp_version.canonical_matches` 及 `active_label(...,require_structure=True)` 检查最终DB和注释；将DB单独变回414S的负向样本必须被拒绝，已通过。旧Canonical注释与实际DB不一致时，维护入口会拒绝版本。
- 414系列的原有专项用例包含负向身份高位擦除、无效sidecar、损坏记录、原生结构错配等；历史AREA专项含重复遇敌、容量溢出与两种遭遇分支。旧单字节索引/仅CRC检查不能拦截同低字节跨页身份和结构错配，现有414专项明确断言身份、记录/名单/结构一致性及拒绝别名；此轮没有为了清理而改变这些工具或测试。
- 定向 pytest 命令：`python -m pytest -q --tb=short tools/tests/test_ref414*.py tools/tests/test_ref364_pokedex_habitat_buffer.py`。实际结果115 passed（414系列106项、历史AREA专项9项）；耗时263.77秒，无失败或跳过。历史记录中的106项通过不作为本轮结果替代。

## 4. ROM空间、未验边界与后续

- 输入414S真实Red MAP：ROM0余56B、$10余2B、$1C余0B、$70余6180B；正式版只缩短1字节，不推断新链接布局，不降低64B政策。用户本机清理生成缓存并构建Red/Blue及必要TEST，取得匹配REF-414的MAP后再确认。若BANK0未达64B维护目标，需要后续单独腾挪，而不是把旧MAP当验收通过。
- 本阶段原208只仍是正式可玩范围；高页真实入队、敌方生产者、捕捉、完整战斗消费者、PC、正式存读档、Owned、正式图鉴浏览、进化、育成屋和通信尚未闭环。测试显示不等于可玩。剩余65只中两只仅是资料样本，另63只未导入。
- 最小实机回归：正常图鉴详情/Cry/Area/地区形态、首次捕捉、翻页退出光标、原低页战斗/PC/育成屋及旧档；正常地图与TEST退出状态。不要以旧录像外推。后续以完成两只高页正式可玩闭环为验收目标，再批量导入至273。所有未来地图继续沿用原有地图、连接、Warp、屏幕可见范围及真实入口审计，不改变R2地图冻结边界。
- 以后无完整可读取当前源码ZIP、资源、当前补丁及MAP核验，不修改代码、不通过局部累计补丁恢复继续开发。

## 5. 模式A双提交与回退

01：实际414S工作区→完整正式414；03：正式413 HEAD→完整正式414。01和03只能择一。02为完整414→仅第一笔游戏功能状态，撤回tools、离线合同、专项与维护文档，保留所有运行ASM、PNG、游戏scripts及版本号。

核对真实 `git rev-parse HEAD`、`git status --short`、`git apply --check`；保护导出以外的本地改动。应用01或03后应用02，用户按功能日志提交；随后 `git apply -R 02_CLEAN_REF-414_TOOL_REVERSE.patch` 恢复工具/文档并按第二份日志提交。AI不执行真实Git Commit或Push；只有取得用户实际提交后的新HEAD与完整源码才能作为下一轮基线。

## 6. 阶段历史索引

以下为已归档的历史开发记录，不作为本次正式验收结论：
- `REF414A_SPECIES_IDENTITY.md`
- `REF414B_SPECIES_STORAGE.md`
- `REF414C_SPECIES_METADATA.md`
- `REF414D_SPECIES_NATIVE.md`
- `REF414G_STORAGE_SYNC.md`
- `REF414H_DEX_METADATA.md`
- `REF414I_DEX_PERSISTENCE.md`
- `REF414J_STAGED_CATALOG.md`
- `REF414K_NATIVE_PREVIEW.md`
- `REF414L_NATIVE_RUNTIME.md`
- `REF414M_HIGH_SNAPSHOT.md`
- `REF414N_LIVE_TRANSFER.md`
- `REF414N_PREPARED_TRANSFER.md`
- `REF414O_BATTLE_IDENTITY.md`
- `REF414P_001_PREVIEW_REPAIR.md`
- `REF414P_NATIVE_CREATION.md`
- `REF414Q_BATTLE_RUNTIME.md`
- `REF414R_PARTY_ADMISSION.md`
- `REF414S_NATIONAL_DEX.md`
- `REF414_INTERNAL_CONTINUATION.md`
