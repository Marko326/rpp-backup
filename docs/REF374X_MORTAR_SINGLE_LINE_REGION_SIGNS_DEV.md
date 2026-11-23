# REF-374X@｜擂钵山 Inside／Outside 统一单行地点框（开发候选）

## 本轮来源与边界

- 以已交付的 `REF-374W@` 工作树为开发前置状态，正式全量补丁基线保持已核实的 `c05a4fc9714195983a3c0575c961081e80487ad2`（`常规功能备份`／REF-373 HEAD）；没有新的用户 Git Commit 证明基线已经变化。
- 用户否决 REF-374W 在 20×4 小地点框内上下显示两行的排版，要求与其他地区保持同一行，并同意第一层不再显示数字 `1F`、保留完整 `Inside/Outside` 名称。
- 只改地图名牌（`engine/overworld/map_name_sign.asm`）、开发版本号与相应工具审计/文档。**不动**楼梯、Gold 地形、Warp、Route42 三个逃脱来源、Dig/逃脱绳、Strength、Surf 或存档位。

## 改动结果

| 物理地图 | REF-374W | REF-374X |
|---|---|---|
| 1F Outside | 首行 `Mt.Mortar 1F`／次行 `Outside` | **单行 `Mt.Mortar Outside`**（17 字符） |
| 1F Inside | 首行 `Mt.Mortar 1F`／次行 `Inside` | **单行 `Mt.Mortar Inside`**（16 字符） |
| B1F | `Mt.Mortar B1F` | 不变 |
| 2F Inside | `Mt.Mortar 2F` | 不变 |

- 20×4 字符地图名框每行有 18 个内部字符位置。新名称既保留 `Mt.Mortar` 和完整 `Outside/Inside`，也不越过边框；仍用原来的 `TextBoxBorder` 与 `PlaceString` 居中显示。
- 保留独立 `MAP_NAME_SIGN_MORTAR_OUTSIDE`／`_INSIDE` 身份，因此同楼层两个区域之间切图可以显示新区域名；同行走不重复弹。
- 将 1F 两个专用 `.SpecialNameTable` 指针分别改为 `.MortarOutsideName`／`.MortarInsideName`，删除原先两行布局的特别分支，其他地点统一走既有单行路线；不新增 WRAM，也没有特意使用 BANK0。

## 验证与未验收

- 新增 `tools/johto_mortar_single_line_374x_audit.py` 和 `tools/tests/test_johto_mortar_single_line_374x.py`，检查单行字符容量、中心定位、两区域身份、历史表下标、保留 B1F/2F 和故障注入。
- 旧 374W 审计继续校验挖洞／逃脱绳来源记录及专用传送逻辑，并在本版改为检查新的单行显示；其余项目版本断言兼容 REF-374X。
- 源码检查只反映结构与路径，**不能证明游戏 ROM 的实机像素排版**；RGBDS 四目标编译、MAP/BANK0 空间、旧存档、手机画面需要用户后续验收。
- 统一历史验证入口可能仍被 REF-374K、70 图或 REF-369 等过期断言挡住，不能宣称整项目全绿。

## 补丁安装

开发阶段只有两条互斥补丁，**二选一，绝不能叠加**：

1. `01_REF-374W_WORKTREE_TO_REF-374X.patch`：已安装 374W 的开发工作树。
2. `02_REF-373_HEAD_c05a4fc_TO_REF-374X.patch`：干净的已确认正式 REF-373 基线。

不开 ROM 编译，不提交或推送 Git；由用户在本地按项目流程构建与真机确认。
