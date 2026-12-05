# REF-407C@ — Dance Theater 原版楼梯修复

> 历史开发候选记录；用户已明确要求累计正式收口，现行版本及最新检查以 [CLEAN REF-407](CLEAN_REF407_FINAL_ACCEPTANCE.md) 为准。以下候选阶段的验证范围保留，不冒称正式版结果。

正式基线：`8c4a9e15ec9c5cfa79d5dfbbc60f655da17a2695`（REF-401，常规功能备份）。开发起点为用户本次重新上传的 REF-407B.zip；其139项累计补丁的目标Blob与完整源码一致，反向恢复后旧Blob也逐项匹配。本文为重新制作的407C候选，不声称恢复已失效的旧ZIP字节。

## 原版与运行逻辑

- Gold `engine/overworld/player_movement.asm` 先 TryStep，受阻再 TryJump；`data/collision/collision_permissions.asm` 中 HOP_DOWN 是 LAND_TILE，原版 HOP_DOWN 跳跃方向为 DOWN。
- Dance Theater 的42个地图块和168格碰撞保持原始资源；Y=3有12格HOP_DOWN，Y=4的X=1、10为FLOOR，其余十格为WALL，Y=5为安全地板。两条楼梯上下步行，其余十格向下跨两格跳落。
- BANK $4F 舞场网关先调用原有室内普通碰撞判定（E=0直接返回），普通移动受阻再调用 HandleLedges；若未启动跳跃恢复E=1，防止远调用残留E值误放行。BANK $66 的共享室内规则移除HOP_DOWN无条件向下禁行；保留旧地毯、UP_WALL及目标格规则。BANK $43 的实际跳点表去掉两个楼梯坐标，起跳和落地守卫继续引用同一精确表。ROM0不增加执行代码，版本标签等长。
- 港口及其室外属性、枯叶侧隔离、Warp、地图资源、存档字段、捕虫大会入口均不改。

## 本次验证（源码检查，不是ROM执行）

- `GOLD_SOURCE_ROOT=<gold> python -m pytest -q tools/tests/test_ref402a_ecruteak.py`：20 passed（包含19个负向参数化用例）。原版专项审计4图、392角色格、12 Warp、16到达检查、12原始HOP_DOWN、2楼梯、10跳点、152方向模型检查；原版地图/图集及引擎源码独立核对通过。
- `python tools/validate_current_project.py --gold-root <gold> --skip-pytest --diagnose --timeout-seconds 60`：65/65现行源码检查通过，0失败/超时。
- 扩大回归：397A–407A新增室内地图及公园专项，愤怒之湖321、ledge state 274、铃铛塔388、冰雪通路368D/374I/374J：167 passed、5 skipped、2 failed。失败均来自 `test_johto_ice_path_stair_ledge_368d.py` 的历史合同（全局路由数量、旧跳转指令、旧骑车合同和旧版号等）；在未改407B同文件重新执行，2 failed、14 passed，失败测试名相同。未放宽或删除历史测试，未执行完整维护pytest集合。

## 验收与交付

增量基于实际407B工作区，全量基于重建的正式401；两者互斥。先 `git apply --check`，用户自行构建、生成新MAP，ROM0须≥64B；旧407B MAP仅供参考（69B），不是407C链接证据。复测左/右楼梯双向步行、十格跳落及安全落地、舞台墙壁、左右通行和歌舞厅出入口，保留原累计验收待办。AI不编译ROM、不生成新MAP、不执行正式清理或Git提交。
