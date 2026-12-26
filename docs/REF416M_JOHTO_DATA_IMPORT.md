# REF-416M@ — 65只新增城都物种资料优先导入

> 历史候选：416N已改用Gold/Silver，旧离线manifest、生成器及测试已被替换；本页保留416M当时的记录。当前见 `REF416N_GOLD_SILVER_DATA_IMPORT.md`。

## 基线与范围

用户已完成正式415双提交，导出 `REF-415.zip` 为干净HEAD，分支“常规功能备份”，HEAD `b64d06a3430954a5e247f47c44dc778a87673ff1`，无未提交补丁；两份历史提交反向检查及正式414→415累计补丁反向检查通过，151个目标Git blob一致。随附普通Red MAP版本REF-415，ROM0余77B、$70余908B、$71余10673B、$72余14679B、$73–$7E空闲；没有匹配TEST MAP。按用户要求调整优先级，先填齐65只资料，再接运行目录与玩法；不再等待三样本完整可玩才准备其余资源。沿用历史候选后续标签416M，正式版本仍为415。

## 资料及来源

- 用户此前提供的 `polishedcrystal-master.zip`（归档标识 `1f8c1c4b4c5ec6ee1583f8b7119663ec95eefeb1`）作为离线参考，`data/species_import_416m.json` 记录331个来源文件SHA-256及65条完整身份资料，保留原始base/evolution/dex源码片段、FAITHFUL分支六维种族值、候选RPP五维值、属性、捕获/经验、性别、孵化/成长、TM/HM/教学交集、等级招式、进化条件、叫声及RGB555色板。FAITHFUL不是原版GSC保证；不替换已有样本的运行数据。身高体重为参考公制原值，后续转换RPP英制字段。
- 65只来自既定 `tools/ref414c_johto_species_plan.json`，低页209–249共41只，高页257–280共24只；不改变已有208只及35只已存在城都物种。名称按参考表零号哨兵后全国编号取值并验证物种名，防止整表错位。Typhlosion/Wooper/Qwilfish/Corsola采用原形态，Unown暂取A形态及共用色板，其他形态/图标待接入。
- 新增62只正背面124张4级灰度PNG，使用现有 `pic/bmon`、`pic/monback` 路径；前图仅取第一静态帧（5/6/7格方形），背图6×6格。菊草叶、布鲁、布鲁皇6张已验收PNG不覆盖。所有130张图片通过项目原有C压缩器/Python解码器离线逐字节回环，合计38459B；非ROM构建，不提交生成PIC/2bpp。现有单一图片BANK $72不足以承载全量；计划用$72、$74、$75，$73保留TEST显示，后续每只正背图同BANK，修改旧单BANK哨兵判断前不链接新增图。
- 1040条参考等级招式，787条可按RPP现有符号候选映射，253条（55种名称）未匹配，保留null，不按原数字猜测，不静默替换。39条参考进化条件中26条目标在既定计划内，13条目标超出本次计划，不开放；所有候选规则仍需按RPP与GSC核对。TM/HM/教学位图为参考可学习集合与RPP机器表交集，不是最终平衡。Polished Crystal的现代FAIRY、后世招式/进化等不自动采用；例如现有布鲁运行资料仍NORMAL。SMEARGLE的Sketch等特殊机制、Unown字形、图标及实际图鉴文本排版另行处理。
- 本轮唯一运行ASM变化是ROM0版号415→416M，+1B；普通ROM0预计76B，其他BANK、WRAM/SRAM不增加，正式注册208只、原生运行目录3只、TEST 12页不变。离线JSON和新增PNG尚无运行引用，不宣称65只已可玩。

## 工具与验证

复用项目原压缩/解压及四项物种审计。新增 `tools/import_johto_species_416m.py` 专用于参考资料收集（无现有同用途生成器），对未知条件、名称错位、非4级灰度、错误尺寸、覆盖已有非同像素文件拒绝；新增 `test_ref416_johto_import.py` 并登记当前维护入口。旧三样本审计无法证明全部65只的离线资料及130张图片覆盖，新增负向重复身份、未知条件、未匹配招式及图像哈希检查。测试不代替实际ROM、GSC数据核对、注册/存档验收。

执行：`python tools/import_johto_species_416m.py <reference-root>`；`python -m pytest -q -s tools/tests/test_ref416_johto_import.py`（3/3，130图回环）；`python -m pytest -q tools/tests/test_ref374_current_tool_gate.py tools/tests/test_rpp_version.py -k 'not test_current_source_gates_accept_future_version_without_script_edits'`（58通过，1项外部参考依赖排除）；四项 `tools/ref414_species_{identity,metadata,native,storage}_audit.py` 和 `python tools/asm_symbol_preflight.py` 全部通过。完整414/415/416及历史图鉴缓冲回归272/272通过（102.45秒）。无RGBDS编译、链接、生成MAP、实机、Commit或Push。

## 下一步

先设计多BANK资料目录及安全跨BANK读取，分配图片BANK并生成原生头/名称/色板/叫声/图鉴/招式/进化数据；逐项按Gold/Crystal与RPP规则核对，不因PC参考有字段就直接启用。优先让65只在TEST统一预览可查询，再集中接实际遇敌、捕捉、入队、升级、进化及跨域存档。正式门禁仅在真实构建和存档验证后分阶段开放。地图范围、旧图鉴交互及原存档结构不改。
