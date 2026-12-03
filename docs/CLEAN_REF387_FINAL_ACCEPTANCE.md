# CLEAN REF-387@ — 喇叭芽之塔三层正式收口验收

## 基线与提交边界

- 用户上传干净REF-386.zip，分支 `常规功能备份`，实际HEAD `e8d320ad656ed2f359dc33b4278a8ccc5363a8a4`，附386 MAP及历史提交记录。清理增量采用手机选定导出 `REF-387B.patch`（110文件）。从386源码应用后重新生成二进制全索引差异，与手机导出逐段完全一致；相比已交付387B仅 `engine/johto_pilot_runtime.asm` 的Route31门分派JR→JP不同，完整保留。选定导出不证明其余工作区无修改。
- 模式A，功能45文件（含20个直接运行引用的塔楼资源/运行文件），工具67文件，累计112文件。运行文件与实际手机387B一致，仅正式版号改变。候选A/B说明合并，不重命名已有运行符号、文件路径及审计接口。
- 01当前387B→完整387，03干净386→完整387，两份互斥。02完整387→仅功能；第一笔功能后反向恢复02，第二笔工具仍为REF-387@。

## 原版地图及运行合同

| 楼层 | 稳定ID | 活动槽 | 块尺寸 | 地面/墙/楼梯/地毯 |
|---|---:|---:|---|---|
| 1F | 116 | 109 | 10×8 | 181/134/3/2 |
| 2F | 166 | 110 | 10×8 | 160/156/4/0 |
| 3F | 167 | 111 | 10×8 | 113/206/1/0 |

- Gold优先，Crystal独立核对；总112活动地图、342方向Warp、58连接、51地标。桔梗市(23,5)门及(23,6)安全落点；1F地毯(9,15)/(10,15)；1F/2F三组楼梯(6,4)/(2,6)/(17,3)，2F/3F楼梯(10,14)。注册Warp、站在Warp标志重建，楼梯到达站定。禁骑、Dig/Rope返回(23,6)，无水、跳崖、暗洞效果。GSC塔楼音乐（旧音乐模式Pokemon Tower替代）、DAY调色板、三层地点牌、既有地标6及存读档。底图、红点、Fly点和存档布局不变。
- 摇柱10个原版tile各5帧，帧序0,1,2,3,4,3,2,1；每帧16时隙（10写入、6空闲），128相位/80次完整16B写入。原PNG与冻结2bpp逐字节对照，直接ROM读取而非VRAM读校验，使用既有计数器；地图/菜单重载复位，地图加载、战斗、BG传输、VBK0、STAT及LY双重保护。

## 固定BANK及长跳转

- 386 MAP中$35余8B；塔楼浏览记录12B、索引3B、名称13B合计28B，原方案超20B。55B Warp Destination Helpers迁$5C，保留$37长度断言，ROM0唯一外部入口 `LoadDestinationWarpPosition` 以 `jpba ReconstructDestinationWarpPosition` 调用，宏动态BANK(label)，函数仅访问WRAM，原函数和调用均不变。估算$35余35B、$5C余13481B（含96B塔楼调色板）；$5D新增塔楼运行/资源。正式版号恢复原长度，ROM0估算70B，旧MAP不能代替新链接结果。
- 用户手机的 `JohtoPilotGateDoorWarpMatched` Route31分支JR→JP是必要修正：使用原ASM预检指令长度函数核算从该分支下一指令至局部目标跨度139B，超出JR +127范围。既有预检只覆盖指定ROMX片段，未覆盖这条分支；专项审计新增长跳转约束，并以恢复旧JR做负向验证。不得将源码预检解释为全面链接检查。

## 本轮实际执行及错误注入

```sh
RPP_MAP_REFERENCE_ROOT=/tmp/check387ref CRYSTAL_SOURCE_ROOT=/tmp/check387ref/crystal GOLD_SOURCE_ROOT=/tmp/check387ref/gold PYTHONDONTWRITEBYTECODE=1 python tools/validate_current_project.py --diagnose --timeout-seconds 240 --gold-root /tmp/check387ref/gold
RPP_MAP_REFERENCE_ROOT=/tmp/check387ref PYTHONDONTWRITEBYTECODE=1 python -m pytest -q tools/tests/test_ref387a_sprout_tower.py
```

- 现行43/43源码检查通过；89个测试文件、5/5组全部通过，235+209+347+367+209=1367项通过、8项子测试通过，无失败、跳过或超时。总门禁开始后新增Route31长跳转负例，最后一组已纳入；另以最终检查器直接复跑塔楼强制审计和27项专项，均通过。

- 27项塔楼专项通过：960格3840方向，三层各两周期（768相位480次完整16B写入），11方向Warp及落点，11种不安全动画条件、4种动画/坐标/写回负例，4种银行/长度/远调用负例，1种长跳转负例。错误注入确认文本实际变化且检查拒绝。旧387A检查未比较共享登记表的固定BANK增长；增加独立助手容量/远调用合同，后续地图必须核对旧MAP全部受影响固定BANK。源码模型非真实CPU/PPU执行。
- 全局58连接源/WRAM/视野审计、112活动地图边界、Warp/Field Moves及地点牌/存档、ASM局部标签及支持片段预检纳入现行门禁。未运行全部历史冻结测试。
- 三份补丁正反向回放，完整目标树及文件权限、SHA-256核对；工具隔离不撤销任何直接运行引用资源。

## 未验收及用户最小复测

- 用户提出正式清理并正面评价本轮进展，但未提供387B新MAP及逐项设备结果；未自行编译、链接、生成MAP或Commit/Push。新MAP须确认ROM0≥64B及$35/$5C实际余量。382 Party OAM/WRAM生命周期风险独立保留。
- 实机：桔梗市进出、全部楼梯往返及防重复Warp、三层摇柱连续动画与START菜单恢复、禁骑、Dig/Rope、三层地点牌/音乐/Save/Continue、Route31原门及普通关都Warp。未取得实机或PPU证据前不宣称通过。
- NPC、僧侣战斗、小银剧情、Flash奖励、道具及遭遇后置。
