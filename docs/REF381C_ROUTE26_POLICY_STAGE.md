# REF-381C — 移动、接缝、Warp 候选判定（非活动）

## 基线与边界

重新从已核实干净REF-380导出树重放已交付381B全量补丁，得到381B增量前置；正式HEAD `35096bc5a7b6010649b5e722a06c93b78e8e5a4f`，分支常规功能备份。没有新的用户Worktree、MAP或ROM；未确认已安装381B。独立Crystal来源为已提供pokecrystal-master；未提供独立Gold源码。不编译或链接ROM、不Commit/Push。

## 实现

`data/johto_route26_stage/REF381C_policy.asm` 同ROMX $55，复用381B角色与门房关闭出口表。`JohtoRoute26CandidateStep381C` 输入A私有profile、B=Y/C=X/D=方向，E返回0地面、1阻挡、2水面；保留BC/D/HL。检查源和目标、坐标界限、UP_WALL方向，区分梯阶、草丛和跳崖起跳格，三个道路门仅UP进入，门房六个外部出口从源和目标均禁止。普通门房地毯走动与DOWN碰撞退出分离；此函数不执行Warp、Surf或跳崖动画。

`JohtoRoute27EastSeam381C`/`JohtoRoute26WestSeam381C` 按原版18格返回E，27 y=0..17与26 y=90..107对应；1 FLOOR+2 LADDER→陆地，7 WATER→水面，其他8格阻挡。全部字节范围验证，西向减90不会下溢。实际调用者还须检查源地图及X边界、活动注册及连接、Surf状态；候选函数不授权实际地图切换。

`JohtoRoute26CandidateWarpMode381C` 对原版3个道路门UP返回E=2，4个住宅地毯和2个门房南地毯DOWN返回E=1，其他包括6个未接入门房出口均返回E=0 deny。必须在真实匹配Warp对象后调用，未来适配公共模式语义及路由登记，不可把E=0误当普通fallback。道路门到达后的自动下移、地毯边界碰撞退出及实际目标坐标仍需接线。门房未分配稳定ID；私有profile不是固定ID。

保留381A/B原始资源和四张闭合候选Header、88张活动地图、264方向Warp、54直接连接。没有改变原27号道路东封闭边界。正式380 MAP的ROM0 70B，381A增加版号1B，381C与B同长，因此仍静态估计69B。新增策略位于$55，保留候选段≤$1000汇编断言；无ROM0新增运行代码、无WRAM/SRAM布局变化。实际链接容量必须由用户新MAP核对。

## 门禁与未完成项

扩展原381B现行审计的ROMX段合同、接缝角色表校验和候选符号引用拦截，保留原有未激活保护。将新增专项测试登记到现行总门禁；复用380的ASM子集解释器，新增SUB指令支持，不改变原有检查。四图2648个角色×4方向=10592次移动判定，另10592次Warp模式判定及512次接缝行检查，验证BC/D/HL等；测试负向修改接缝角色、减法偏移、门房封闭及方向，确保回归会被识别。实际指令模型不是ROM/完整CPU模拟。

下一候选仍需实际同Bank连接镜像和连接头（东12行、西9行）、稳定ID、活动槽、源与运行描述符、Warp路由、共享入口跨Bank ABI（callab覆盖A/B/HL，需状态包装）、Surf上下岸、跳崖、骑车、Fly、音乐、地点牌、存读档；完整检查再开放。原有候选函数尚无全局调用，不能宣称四图可玩。NPC、事件、道具、训练师、野生遇敌及战斗返回后置。380G瀑布设备反馈仍待取得。

用户最小复测：版号REF-381C@、启动/旧存档、27东仍封闭、原有地图与技能无回归；构建后提供实际MAP（ROM0≥64 B、$55候选段）。尚未要求测试不可进入的新地图。

## 本轮实际测试

`CRYSTAL_SOURCE_ROOT=/tmp/refcrystal/pokecrystal-master python -m pytest -q tools/tests/test_ref381c_route26_policy.py tools/tests/test_ref381b_route26_runtime.py tools/tests/test_ref381a_route26_stage.py`：39 passed（包含新增负向注入）。

`CRYSTAL_SOURCE_ROOT=/tmp/refcrystal/pokecrystal-master python tools/validate_current_project.py --diagnose --timeout-seconds 180`：现行源码审计及四组维护测试通过；详见本轮交付回复。
