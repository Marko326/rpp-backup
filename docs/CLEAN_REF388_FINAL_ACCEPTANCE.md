# CLEAN REF-388@ — 铃铛塔12图正式收口

## 基线和交付

正式基线 REF-387，HEAD `20cb6c32d1018c39e718ad108dd5c81a19cf4e63`，分支 `常规功能备份`；清理前置为用户实际导出的 REF-388A Worktree（121文件累计差异）。正式目标 REF-388@，模式A双提交。

- `01_REF-388A_to_CLEAN_REF-388_INCREMENTAL.patch`：当前388A→完整388；`03_HEAD_20cb6c32_to_CLEAN_REF-388_FULL.patch`：干净387 HEAD→同一完整388。01与03互斥。
- `02_CLEAN_REF-388_TOOL_REVERSE.patch`：完整388→仅功能；按第一份日志提交后，`git apply -R 02_CLEAN_REF-388_TOOL_REVERSE.patch` 恢复工具、离线参考及维护文档，按第二份日志提交。
- 用户自行核对HEAD及工作区、构建/MAP（ROM0≥64B）、必要设备复测和Commit/Push。候选MAP余69B，正式MAP未生成。

## 正式功能与边界

- 12图（ID158/159/168–176/191、槽112–123），124活动地图、390方向Warp、58连接、51地标；Gold 4024角色格、22楼梯、16传送机关、116跳跃角色格、120方向边。Gold后门独有，Crystal只作对照。复用喇叭芽之塔图集/摇柱，传统屋另用原版图集。
- 保留同图楼梯与机关、防重复Warp、方向地毯、连续跳跃、地点牌/音乐、禁骑、离塔、Save/Continue。屋顶DAY，塔内Dig/Rope固定返回圆朱市(37,8)，不引入动态回程或新Fly点、存档布局。
- Fly Town Map Helpers从$35整体迁到$5F，保留动态BANK远调用；塔楼主体$5E，传统屋调色板$5C，复用$5D。用户导出记录确认388A Red MAP自动生成成功：ROM0 69B，$2C 104B，$35 2658B，$42 239B，$43 1374B，$5C 13385B，$5D 10864B，$5E 7864B，$5F 13691B。正式版仅缩短版号1字节，不将候选MAP冒充正式388 MAP。

## 验证和未验收边界

- 候选施工报告记录44项源码门禁、1390项pytest及8子测试通过，详见历史 [REF388A_TIN_TOWER](REF388A_TIN_TOWER.md)。本轮不重复全量pytest。
- 本轮用户明确要求清理，表示迷宫路线不熟；不推定已登顶或逐机关实机通过。正式运行代码与导出候选一致，唯一游戏差异是版本号去A。
- 原版拓扑1090可达位置有回程，另96潜在位置未覆盖（入口58、1F 38）；不能用源码图证明真实设备无卡死。高层连续跳跃及传送板需保留按需实机复测。
- 传送板专用音效、屋顶AUTO昼夜、动态Dig/Rope回程均不在清理中修改；后门传统屋运行2bpp的独立内容审计仍可补强，不能把PNG哈希等同运行BIN验证。382 Party OAM/WRAM生命周期风险独立保留。
- 未由助手编译、链接、生成正式MAP或Git Commit/Push。下一轮389浅葱灯塔；NPC、凤王、道具、遇敌和剧情后置。

- 本轮候选源码门禁复查命令：`python tools/validate_current_project.py --gold-root <独立Gold目录> --skip-pytest --diagnose --jobs 4`（设置RPP_MAP_REFERENCE_ROOT、CRYSTAL_SOURCE_ROOT、GOLD_SOURCE_ROOT）；退出码 0。不重复全量pytest。
