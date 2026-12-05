# CLEAN REF-407 正式收口记录

## 基线与范围

用户明确要求清理三件套。`常规功能备份` 分支，导出实际 HEAD `8c4a9e15ec9c5cfa79d5dfbbc60f655da17a2695`（REF-401@）；当前 Worktree 为 REF-407C@。上传的 `current_worktree.patch` 含140路径，完整新旧Blob逐项核对、反向恢复到401及正向回放均一致；附带两笔历史提交最后目标131路径亦与重建基线一致。仅重建导出涉及的源码树，不宣称取得真实Git对象或未导出差异。参考包独立2164文件与其manifest SHA-256全部一致；Gold采用原MUS参考，Crystal单独使用，不混入pret补充。按397→401等累计收口先例，去掉末候选407C的字母，正式目标REF-407@，不将六批地图分别提交。

## 功能净差异

| 地图族 | 登记数 | 角色格 | 新方向Warp |
|---|---:|---:|---:|
| 圆朱 | 4 | 392 | 12 |
| 浅葱/39号道路 | 8 | 544 | 21 |
| 湛蓝 | 4 | 256 | 12 |
| 卡吉/愤怒之湖 | 3 | 192 | 9 |
| 烟墨 | 4 | 288 | 12 |
| 捕虫大会公园 | 1 | 2160 | 4 |
| 合计 | 24 | 3832 | 70 |

- 活动登记200→224、方向Warp693→763、连接58、地标51；项目固定Gold ID 0–221 由198/222增至222/222，另有Crystal ID222/223。这里不是原版Gold全部地图，也不等于所有登记图可达。浅葱废弃住宅无有效Warp；比赛地图共用普通公园资源、独立ID107/槽223、四条外出路由，无入站；不开放比赛星期、队伍、计时、捕获、奖品或事件。22张新室内图有已接线入口。NPC、服务、道具、剧情后置。
- 保留原版地图/碰撞、进出方向、到达位置、音乐、地点牌、Town Map/Save登记。歌舞厅42块、168格，12个HOP_DOWN属性不改；X=1、10楼梯上下步行，另10格向下跳落。Gold先TryStep再TryJump；BANK $4F舞场分派先普通碰撞，失败才尝试跳跃，未跳恢复E=1；$66共享碰撞允许HOP_DOWN普通通行，$43起跳/落地守卫共用十格精确表。
- 浅葱港和枯叶港的Gold环境为ROUTE，室外标志设1；保留枯叶侧封闭、原有跨区交通边界。Warp检测器及其表从$41迁$44，地图头描述表也迁$44，保留BANK感知调用。存档结构未改。正式清理相对407C的运行文件仅改公共版号及其canonical注释；内部候选标签作为稳定符号保留。

## 审计与负向验证

先前维护测试基线仍引用旧地图及Warp计数，专项通过不能保证总门禁通过；本轮累计修正当前维护合同、动态未注册ID故障注入、Gold边界、地点牌及Town Map/Save登记，并将六组地图工具加入现行门禁。Gold map宏电话服务字段不是Fly许可；环境须按ROUTE/TOWN核对。歌舞厅专项从原版碰撞属性推导实际楼梯通行，负向验证强制跳跃、墙/楼梯替换、错误宽高、反向跳跃、危险落点、普通移动优先顺序及失败E值。历史候选的已执行检查及历史冰雪通路旧断言失败详见 `REF407B_MAINTENANCE_TEST_SYNC.md` 与 `REF407C_DANCE_THEATER_STAIRS.md`；不得混作本次正式版实机证据，不删减旧测试。

实际环境：GOLD_SOURCE_ROOT、JOHTO_GOLD_SOURCE 指向独立Gold参考目录，CRYSTAL_SOURCE_ROOT 指向独立Crystal目录。运行命令：

```sh
python tools/validate_current_project.py --gold-root "$GOLD_SOURCE_ROOT" --diagnose --timeout-seconds 120 --jobs 4
python -m pytest -q tools/tests/test_ref402a_ecruteak.py tools/tests/test_ref403a_olivine.py tools/tests/test_ref404a_cianwood.py tools/tests/test_ref405a_mahogany.py tools/tests/test_ref406a_blackthorn.py tools/tests/test_ref407a_park_contest.py
```

专项六文件59 passed（含舞场20项，19项负向）。现行总门禁结果：65/65源码门禁通过，0失败/超时；Gold边界224张、0错误、27条既有review notes；当前维护110文件6组中5组通过（1333 passed、49 skipped、8 subtests passed）；第6组另行排除未来版号全门禁集成用例重跑，153 passed、1 deselected。原第6组因未来版号集成用例内嵌全源码门禁超过120秒超时（退出124），总门禁进程因此非零退出；该用例未获得完整结果，未判定为断言错误。合计1486项通过、49跳过、8子测试通过、1项集成超时未完成；不宣称全套pytest通过。用户可用--timeout-seconds 600复核完整维护集。

## MAP及设备边界

随包红版MAP由导出记录标为REF-407C，ROM0 SLACK=$0045（69B），$41=413B、$42=259B、$43=289B、$44=14397B、$4F=14137B、$66=1031B；ROM容量2MiB，当前使用1278525B。无正式407 MAP、ROM或owner-build fingerprint；不将旧MAP复制进正式源码补丁。ROM0下限64B，用户本机重新构建Red/Blue/TEST Red/TEST Blue并核对MAP。未编译、链接或实机，不推定用户完成逐项验收。最小复测：22张有入口的室内图进出及回程、歌舞厅双楼梯上下与10处跳落、墙壁拒绝/落地、两港环境及跨区封闭、普通公园两门、捕虫大会与废弃住宅不可进入、Town Map/Save/Continue及旧档。历史冰雪通路断言和地点牌合并/重复弹牌保留待办。

## 模式A双提交

01 当前407C→最终407，03 正式401→同一最终407，互斥二选一。02 从最终状态反向隔离工具（tools、5份离线source_contract.json及文档），保留全部运行ASM、BLK及角色格BIN。先 `git apply --check`，应用01或03；再检查并应用02，核对、提交功能；`git apply -R --check` 后 `git apply -R` 恢复02，核对权限、提交工具。用户自行Commit/Push。补丁以Git二进制及完整Blob索引制作，自动导出附件不入补丁。01/03两路线正反向回放均通过；02隔离及反向恢复均通过，最终4367文件SHA-256和Git执行位一致。功能77路径、工具/文档68路径（累计145路径）；清理增量11路径。
