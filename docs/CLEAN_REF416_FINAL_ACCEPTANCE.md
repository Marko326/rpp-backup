# CLEAN REF-416@ — 最终静态审查与双提交交付记录

## 1. 基线与重建

- 分支：`常规功能备份`。
- 正式REF-415 HEAD：`b64d06a3430954a5e247f47c44dc778a87673ff1`。
- 输入：用户上传的完整`REF-416U.zip`。导出信息记录当前Worktree基于上述HEAD，并附`RPP_PROJECT_CONTEXT/patches/current_worktree.patch`。
- 将当前Worktree补丁反向应用后，`git apply -R --check`通过；再从重建的415基线正向应用，641条差异记录全部应用成功。差异统计为322修改、209新增、110重命名，累计24,467行新增、1,365行删除。路径数统计与重命名的显示方式不同，不把重命名计作新增功能。
- 重建用于生成补丁和验证应用关系；用户实际仓库仍须核对真实HEAD及未提交改动。

## 2. 本轮功能审查结论

- `engine/species_johto_runtime.asm`：统一完整身份分类；首次前图只解析描述符，重绘阶段保留原头部刷新；旧样本和正式注册门禁保持。
- `engine/species_battle_runtime.asm`、`engine/species_wild_enemy.asm`：首次敌方前图和活动敌方重绘接入共用适配器；无效活动页标志先拒绝；旧种/地区形态沿用旧路由。
- `engine/species_directory.asm`：跨BANK方向参数重建；头部、图片指针、尺寸及16字节双版本色板范围检查；仅写目标侧8字节；恢复IE/SVBK。
- TEST帮助文本及绘制尾部迁往$77；保留原预览页面、按键和临时构造入口。
- 未发现本轮静态逻辑、边界或门禁上的阻断问题。未新增正式注册、遇敌表、捕获、入队、PC、进化或存档授权。
- 未迁移玩家背图、训练师切换、变身缓存等路径；这些保留为后续待办，不作为本轮缺陷。

## 3. 已重新执行的验证

- `python -m pytest -q tools/tests/test_ref416*.py`：56 passed。
- 本轮核心专项分组：30 passed（与上述56项有重叠，不重复累计）。
- `ref414_species_identity_audit.py`：263,552通过。
- `ref414_species_metadata_audit.py`：201,204通过。
- `ref414_species_native_audit.py`：8,072通过。
- `ref414_species_storage_audit.py`：8,519通过。
- 四项源模型审计合计481,347案例通过。
- `asm_symbol_preflight.py`：2,375份ASM静态检查通过，支持的ROMX分派JR跨度检查通过。
- 尝试运行414/415/416及旧图鉴缓冲的完整组合pytest；执行超过300秒后在约24%处超时，未完成。因此不宣称该完整组合全部通过；416系列56项专项已单独完整通过。

## 4. MAP与尚未完成的本地验证

- ZIP附带`patches/rppred.map`及对应空间报告，报告标注当前版本REF-416U，普通Red MAP：ROM0余76B、BANK `$70`余927B、`$76`余730B、`$77`余15,855B。
- 导出信息称附带一个与REF-416U版本一致的MAP；归档内未附ROM二进制，TEST Red MAP也未附带。416U开发文档中“没有本轮实际MAP”的表述与本次导出元数据/附带普通Red MAP不一致；本清理记录以ZIP内实际MAP文件及导出记录为准，但不把它说成TEST MAP。
- 正式版号`REF-416@`比`REF-416U@`短1字节；旧416U MAP不是正式416新链接MAP。用户仍须本地构建正式Red及TEST Red，取得匹配MAP，核对BANK空间和链接结果。
- 本轮没有运行RGBDS汇编/链接、没有生成新MAP、没有运行模拟器或实机。静态通过不等同于真实ROM验收。

## 5. 功能范围冻结

本轮不补齐107条缺失等级招式、26条进化关系、初始招式/PP、低页EXP条、图标/特殊行为、玩家背图、训练师切换及完整捕获/入队/PC/存档闭环。新增65只仍不得正式遭遇、捕获、入队或写档。后续按独立阶段推进。

## 6. 三件套使用方式

交付文件：

1. `01_REF-416U_to_CLEAN_REF-416_INCREMENTAL.patch`：当前已应用416U工作区→完整CLEAN REF-416。
2. `02_CLEAN_REF-416_TOOL_REVERSE.patch`：完整CLEAN REF-416→仅运行功能；提交功能后用`git apply -R`恢复工具/测试/文档。
3. `03_HEAD_b64d06a3_to_CLEAN_REF-416_FULL.patch`：正式REF-415 HEAD→完整CLEAN REF-416。

01与03二选一，绝不能叠加。先检查真实HEAD、工作区及补丁：

```sh
git rev-parse HEAD
git status --short
git apply --check 01_REF-416U_to_CLEAN_REF-416_INCREMENTAL.patch
# 或：
# git apply --check 03_HEAD_b64d06a3_to_CLEAN_REF-416_FULL.patch
```

应用所选01或03后，再应用02：

```sh
git apply 02_CLEAN_REF-416_TOOL_REVERSE.patch
```

此时提交第一笔功能。随后恢复工具/文档并提交第二笔：

```sh
git apply -R 02_CLEAN_REF-416_TOOL_REVERSE.patch
```

不得把01和03叠加；不得在存在导出外本地修改时强制覆盖。用户自行Commit/Push及构建。

## 7. 建议提交标题

- 功能：`feat(species): 完善扩展物种战斗图片与双方色板接线`
- 工具：`test(tool): 完善扩展物种战斗接线审计并归档416阶段记录`
