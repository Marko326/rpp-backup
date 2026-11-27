> 历史记录：本文记录 REF-376P 开发候选阶段的审计证据；正式收口版号为 REF-376@，最终状态、Gold 对照、补丁顺序及缺失资料以 `docs/CLEAN_REF376_FINAL_ACCEPTANCE.md` 为准。

# REF-376P@ — 376O 独立复审整改（开发候选）

## 基线与最新证据

实际 N 导出 `REF-376N(1).zip`，分支常规功能备份、导出 HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`，应用 O 增量得到本轮增量起点；O 全量反向重建正式基线。保留 N 实际工作区的 JR→JP 修正及原有招式表差异。没有实际 O 手机工作区 ZIP 或完整 Git 对象库，不能证明用户无其他本地修改；不擅自 Commit/Push。

用户 `rppred.zip` 中 Red MAP 与 RPP 版本说明均记录 O；MAP SHA256 `b1a940afdf64368a1db3999e4a14156cd00c47e94509e166f98b933ea56dc41f`。ROM0 110 B（N 29 B，释放81 B，超过64 B最低线46 B），Bank $30 7124 B，GetMonHeader ROM0 $152C，GetMonHeaderBanked376O $30:$5455。O 容量实测记录符合要求；完整编译日志、ROM、Blue/TEST、实机尚未提供。P 等长版号不增加静态 ROM0 指令长度，但 O MAP 不是 P 的链接证据。

## 整改与验证方式

- AUD-376O-001/002：O 审计检查零楼层返回、部分 B 前缀及末尾字符，但不能约束中间跳转及空格。P 完整比较 `.appendFloor` 的去注释指令与局部标签序列，约束普通/地下条件、Mansion/Seafoam 仅地下省空格的例外、十位/个位和终止符。分别注入地下条件反转、删除空格、错误长名例外、反转空格条件、反转十位计数跳转，均须 FAIL。现有地点牌 ASM 不变；其他洞穴保留。
- AUD-376O-003：旧严格门禁只验证布局符号和余量。现在另解析实际 `db "REF-...@"`、RPP 版本说明的当前版本以及 `patches/rppred.map` 的版本条目，三者必须一致。缺失/重复/错误目标/跨版记录严格 FAIL；source-only 仍允许历史证据并警告，不声称构建通过。真实 O MAP+O 源码通过新严格检查；相同 O MAP+P 源码明确 FAIL。保留 ≥64 B、ROM0 布局及 $30 decoder 条件。错误注入覆盖缺记录、旧条目、旧头、重复、错误目标、源码版本变化。
- 可选 owner-build SHA256 记录：对已成功构建的 Red MAP 和规定范围的源码输入（ASM、PNG、BLK、BIN、BST、TILECOLL、KMP、LINK、运行资源目录下的 .map、Makefile/RGBDS 版本及三个构建工具 C/H 等）按路径排序取哈希；记录版本、文件数、源码汇总 SHA256 及 MAP SHA256。分别注入同版本源码变化和 MAP 改动必须 FAIL。该范围不包括中间产物、工具二进制、环境、外部依赖；不能证明是否真的链接，尤其不能在事后为旧 MAP 补造证据。没有实际构建指纹时只确认版本元数据及容量，不声称同版本源码完全一致。工具仅读检查；显式记录命令只新增指定文件，不覆盖既有记录。
- P 游戏运行仅 `data/game_version.asm` 中等长字符串 O→P；现行版本白名单/测试保持兼容并同步。地图、潮旋、瀑布、Flash、Strength、Dig/Rope、Bike、GetMonHeader、WRAM/SRAM、事件类无变化。SURF-SPEED-01 继续 TODO。两子洞归属仍是 Gold 拓扑推定。

## 用户编译后检查命令

将 RPP 导出的新 MAP 放在 `patches/rppred.map`，原始版本说明可放到 `patches/RPP_MAP_版本说明.md`，或使用显式参数：

```sh
python tools/johto_rom0_space_preflight.py --root . --require-fresh-map --map-version-record /path/to/RPP_MAP_版本说明.md
```

如需同版本指纹复核，在用户侧成功干净编译并生成对应 MAP 后、改动任何源码前记录（不在旧 O MAP 上补录）：

```sh
python tools/johto_rom0_space_preflight.py --root . --require-fresh-map --map-version-record /path/to/RPP_MAP_版本说明.md --record-build-fingerprint /path/to/new-red-build.json
python tools/johto_rom0_space_preflight.py --root . --require-fresh-map --map-version-record /path/to/RPP_MAP_版本说明.md --build-fingerprint /path/to/new-red-build.json
```

实际构建流程和版本说明真实性仍由项目维护者确认。不要把 MAP、版本说明或构建生成物混入开发补丁。正式签收仍需新 P MAP 达64 B、安全回程、楼层/同层/跨层、存读档、M/N/O/P 功能和基础资料读取实际复测；城都战斗返回尚无条件，不计通过。缺失：O/P 手机实际完整工作区、P MAP/版本说明、完整编译日志、Blue/TEST 构建、实机结果、两子洞官方明确楼层标注。历史27条专用图块集人工复核提示保留。

开发阶段一个 ZIP、两份互斥补丁，未自行编译、正式清理、Commit 或 Push。

资料补记：实际 N 源码 ZIP 不含 `gfx/tilemaps/slotmachine.map`，但 O Red MAP 中有 `SlotMachineMap` / `SlotMachineMapEnd`，且现役 ASM 直接 INCBIN 此资源；另两份历史 SGB `.map` 资源也未附带。导出可能排除资源类 `.map`，不据此判断手机编译失败。当前没有这些实际源资源，不进行源码完整构建认证；owner-build 指纹在真实构建机记录时将运行资源目录下的 `.map` 一并哈希，不能用不完整 ZIP 的指纹代替。

## 本轮实际测试结果

- `python tools/validate_current_project.py --gold-root <Gold 1.01>`：23/23 现行源码门禁，243 + 320 = 563 passed，1 skipped，6 subtests passed；82 活动地图、52 方向连接、34 漩涡列岛方向 Warp，27 条人工复核提示仍保留。没有运行所有冻结的历史测试。版号同步初次全套测试发现一处旧 Waterfall 版本断言未适配 P，修正后重跑全套通过；未因此改变任何运行指令。
- `python -m pytest -q tools/tests/test_ref376o_rom0.py tools/tests/test_johto_map_name_sign_258.py tools/tests/test_johto_rom0_space_preflight_262.py`：56 passed（与现行套件重叠部分不重复累计）。在指纹范围补入运行资源目录 `.map` 后复跑三项专项仍通过。
- O 实际 MAP 使用新严格检查与 O 源码版本匹配、110 B，PASS_STATIC_ONLY；P 源码使用同一 O MAP 严格 FAIL（版本不符），普通 source-only PASS 并提示历史证据。未对旧 MAP 生成虚假的 P 构建指纹。
