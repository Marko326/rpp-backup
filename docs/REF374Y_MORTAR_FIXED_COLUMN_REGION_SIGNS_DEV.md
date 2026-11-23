# REF-374Y@｜仅擂钵山 1F 内外区地点提示文字起点对齐（开发候选）

## 基线与目标

- 增量从用户已应用的 `REF-374X@` 未提交工作树继续；最近已核实的正式 Git HEAD 为 `c05a4fc9714195983a3c0575c961081e80487ad2`（分支 `常规功能备份`，REF-373）。尚无新提交证据。
- 用户提供的 `72632.png` 和 `72633.png` 表明：`Mt.Mortar Outside` 17 格默认起笔列为 1；`Mt.Mortar Inside` 16 格默认起笔列为 2。两句分别整行居中导致山名和区域名称的首字母错开一格。
- **明确边界：只改 1F Outside / 1F Inside 的排版；B1F、2F 必须仍各自居中，其他地图也必须保持现状。** 不改窗口尺寸、单行内容、Gold 地形、楼梯、Warp、Dig／逃脱绳、技能、保存数据、BANK0。

## 源码实现

`engine/overworld/map_name_sign.asm` 的 `.BuildMapNameSign` 在完成文字长度统计后，保留原 20×4 文本窗绘制流程。先核对当前实体地图使用城都运行时句柄及地区，再检查 `wMapNameSignFloor` **仅**是否为 `MAP_NAME_SIGN_MORTAR_OUTSIDE` 或 `MAP_NAME_SIGN_MORTAR_INSIDE`：

- 1F 的两种区域身份：强制首字列 `x=1`；共享前缀 `Mt.Mortar ` 占 10 格，`O` 和 `I` 都从 `x=11` 开始。
- 其他一切身份（包括 Mt. Mortar B1F 和 2F）：走**原本** `(SCREEN_WIDTH - width) >> 1` 居中算法。
- 只有 `Inside` 在原来截图上左移一个 8 像素字符格；`Outside` 的显示位置不变。没有新建二行文字或调窄字体。

| 地图 | 显示完整文字 | 文字起始列（0 起） | 区域/楼层首字母列 | 和 REF-374X 相比 |
|---|---|---:|---:|---|
| 1F Outside | `Mt.Mortar Outside` | 1 | 11 | 不变 |
| 1F Inside | `Mt.Mortar Inside` | **1** | **11** | 向左一格 |
| B1F | `Mt.Mortar B1F` | **3** | 13 | **不变（仍居中）** |
| 2F | `Mt.Mortar 2F` | **4** | 14 | **不变（仍居中）** |

最长的 Outside 占列 1..17，列 18 留白，列 19 仍是右边框。切换 1F 内外区仍依据两个独立特殊身份显示；其他楼层未受定位分支影响。

## 测试与待验

- `tools/johto_mortar_fixed_column_374y_audit.py` 及相关 pytest：验证仅两种 1F 身份固定首列、两个其他楼层仍居中、文本长度与窗口边框、城都物理 ID 防误判、原 `PlaceString` 和字符延迟状态恢复；负向注入会破坏身份比对、方向、坐标、标签时检查器应报错。
- 回归原 374X 单行、374W Dig／逃脱绳、374U 十座楼梯、Field Moves、其他地点名检查。静态检查不等于 ROM 或手机实测。
- 手机重点：1F Outside 与 Inside 的 `M` 对齐且 `O/I` 对齐；B1F 和 2F 位置应与 REF-374X **完全一致**。ROM 生成、四目标 MAP、BANK0 容量和实机效果仍待项目所有者核验。
- 历史统一检查入口还可能被旧 REF-374K “70张地图/尚未开放”断言截停；这不应以伪造地图数量解决。

## 补丁交付

开发阶段仅使用一个 ZIP 内**两份互斥补丁**，只能选一个，不得叠加：

1. `01_REF-374X_WORKTREE_TO_REF-374Y.patch`：已应用 REF-374X 的工作树。
2. `02_REF-373_HEAD_c05a4fc_TO_REF-374Y.patch`：已核实的正式 REF-373 HEAD 干净基线。

不进行自动 ROM 编译、Git Commit 或 Push。
