# REF-374P 擂钵山 Warp 触发修复（开发候选）

## 实测问题
REF-374O 用户反馈：擂钵山的几处内层山洞入口、楼梯无法进入。此前通过了地图/碰撞/Warp 数据的静态检查，但实际进入动作没有被验证，不能判定游戏功能已经通过验收。

## 根因（源码调用链）
1. `home/overworld.asm::CheckWarpsNoCollision` 先匹配坐标；有 `E=2` 才直接进入 `.northGoldStepOnDoor -> WarpFound1`。
2. 旧 `JohtoPilotGateDoorWarpMatched` 对擂钵山内部阶梯只返回 `E=0`。
3. `data/warp_tile_ids.asm` 的 `JohtoDarkCaveWarpTileIDs: db $ff` 没有通用即时传送图块，这本来用于防止洞内地毯和其他场景误触发。因此这些楼梯即使对象和目的地已登记，也不会启动传送。
4. 旧 REF-374N/O 专项没断言上述 **真正到 WarpFound1 的控制流**，存在测试盲点。

## 修改
- 对精准匹配原版 Warp 对象的 1FOutside / 1FInside / 2F / B1F 内部洞口或楼梯返回 `E=2`；原本向下出口地毯保持 `E=1`，继续按 DOWN 碰撞离开。
- 未改碰撞坐标、原版路由、浮水、瀑布、跳崖、Bank0、图块通用列表和其他洞穴。
- 在统一静态入口优先加入 `tools/johto_mortar_warp_activation_374p_audit.py`，覆盖直接传送、向下地毯隔离及故障注入。

## 验收限制
本补丁没有执行 RGBDS 编译，也没有设备验收。必须在手机中确认四组外侧↔内侧和四组 B1F/2F 往返，并确认三类 DOWN 地毯不自动回传。静态 PASS 不是实际能传送的保证。
