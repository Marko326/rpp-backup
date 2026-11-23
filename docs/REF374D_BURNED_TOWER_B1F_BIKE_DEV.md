# REF-374D@ / BIKE-01 — 烧焦塔 B1F 合法地面自行车（开发候选）

## 开发目的及 Gold 依据

- `pokegold_1.01/data/maps/maps.asm`：`BurnedTowerB1F` 是 `TILESET_CAVE, CAVE`，烧焦塔 `BurnedTower1F` 是 `TILESET_TOWER, DUNGEON`。Gold 的 `engine/events/overworld.asm::BikeFunction.CheckEnvironment` 允许 `CAVE`，但对脚下地形权限低 4 位要求 `FLOOR_TILE`。
- RPP 原 `home/rom0_relief_349.asm::IsBikeRidingAllowed` 只认若干专用图块与特殊 ID，`JOHTO_BURNED_TOWER_B1F` 没有专门允许分支；不可直接把其图块集加入全局白名单，因为会允许在墙、跳崖、楼梯等位置新上车。
- 现有 `maps/johto_pilot/BurnedTowerB1F.gold_roles.bin` 固定为 20×18、360 格，且 `JohtoBurnedTowerB1FGetRoleAtBC` 已为地面碰撞和怪力使用：`role0=FLOOR`、`role5=LADDER`、`role6=UP_WALL`、`role7=WALL`；共有 178 个 role0 格，其余 182 格均非 FLOOR（含跳崖/墙/楼梯）。这是角色表静态格数，不是 178 个经手机逐格验证的安全上车地点。

## 本轮改动

1. `home/rom0_relief_349.asm` 在城都稳定地图 ID 分流阶段加入**仅 B1F** 分支。已有骑车状态 `wWalkBikeSurfState=1` 时沿用现有洞穴入图策略；尚未骑车时，调用 ROMX 的 `JohtoBurnedTowerB1FBikeFloorAllowed374D`。不把 `JOHTO_BURNED_TOWER_1F` 加入许可表。
2. `data/johto_burned_tower/REF348_b1f_runtime.asm` 增加最小只读守卫：确认运行地图、城都地区、B1F 身份，使用当前玩家 Y/X 调已有 Gold 角色表，**仅角色值 0** 才以 Carry=1 返回。其他格和其他地图 Carry=0，不更改角色表、Warp、跳崖、洞口、怪力或旧存档。
3. `data/game_version.asm` `REF-374C@` → `REF-374D@`；新增独立静态审计脚本，并注册到 `tools/validate_current_project.py` 旧历史版号门禁之前。代码完全放在已有 ROMX 段，不新增 BANK0 代码。

## 前一轮视觉议题保留

本轮继续复核 `69695.png`／`69696.png`：黑暗洞穴未照亮状态使用 `wMapPalOffset=12` 的独立 BG 暗／OBJ 普通亮策略；碎岩石是 OBJ，洞口地毯是 BG。两张图片无法可靠确认同一出入口、相同时段与 Flash 状态，且当前 5 个 Dark Cave Warp 的地图 `.blk`、洞口所用图块色类与 Gold 来源一致；没有找到足以安全修改 BG 颜色的定位证据。**未修改洞口色板、碎岩石精灵、岩山隧道、Flash、Warp**。`VIS-DARK-01/02` 继续待复现，不标记“已修好”。

## 静态验证／故障注入

- `python tools/johto_burned_tower_bike_374d_audit.py --root . --gold-root /.../pokegold_1.01`：9 组合同检查，通过；额外 6 个故障注入被同一脚本挡下（误开放 1F、绕过脚下角色、错误角色查找、允许楼梯、地图 ID 放松、B1F 无条件放行）。
- `python tools/asm_symbol_preflight.py`：PASS，2,135 份 ASM 文件静态本地标签预检。
- `python tools/johto_table_assert_preflight.py --root .`：PASS，70 地图 3 张活跃表的 280／70／70 字节验证。
- `python tools/johto_warp_field_entry_gate.py --root .`：PASS，168 条 Warp／场地技能入口。
- REF-373O、REF-374A、REF-374B、REF-374C 四条本轮相关旧专项：PASS。为了让新的开发版号能继续执行原有行为检查，仅把各脚本已经冻结的开发版号允许集由 C 扩到 D，未弱化源级断言。
- `python -m pytest -q tools/tests/test_johto_burned_tower_1f_347.py tools/tests/test_johto_burned_tower_video_fix_347.py`：10 PASS／2 FAIL。两项失败是旧验收固定 62/63/64 张地图和 164 路线计数，当前实际是 70 地图、192 条路线；这些旧测试仍需专门维护，未为本轮修改强行改成绿色。
- `python tools/validate_current_project.py --gold-root /.../pokegold_1.01 --skip-pytest`：前 8 道检查通过，随后因 Ice Path 1F 旧门禁还要求 `REF-369@` 停止；并不等于整个统一审计通过。
- `python tools/johto_gate_music_bike_audit.py --project . --gold-root /.../pokegold_1.01`：576 项计数，旧检查 2 个失败（旧 compact `$f4` 门房 ID 掩码／Gold GATE ID 白名单）。在未修改 REF-374C 文档态运行同一命令，**两个失败及输出逐字节相同**；本轮新增的 B1F 分流不会变成 `.allowed` 白名单。
- 上述 2 项旧烧焦塔 pytest 失败也在 REF-374C 文档态同样存在（10 PASS／2 FAIL）。这两项是旧固定计数条件，仍需另立旧门禁治理；不把它们认作本轮新增缺陷，亦不自动认定完全无风险。

静态检查**不代表**新 ROM 已编译／链接，也不代表 60FPS 手机行为已验收。未改 Bank0 代码，不等于能推断 ROM0、ROMX 实际空间余量。

## 最小手机复测与保留事项

- Gold B1F 的实际可达普通地板：背包使用自行车、SELECT 快捷自行车，以及下车／再上车均正常。
- 同层楼梯、跳崖、墙旁或异常地形上不能**新**上车；正常向各方向走、跳崖和梯子仍生效；从 1F 进入 B1F 后骑车状态不造成画面或玩家位置异常。
- **烧焦塔 1F** 仍禁止骑车；黑暗洞穴、冰之通路及普通道路骑车不回归。
- 挖洞／离洞绳 8 地图、Route41 漩涡、Waterfall、月见山广场碎岩与 B2F 已落石延迟继续在 TODO，不混入本开发补丁。

本轮为开发阶段（未获设备验收），只交一个 ZIP 及两份互斥 `.patch`；不生成正式提交日志，不编译 ROM、不 Commit/Push。
