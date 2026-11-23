> **已被 REF-374H 的实机失败与 ABI 修复取代。** REF-374G 的源码检查无法证明入洞来源保存成功，原 C 寄存器传参被 Bankswitch 覆盖；不要把 REF-374G 视为已验证可使用的 Dig／离洞绳版本。

# REF-374G@｜ESCAPE-01 已开放八张地图的 Dig／离洞绳安全回程（开发候选）

## 任务边界

从 REF-374F@ 继续，针对 **桐树林 1 张、联合洞穴 1F/B1F/B2F 3 张、呆呆兽之井 B1F/B2F 2 张、烧焦塔 1F/B1F 2 张**接入 Dig 与离洞绳。Gold/RPP 原有 Kanto、城都黑暗洞穴、冰之通路逻辑不重写。当前仍是开发态，未编译 ROM、未手机验收、未提交或推送。

## 源码接线

- `engine/johto_pilot_runtime.asm::JohtoPilotResolveRegisteredWarp` 在源稳定 ID (`C`)、目标稳定 ID (`[HL]`) 均有效、且尚未更新当前地图前，远调用 `JohtoEscapeRememberOutdoorSource374G`，保存/还原调用方 `BC/HL`。检查 *实际* 注册 Warp，不能凭 `wLastMap` 推断城都来源；所有城都地图共享 `$FC`。
- `engine/items/items.asm::CanUseEscapeRope` 在旧 Dark Cave/Ice Path 分支之后，对这八张地图按稳定 ID 查有效存档入口；不只添加 tileset 白名单。Dig 与道具共用 `ItemUseEscapeRope` 的原始许可与消耗/动画路径。
- `engine/fly_town_map_helpers.asm::TryLoadSpecialFlyWarpData` 在 ITEM 设置了 `wd732` bit3 的真实特殊传送路径上，根据相同来源做室外安全落点；若数据在“使用”和“传送”间不再有效，`SoftReset` 防止错误落到最后治疗中心。
- 新增 `engine/johto_escape_374g.asm`，独立浮动 ROMX，**不向 ROM0 或保存结构申请新字节**；`main.asm` 注册，游戏标签 `REF-374G@`。

## 来源和返回地面（X,Y 均为 8×8 坐标）

| 地图群 | 从哪个注册入口进入 | Dig/绳返回的安全 FLOOR |
|---|---|---|
| 桐树林 | 桧皮镇方向 IlexForestAzaleaGate | 桧皮镇 `(3,10)` |
| 桐树林 | 34号道路方向 Route34IlexForestGate | 34号道路 `(13,36)` |
| 联合洞穴三层 | Route32 洞口 | 32号道路 `(6,80)` |
| 联合洞穴三层 | Route33 洞口 | 33号道路 `(11,10)` |
| 联合洞穴三层 | 阿露福遗迹北口 warp #3 | 遗迹外部 `(6,20)` |
| 联合洞穴三层 | 阿露福遗迹南口 warp #4 | 遗迹外部 `(6,28)` |
| 呆呆兽之井两层 | 桧皮镇原洞口 | 桧皮镇 `(31,8)` |
| 烧焦塔两层 | 圆朱市原塔门 | 圆朱市 `(5,6)` |

桐树林从门房进入时最终安全返回到其一端的室外地面（而不是把 Dig 直接落在门房地毯）。联合洞穴遗迹外围两个独立口**不能合并**。有角色表/blocked mask 的 5 个非遗迹落点已经进行角色 `0`（可通行）核查；Route32 及遗迹北/南两落点来自已登记的室外出洞自动下迈合同，尚未做手机回归。

## 保存位和旧存档

全部使用原已存在且未被运行代码引用的事件占位位，按原有 ordinal **更名但不增减/重排事件**：`EVENT_916` (D84F bit6) + `EVENT_9B0` (D850 bit0) 作为两段来源签名，`EVENT_9B9..9BF` (D851 bit1..7) 用于联合洞穴 3 位（四种来源）、桐树林 2 位（两种来源）、井 1 位、塔 1 位。单个地图群写自己的 bit mask，保留同字节其他群，绝不改写海双子岛/冰之通路/飞翔/急冻鸟已占用的 D852–D855。无 WRAM/SRAM 布局变化。

只有用户从有效室外入口新进入后才会置入双签名及对应入口码；从内部楼梯/落洞返回不覆盖。旧存档若停在洞中、未经过新版有记录的入口，或来源位为 0／非法值，会禁止 Dig／离洞绳，不消耗道具；先正常从室外重新入洞。由于保留位来自旧存档空闲位，不能宣称对蓄意篡改的存档提供密码学保证，来源校验是运行级保护，不是加密。

## 静态审计与真实验收边界

- `tools/johto_escape_374g_audit.py`：八图 ID、9 个保存位、两个有效性标记、四类入洞源、遗迹双口、分区位掩码、Dig/绳共用许可、特殊 Warp 防回退、8 份安全落点表、隔离旧 Dark Cave/Ice Path 与 Kanto、角色表安全落点。
- `tools/tests/test_johto_escape_374g.py`：新增正向+10 类负向篡改拦截；注册到统一入口最前列，旧 `REF-374F/E/D` 专项仅允许新开发版号，不放松行为断言。
- 待设备测试：4 类地图群各使用道具与 Dig；联合洞穴三个楼层及四个入口往返/存档重载，井 B2F、烧焦塔落洞进入 B1F，未记录旧 SAV 提示拒绝；检查不消耗被拒物品、有效使用消耗一根绳，Kanto/黑暗洞穴/冰之通路仍正常。
- 待用户 Termux RGBDS 0.5.2 构建 Red/Blue/TEST Red/TEST Blue ROM/MAP，核对 ROM0≥64B 与新增浮动 ROMX 空间；**此处静态测试不证明能够汇编或在设备运行**。

## 保留事项

城都 Fly 左右轴、月见山广场碎岩、B2F 已落石首帧延迟不改；WHIRL-01（Route41 四处漩涡）继续列为下一功能项，Waterfall 和 Headbutt 不纳入本版。本轮遵守项目要求：开发阶段单 ZIP、仅两份互斥 `.patch`；不生成正式提交日志，不自主 Commit/Push。
