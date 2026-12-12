# CLEAN REF-412@ — 正式收口与验收记录

基线：正式 REF-411，分支“常规功能备份”，导出 HEAD `c317cc855961989424def28ce3dc5ada09829993`。用户上传412C工作区及原版Gold/Crystal参考包，并提供2分17秒实机录像，明确要求收口、不提前实现遗迹事件。保留412C运行逻辑及资源，正式版仅去掉版本字母。累计240活动图、814方向Warp（含4条TEST专用入口）、58连接、51地标；稳定ID232–239新增8图。四种拼图室状态资源独立，普通Red/Blue闭墙，TEST开墙。保留24条物理路线（4墙入口、8向下出口、12落穴）、8个只到达的FLOOR记录、安全回程、Dig/Rope及旧存档结构。开墙条件、拼图小游戏、16件奖励、未知图腾、研究所剧情统一留至R3/R4。后续R2优先评估湛蓝市等Crystal完整布局差异。

## 真实验收证据

- 以REF-412C.zip的124路径累计未提交补丁为依据，检查导出后像的Git blob哈希，反向重建对应的REF-411变更路径前像，再正向还原。临时索引不是手机的真实Git仓库；没有导出完整Git历史和未列入补丁路径的Git模式，不能证明完整HEAD树或手机额外本地改动。交付不包含RPP_PROJECT_CONTEXT、RPP_COMMIT_RESTORE、编译输出和参考包。
- 412C.mp4：137.685秒，化石盔/化石翼龙/凤王/菊石兽四组开放墙入口、道具房、文字房、中央大厅均出现；前三组回室外可见，最后一组录像在大厅结束。不能推断8个向下地毯、12个落穴逐项全部测试、普通版闭墙、Dig/Rope或存读档通过。
- `patches/rppred.map`为随导出附带的412C红版MAP；报告标注版本相符但没有ROM，正式412未重新链接。余量ROM0 69B、$41 4483B、$42 147B、$43 62B、$6C 6393B、$6D 8346B、$6E 11816B。仅版本字符串少1B，预计ROM0 70B，不代替真实新MAP。无新WRAM/SRAM字段。

## 现行源码与工具门禁

- 旧Park/League全局数量232与现行240不一致；Lake审计复用活动地图读取器，而旧读取器未处理共用INCBIN的独立Crystal标签；调色板原版名字依赖固定ID注释，隐藏房缺注释。修复数量、逐标签独立身份、读取Crystal原始碰撞格与原版地图名，不以跳过新增图代替验证。保留旧地图专项约束。
- Route27的现行图集长度断言终点改为JOHTO_ALPH_PUZZLE_ROOM；seam审计从按名字筛Header改成逐对解析dw/db BANK并拒绝重复；边界审计为8个Crystal专属房登记独立tileset/$00边界，并在参考包可用时复验原版属性。
- 新负例：删除共用块标签、把道具房指向文字房块、错配地图头BANK、改隐藏房边界；均须失败。同步已定位的旧现行pytest的地图数、Warp数、地点牌角色数、存档地标及源门禁数；不改变历史原版证据。现有审计未覆盖全CPU逐帧、CGB渲染、存档、设备构建。
- 执行 `python tools/validate_current_project.py --reference-root <参考包根目录> --diagnose --timeout-seconds 35 --jobs 4`：第一遍71/74源检查通过；Route27、seam、border三项失败，修复后各自按原入口复验通过（58条连接含11条历史裁切、240图边界0错误/27条历史review notes）。四项早期旧审计均已单项通过。全量pytest第一遍7组中1组完整通过、3组失败、3组超时，未宣称全量通过；明确的9个旧断言/测试问题修正后逐项复测通过，超时组的完整结果仍须本机重跑。
- 运行 `RPP_MAP_REFERENCE_ROOT=<参考包根目录> GOLD_SOURCE_ROOT=<参考包>/gold CRYSTAL_SOURCE_ROOT=<参考包>/crystal python -m pytest -q tools/tests/test_ref412a_alph_preflight.py tools/tests/test_ref412b_alph_runtime.py tools/tests/test_ref409e_alph_crystal_stage.py tools/tests/test_ref390a_alph.py tools/tests/test_ref393b_palette.py tools/tests/test_ref407a_park_contest.py tools/tests/test_ref384e_league_live.py`：33通过，含新增负向验证；专项移动检查7400例。

## 提交与设备验收

模式A双提交：01从412C清理到412，02从完整412反向隔离到仅功能，03从正式411全量到完整412。01与03互斥，先核对HEAD与工作区并执行git apply --check。应用01或03后应用02；用户完成构建/设备及必要源码门禁后自行提交功能，再git apply -R恢复02并提交工具。运行时INCLUDE/INCBIN、稳定ID、地图、资源、版本号归功能；tools、离线预审资源/合同及维护文档归工具。备份旧档、离开新增地图再切换普通版；验证四墙闭合、TEST四组各两地毯/两个道具房落穴/文字房落穴、落点与第四组大厅回程、Dig/Rope、存读档、旧地图及对战塔。任何实机失败先修复再Commit/Push。后续R2布局审查优先，完整遗迹机关/奖励/剧情后置。

最终源码重跑：`python tools/validate_current_project.py --reference-root <参考包根目录> --diagnose --skip-pytest --timeout-seconds 35`，74/74通过、0失败、0超时。该次命令只覆盖源码门禁，不代表完整pytest或设备验收通过。
