# REF-381D — 真实连接格式、稳定ID与候选登记数据

## 基线

重新从干净REF-380导出树重放已交付381C全量补丁；正式HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，分支常规功能备份。未取得用户新工作区/ROM/MAP，不推定381C已安装。Crystal为独立已上传源码；无独立Gold。不编译/链接、不Commit/Push。

## 实现范围

`REF381D_connections.asm` 与正式380 Route27地图同在$54。真实格式34B Route27双连接Header保留原New Bark west数据，east→Route26为源偏移420、WRAM43、12行、目标宽10、Y+90、X0、视图指针wOverworldMap+17。23B Route26 west→Route27为源37、WRAM768、9行、目标宽40、Y$A6(-90)、X79、视图指针+86。近指针同Bank，复用Route27脚本、文本、地图/对象；Route26同Bank镜像是运行重映射字节。额外540B原始布局用于独立原始源描述符，不混用运行布局。

准备四组3B Header描述符、四组7B原始源描述符、四组7B运行描述符、9条5B方向Warp和2条5B连接登记数据。保留原始15个对象的ordinal及6个未接入出口。门房稳定ID223保留在Crystal追加段，不修改Gold冻结计数222、旧ID、活动槽表。候选数据并未加入任何活动注册表，也未替换实际Route27 Header；仍88张活动图、264方向Warp、54直接连接，27东封闭。未来活动时必须用正确的连接Header并删除冗余的旧候选布局与Header/复制登记表。

`REF381D_abi.asm` 位于$55，从wCurMap/wCurRegion/wCurLocalMapID读取并映射稳定ID至私有profile，从wYCoord/wXCoord/wPlayerDirection装载同Bank调用参数；E输出、保留BC/D/HL（callab外层本身会覆盖B/HL）。非Johto/非runtime/不属于本家族返回拒绝。移动仅几何分类，Warp仍须实际匹配对象，不提供Surf、跳崖动画、回程或实际活动授权。

## 空间与验证

旧正式380实际MAP：ROM0 70B、$42 511B、$43 3248B、$54 6155B、$55空。381D版号与381C同长，ROM0仍静态预计69B，无新增ROM0或WRAM/SRAM。$54新增段1276B（上限$600），预计4879B余量；$55本地ASM子集大小模型4059B，保留原$1000汇编断言（仅37B模型余量，下一版不能继续无审查地往此段堆积）；$42/$43未变。实际链接与MAP尚未取得，估算不表示链接成功。

现行源审计保留活动入口引用拦截，明确更新门房稳定ID规则（原始Crystal冻结资源合同不变）；验证完整Header、同Bank指针、视口条带、原始/运行布局、所有候选登记数据。错误注入覆盖源布局错用、Warp ordinal、长度、Y偏移、WRAM目标、同Bank断言。状态包装逐格四方向对照381C局部策略，检查非法身份、状态输入和寄存器保留；该ASM子集模型不是完整CPU/PPU或ROM实测。

## 后续

需完成真实注册及公共选择器、实际移动/连接/Warp路由、自动出门步、Surf上下岸/菜单恢复、跳崖、骑车、Fly/地图浏览、地名、音乐、存档及六个门房外部出口保护；按实际活动合同更新门禁后再开放。下一阶段不重复资源预检，优先真实入口接线；先解决$55容量及共享ABI。用户最小复测仅版号、启动/读档、27东仍封闭、旧地图及技能正常；用户构建后提供MAP。380G最终瀑布实机仍未获得反馈。NPC、剧情、道具、训练师、遭遇、战斗返回后置。

## 本轮实际执行

`CRYSTAL_SOURCE_ROOT=/tmp/refcrystal/pokecrystal-master python -m pytest -q tools/tests/test_ref381a_route26_stage.py tools/tests/test_ref381b_route26_runtime.py tools/tests/test_ref381c_route26_policy.py`：56 passed。

`CRYSTAL_SOURCE_ROOT=/tmp/refcrystal/pokecrystal-master python tools/validate_current_project.py --diagnose --timeout-seconds 180`：第一次版本标记检查拒绝未同步的canonical注释，修正同一版本文件后完整复跑；28/28源码审计、4组维护测试均通过，200+233+324+315=1072 passed、13 skipped、0 failed、0 timeout。未运行全部历史专项，未链接ROM或设备测试。
