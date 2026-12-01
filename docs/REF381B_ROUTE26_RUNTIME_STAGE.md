# REF-381B — 26号道路家族运行格式候选（仍未激活）

## 基线和范围

实际源ZIP是干净REF-380@的导出（分支常规功能备份，HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，不含.git）。重新解压，逐字节重放已交付381A增量；未收到用户新Worktree，不能声称已应用381A。开发增量从重放的381A开始、全量从原始380开始。继续使用独立 `pokecrystal-master.zip`，无独立Gold源码；不编译、链接、Commit、Push。与381A的原始冻结合同保持分离，未修改原图、旧行为或自动导出项目要求。

## 地图和共享资源

| 地图 | 稳定ID | 运行块数 | 原版Warp | 候选图集 |
|---|---:|---:|---:|---|
| Route26 | 192 | 540 | 3 | JOHTO_PILOT |
| Route26HealHouse | 194 | 16 | 2 | JOHTO_ROUTE27_HOUSE |
| DayOfWeekSiblingsHouse | 195 | 16（共享） | 2 | JOHTO_ROUTE27_HOUSE |
| VictoryRoadGate | 未分配（223仍是候选） | 90 | 8 | JOHTO_PARK_GATE（仅图集复用候选） |

26号道路12个原版$06 metatile复用380已追加的$91梯阶块，其他块字节不变；检查实际使用的8x8 tile图形、metatile、色号而非直接假设数字相等。两间住宅的布局/角色字节完全相同（House1），共享646 B布局内的16 B及2584 B角色内的64 B；各自的Warp目标序号保持独立。门房源11个使用metatile（含border）和23个使用tile的图形、palette slot均与现有Park Gate图集相同；独立验证原版使用的GRAY、RED、GREEN、WATER四组实际RGB5。South Gate虽然图形匹配但palette assignment不匹配，不复用。不能因为图集相同而继承Park Gate专用阈值、Warp/自行车等逻辑。

4个12 B Header仍是db 0 connections、15个原版对象保留原序号（零基目标ordinal），无事件/NPC；原始角色编码0..19沿用380，COUNTER=20。局部函数用私有profile 0..3、B=Y、C=X查询全部原版角色；越界/无效profile返回WALL，保留BC/DE/HL。此ABI为局部同Bank查询，不能直接跨bank以A/carry作为结果；后续公用dispatch需明确使用callab可保留的结果寄存器。原版47个HOP角色（其中1个HOP_DOWN_LEFT）对应48条方向起跳，验证中间WALL和两格落地点（30 FLOOR、10 TALL_GRASS、8 HOP_DOWN）。门房六个未接入外部Warp的独立判定 helper 对原坐标返回carry，保留原始对象/角色，待C接入外部封闭和公用Warp守卫；目前没有全局调用，整张地图不可进入。

## 连接预检（非活动Header）

原版偏移东-45、西+45（block单位）。采用现有active seam coverage几何公式和原版逐格角色，评估完整三列邻图条带。以下源偏移以目标runtime布局开始为0，WRAM偏移以wOverworldMap为0，均以字节计。

| 方向 | 源偏移 | WRAM偏移 | 行数 | 模型可见邻图格 | 保守可站立/水面姿势数 |
|---|---:|---:|---:|---:|---:|
| Route27 EAST→Route26 | 420 | 43 | 12 | 27 | 771 |
| Route26 WEST→Route27 | 37 | 768 | 9 | 18 | 1358 |

Route27东条带包含Route26源第42..53块行，不能只取9个本图高度行；Route26西条带复制Route27第0..8块行的最右三列，目的第48..56块行。源/WRAM范围均合法（缓冲分别690/960 B <1300）。保守视口使用现行5行与X奇数额外列模型，枚举所有指定原版角色候选姿势并核对有效邻图数据，未模拟屏幕滚动或CPU/PPU。无实际连接头、同Bank镜像、移动/靠岸/技能或可达性验收；C须审查短图→长图的额外preview、两侧原版接缝的陆地/梯阶/水面及实际入口可返性，不能只套用若叶镇的4行水面守卫。门房223未分配，确认现有扩展ID最高222且223仍为空活动槽；实际分配、地名/地图浏览/音乐/存档合同待激活。

## ROM空间及门禁

旧正式380 Red MAP显示ROM0 70 B、$42 511 B、$54 6155 B、$55空Bank。本轮仅新增ROMX BANK[$55]候选段，硬性≤$1000，代码/646 B布局/2584 B角色/48 B头/76 B对象/跳崖表和helper静态估计低于4 KiB。没有增加ROM0、WRAM或SRAM数据，381B版号与381A同长，ROM0仍静态预计69 B；旧MAP不是新链接证据。$42/$54不新增内容；四张图未登记源/运行描述符，须在激活时重新计算。实际新MAP由用户构建后核验。当前活动图88、方向Warp264、直接连接54维持不变。

在现行门禁登记 `tools/johto_route26_381b_runtime.py` 与对应测试，复用380的 strict_2bpp、原始源审计与ASM子集测试模型，未改动原380行为。新门禁检查真正INCBIN、Header、对象表、分支与Bank预算声明，拒绝提前从活动代码引用候选符号。测试逐格执行局部ASM（非完整CPU模拟），核验2648原版角色、越界、非法profile、门房坐标与保留寄存器；注入错误remap、尺寸、连接、Warp序号、边界、关闭出口、闭合helper和Bank、提前引用等。未新增任何版号白名单。381A源门禁继续独立运行，未来激活必须明确改变冻结的非活动合同，不得绕过现行检查。

## 设备验收边界

未运行ROM。用户最小复测：显示REF-381B@、正常启动与已有存档、27号道路东仍封闭、原有若叶镇/都城瀑布/公园门房等行为未退化；提供实际MAP核对ROM0≥64 B、$55候选段、$42/$54等剩余空间。381B不能进入26号道路或新住宅/门房，不要求用户测试尚未接入的地图。事件、NPC、道具、训练师、遭遇及城都战斗返回继续后置。380G最终瀑布设备反馈未取得。

## 本轮实际测试记录

`CRYSTAL_SOURCE_ROOT=/tmp/refcrystal/pokecrystal-master python -m pytest -q tools/tests/test_ref381b_route26_runtime.py tools/tests/test_ref381a_route26_stage.py tools/tests/test_ref380a_route27_stage.py tools/tests/test_ref374_current_tool_gate.py`：首次61通过、2个setup error（旧子集模型只接受独立行的INCBIN标签；新代码调整标签到独立行，并未放宽任何判定）；复跑63/63通过，包括独立Crystal对照及新helper逐格源指令模型。

`CRYSTAL_SOURCE_ROOT=/tmp/refcrystal/pokecrystal-master python tools/validate_current_project.py --diagnose --timeout-seconds 180`：28/28真实源码审计通过；4组pytest分别200、233、324、284通过，总1041 passed、13 skipped、0失败、0超时。未提供独立Gold源码；跳过项不能冒充通过。既有地图激活合同仍为88/264/54。源码结果不表示ROM链接或实机验收。
