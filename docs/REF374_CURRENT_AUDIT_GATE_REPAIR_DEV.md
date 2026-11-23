# REF-374｜恢复工具文件及正式版审计入口开发记录

## 版本与基线

- 导出声明：分支 `常规功能备份`，HEAD `4a4111be20818529f4c8780d099b2c500b6172b1`，游戏标签 `REF-374@`。
- 用户上传的 Worktree patch 恰好反向撤回该 HEAD 的第二笔 `test(tool)` 提交，涉及 116 条路径。先在隔离副本对 `RPP_PROJECT_CONTEXT/patches/current_worktree.patch` 使用 `git apply -R` 恢复它们，再进行工具改动。**不得把 116 条撤销操作当作新提交**。
- ZIP 不包含 `.git` 提交对象；HEAD / 分支为导出记录声明，用户本机必须核实。

## 实际缺陷

1. `tools/validate_current_project.py` 的第一个静态审计要求 `REF-374Z@` 等旧开发标签；正式版是 `REF-374@`，统一入口第一项失败并提前退出。
2. 旧阶段脚本有互相矛盾的冻结要求：`374K` 要求洞口封闭及 70 图，`374V` 要求瀑布未实现。不能只放宽版本号，否则会误报新的功能错误或要求倒退已实现行为。
3. 负向测试的变异源仍查找 `REF-374Z@` / `REF-375B@`，实际上是正式版标签。`test_ref375k_waterfall_vblank_safety.py` 还会引用 ZIP 不包含的邻近临时目录 `REF375J_work`。
4. `data/game_version.asm` 版本注释仍写旧 `REF-5.62.373`，实际游戏标签已为 `REF-374@`。

## 修正边界

- 新增当前正式版的现行静态入口，并保留所有历史审查器，只有显式 `--historical` 时运行旧冻结链；`--full-pytest` 可明确选择全部历史测试，而不把它们冒充当前正式版通过。
- 与当前 74 地图结构一致的原审计加入正式版识别，保留楼梯方向、边界、Warp、Field Moves、地名、Bank 及实际二进制地形检查。
- 为现行测试修正版本和 VRAM 写回的负向变异，另增加当前审计路由、非法正式版本、地点牌偏移及旧阶段失败保留的故障注入。
- 将临时目录依赖替换为对实际仓库内 Party Waterfall 返回约定的检查；原始图块内容比对仍由 Gold 资源合同提供（若有本地 Gold 参考树）。
- 只更新一行版本注释；真正的 ROM 游戏标签、Waterfall、Flash、地图、Warp、碰撞、图形算法未修改。

## 执行入口

```bash
python tools/validate_current_project.py --skip-pytest
python tools/validate_current_project.py
python tools/validate_current_project.py --historical --skip-pytest
python tools/validate_current_project.py --full-pytest
```

- 本次实跑：默认入口 17/17 组现行源码检查通过，相关 pytest 274 通过、1 跳过；历史入口在旧 `374V` 的「瀑布未实现」断言处失败。
- 默认入口是当前版本维护的子集；通过不能外推到全部 223 个历史 pytest 文件或 ROM 真机。
- `--historical` 保留旧冻结合同的真实失败，不声称已修复全部历史审计。
- Gold 独立目录缺失时不把资源对照说成已通过；本地若可提供，请使用 `--gold-root`。

## 剩余边界

- 未运行 RGBDS 编译/链接、MAP/BANK0 余量或设备实测（项目规则禁止 AI 自行编译）。
- 自动 Flash 属于下一轮独立功能。
- 工具修复当前是未提交开发候选，提交及推送由用户本机决定。
