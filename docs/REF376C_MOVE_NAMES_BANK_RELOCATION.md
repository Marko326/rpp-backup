# REF-376C@ — Move Names ROMX 迁移（开发候选）

用户提供 `RPP_编译及MAP日志_20261126_165614.md`：REF-376B 的 rgbgfx 与 rgbasm 通过，Red 的 rgblink 无法放置 BANK $2C 的 `Move Names`。正式基线为常规功能备份 HEAD `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`（REF-375@），增量起点为已应用 REF-376B。基于此前确认的 376A Red MAP（不是新编译数据）。

## 修改与容量
只将 `text.asm` 的 `MOVE_NAMES` 从 `POKEDEX_TEXT + 1`（$2C）改为 `$2A`，整个 SECTION 随迁。名称内容及排序、packed charmap、HOME 代码、存档布局、事件、九条接缝、潮旋动画、VBlank Bank 不变。Bank $2A 原 `Text 11` 与 `REF349 ROM0 Relief Helpers` 占用至 $461C，连续余量 $39E3=14,819 B；原名称段 $0742=1,858 B，估计迁入后余 12,961 B。$2C 的 `bank2C` 原 $3805=14,341 B，名称段迁出后余 2,043 B；动画 92 条 LR35902 指令按每条最多 3 B，加 8 B 目的表、256 B 图块和 3 B CALL，保守上界 543 B，历史布局估计余量至少 1,500 B。其他段若增长需重新评估。BANK0 仍为原 376A MAP 的 37 B，未增加指令/数据尺寸；须以新 MAP 确认。

## ABI 与防回归
HOME `GetMoveName` 加 7 处 battle 直接调用均以 `BANK(MoveNames)` 设置 `wPredefBank`，`NamePointers` 两项按链接地址重定位，`GetName` 切换至传入 ROM Bank、存 packed metadata、恢复原 Bank；`DecodePackedName` 以该 metadata 调用 FarCopyData2。TM/HM、队伍、战斗与图鉴等下游名称入口应复测，扩展招式独立名称表不动。未找到实际硬编码 $2C 取普通名称的调用链。历史的源码门禁未将已知容量与新增动画资源相比较；现有 Whirlpool 审计增加目标 Bank、Bank ABI、已知 MAP 余量预算及六组负向测试（回退迁移、硬编码调用、解码 Bank、错误 GBC Bank、超预算动画）。历史预算只检查本次局部变化，不能替代链接，也不是未来所有 ROMX 分配的通用证明。

## 验证
`python tools/johto_whirlpool_376a_audit.py --root . --gold-root /path/to/pokegold_1.01`；`python -m pytest -q tools/tests/test_ref376b_visual.py`（21 passed）；`python tools/validate_current_project.py --gold-root /path/to/pokegold_1.01`（21 source checks、417 passed、1 skipped、另 6 subtests passed）。52 方向连接、74 图边框仍通过，27 条专用 atlas 复核提示保留。原有 11 条历史裁剪保留。本轮没有自行编译或链接，没有实际仓库 Commit/Push。用户应先编译 Red，核对新 MAP 的 Move Names $2A / bank2C $2C / ROM0 余量，再测试招式名称、潮旋动画与地图接缝。开发交付两份互斥补丁，不提前正式清理。
