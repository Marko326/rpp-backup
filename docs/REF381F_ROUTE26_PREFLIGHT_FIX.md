# REF-381F@ 26号道路家族编译前修正

正式380 HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，增量以原始380加已交付381E全量补丁精确重放为基线；未确认用户工作区状态。参考包为 `RPP_MAP_REFERENCE_VERIFIED.zip` 的独立 `gold/`、`crystal/`。不改变地图资源、地图注册、碰撞策略、存档布局、共享技能或事件范围。

## 根因及修正

- `home/rom0_relief_349.asm` `.icePathB1FBike`：JR z 到 `.allowed` 静态编码位移 -138（超出 -128），改为同Bank JP z。
- `engine/johto_land_collision_gateway_272.asm` `.icePathB2FBlackthorn`：JR nz 到 `.allowJump` 位移 +143（超出 +127），改为同Bank JP nz。
- 两处指令长度各增加1字节，分别在ROMX $2A、$4F；没有新增ROM0运行代码，版本号同长。正式380 MAP不是381F链接结果；BANK0预计69B，实际余量由用户新MAP核验。
- 原ASM preflight只检查符号存在，未检查JR reach。本次对上述两段无条件汇编、无可变长宏的分派增加按指令编码和callab宏(6B)计算的JR检查；遇不支持指令直接失败。负向测试分别改回原JR并要求复现-138/+143，另测试未知指令。不是通用汇编器，不覆盖其他例程的链接距离。
- Gold边界检查器原先按RuntimeHeader名称筛选，漏掉27/26连接Header并造成后续槽位错位。按每槽dw指针/db BANK(同一指针)成对解析；缺少或错误配对不再错位扫描。保留旧边界合同；92槽及尾部七图名称/边界逐项检查，并注入26/27错误边界、缺失连接Header、错误Bank指针。

## 实际执行与范围

- `GOLD_SOURCE_ROOT=<reference>/gold CRYSTAL_SOURCE_ROOT=<reference>/crystal python tools/validate_current_project.py --gold-root <reference>/gold --diagnose --timeout-seconds 180`
- `python -m pytest -q tools/tests/test_johto_gold_outdoor_border_audit_339.py tools/tests/test_ref381e_route26_live.py -k 'border or descriptor or connected_headers or dispatch'`（同样的独立参考根）。
- 仅现行维护门禁，不宣称全部历史诊断通过。保留已有remap提示；未编译、链接ROM或执行Commit/Push。四图实机检查及新版MAP要求见 `docs/REF381E_ROUTE26_LIVE.md`，设备版号改为381F。正式清理及重复候选资源回收待用户明确要求、确认引用关系后执行。

## 本轮实际结果

- 381F现行源码审计29/29通过；Gold边界审计92图、28张共用室外图块地图、142个Cherrygrove Surf视口，0错误、27个既有/独立图块重映射评审提示（非失败）。
- 维护pytest四组分别209、235、325、330项，共1099项通过，0失败、0跳过；8个subtest通过。额外专项11项通过（9项未选中，8个subtest通过）。
- 正式基线ZIP与本地380逐文件内容及可执行位一致；381E基线由发布的全量补丁精确重放确认。交付前执行两份补丁的git apply --check、正向与反向重放、全树SHA-256及可执行位比较。
