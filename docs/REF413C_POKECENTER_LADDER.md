# REF-413C — 宝可梦中心原版爬梯行为

## 原版依据
参考包 Gold `engine/overworld/player_movement.asm` 的 `.CheckTile/.warps`：DOOR、STAIRCASE、CAVE 强制向下走；LADDER 不强制走。`engine/overworld/tile_events.asm`：LADDER 为即时 Warp，非方向地毯。12家1F和2F源碰撞均为 LADDER；所有1F楼梯左下格 (0,7)，联盟 (0,13)，上、右格均为 FLOOR。

## 变更
- 413B 自定义 `JohtoCenterArrival413` 的 D_UP 移除；原通用即时 Warp 模式2、原楼梯坐标、保存来源与动态回程保持不变。只有二楼三处通信房 DOOR 仍 D_DOWN 步出；通信房地毯保持原规则。地图数244、静态Warp835、58连接、51地标不变。
- 413B 白银山/联盟1F旧移动mask在楼梯格为0；取消强制移动后若直接使用旧mask会困在楼梯格。复用 `JohtoCenterStairApproach413`（边界及人物碰撞后调用）精确允许进入/离开四条有向边，离开仅 UP/RIGHT 至原版地板，不开放其他墙、门和碰撞。现有2F角色表已允许从梯格向上/右离开。
- ROM0未新增指令或数据（等长版号）；保存结构、资源、事件不改。地图和资源仍沿用413B，旧MAP不得作为本版链接证明。
- 原版资源审计、13个梯格无强制步出专项、12家一楼9056个全坐标/方向例（普通/TEST）、8872个二楼移动/触发例、72个来源与回程例。全量pytest和实机仍须独立验证。

## 实机验收
Red/Blue/TEST 编译及新MAP；检查ROM0≥64B和413B既有BANK风险。进入楼梯换层后应停在楼梯格（无自动步出），松键停留、长按朝边界不重复Warp，向上/右离开，再踩入返回原中心。尤其白银山/联盟；在楼梯格和通信室存读档后复测。TEST三房DOOR返回仍自动向下，普通版三门保持封闭；回归洞穴梯、百货楼梯、治疗、PC和旧地图。无RGBDS/实机环境，不宣称构建或实机通过。
