# REF-376D@ 潮旋统一执行与 Gold 海水动画

## 基线和证据

正式基线 REF-375@ `fccc6d636eb66c309aa4d817f42cbebc16d1bb00`，分支常规功能备份。开发起点由用户 376A 导出、376B 和 376C 补丁重建；用户 376C 录像证实能运行，但尚未提供实际 376C Worktree 或 MAP。两次潮旋操作是独立场景，不能解释成连续操作。队伍菜单成功后通行已解除而图案残留；直接使用立即提交画面，Gold 则等待 SFX_SURF 后提交画面。

## 运行时变更

- `JohtoWhirlpoolParty376A` 只登记 1-based 队伍序号，沿用标准 START 尾退出路径。完成步进输入边界只在 Route41 读取 $CD55，校验范围并消费一次；再次验证 Surf、目标块及队伍序号。旧 trade OT scratch 在交易流程中复用，既有 ClearVariablesOnEnterMap 清零包含此地址；不挪动 WRAM、SRAM 布局。$CC94 与菜单 OAM 缓冲重叠，未采用。无需迁移 Bank $03 初始化器。
- A 键询问与队伍入口共用 `JohtoWhirlpoolExecute376D`；在地图显示原版文字，通过 Text3_DrakesDeception 安全关闭文字；准备 $07->$36 和 WRAM 视图，等待旧音效、播放 Gold SFX_SURF 并等待，最后 RedrawMapView。没有固定秒数延时。仍使用城都临时免徽章规则。
- Route40、Route41、Cianwood 的 JOHTO_PILOT atlas 使用 13 槽 x 8 tick 调度：Gold 水纹四帧、CGB 花朵两帧、潮旋四 quadrant 各四帧，水 palette color0 按 0/1/2/1 变化。PNG 与 Gold 1.01 字节相同；沿用 RPP 水色基准而非全局替换 Gold palette。只在安全 VBlank 窗提交单 tile，颜色经现有 palette buffer 和 writer。非目标图、菜单、战斗、淡入淡出恢复基础配色。实际速度与原版接近程度需手机检验。
- 保持 376B 九方向接缝、376C Move Names $2A、地图 .blk、碰撞、事件、Warp 和 SRAM；无 BANK0 新指令。新代码使用已有 ROMX 段，旧 A MAP 仅作容量估算，需新的实际 MAP。

## 验收

运行 `python tools/validate_current_project.py --gold-root <Gold 1.01>`，含原版资源比对、场地技能顺序、菜单生命周期、VRAM/调色暂存、边框和接缝审计。未自行汇编或链接。手机分别验证两入口、音效后消除、No/无资格、移动、重入恢复、三图水纹和水色、菜单战斗无污染、其他场地技能及地图接缝。未验收不得正式清理或 Commit/Push。
