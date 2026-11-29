# CLEAN REF-379@ — 龙之穴 R2 正式收口

## 基线、范围与用户验收
- 正式基线 REF-378.zip：分支常规功能备份，HEAD `e58d714f0c85872b814d96f0162ba94cef271d48`，干净源码。本轮以其加已交付 `REF379C_crystal_dragons_den_R2.zip` 的02全量补丁精确重建用户已应用的379C候选；用户提供379C红版 MAP 并明确反馈实机未见问题、要求清理。未收到完整新的工作区导出；若用户另有未导出本地改动，应先核对应用检查。不得把临时 Git tree 哈希冒充用户提交。
- 正式收口仅修改 `data/game_version.asm` 的 canonical/DB 和维护文档；保留候选全部游戏行为及原版审计资源。合并此前 A/B/C 候选说明，保留历史资源合同与必要的标签名，避免破坏真实引用。模式 A 两笔提交：01 379C→正式379 与03 干净378→正式379 二选一；02 完整→仅功能，第一笔后反向恢复工具/文档。冻结审计 JSON 属工具合同，地图及图形源属于功能。无 AI 编译、链接、用户 Git Commit/Push。
- 用户总体确认实机未发现问题；并未逐项提供独立测试记录，不虚构逐项实机 PASS。前期379B地图亦获用户正面反馈。原有玩法不重复开发。NPC、道具、问答、迷你龙、训练师、剧情、钓鱼及野生遇敌明确延期；城都战斗返回继续待办。

## 最终物理合同
| 地图 | ID / 活动槽 | 尺寸（blocks） | 资源、环境 |
|---|---|---|---|
| DragonsDen1F | 100 / 82 | 5×9 | Gold/Crystal 相同，CAVE，边框$09，NITE，180角色格 |
| DragonsDenB1F | 101 / 83 | 20×18 | Crystal JOHTO 地形，边框$71，CAVE/NITE，1440角色格，416 WATER、35 BUOY、1 WHIRLPOOL、4 HEADBUTT_TREE |
| DragonShrine | 222 / 84 | 5×5 | Crystal LAB/INDOOR/NITE，边框$00，100角色格，无事件 |

- Gold 1.01 两层原始块共405 B、逐格角色1620 B；保留原版对照块、角色、SHA-256 和 Warp 合同。Crystal B1F 相比 Gold 9个区块变化，1F与烟墨市原入口不变；B1F/祠堂使用各自96图块紧凑图集（ID42/43），图形/块/色号独立映射，固定1536 B GFX，浮动 ROMX。原 Gold 地图不被覆盖。
- 既有三对 Warp：烟墨市(20,1)↔1F(3,5)；同图楼梯(3,3)↔(5,13)；1F(5,15)↔B1F(20,3)。Crystal 新增 B1F(19,29)→祠堂(4,9)，祠堂(4,9)/(5,9)两个 DOWN 地毯均回 B1F 门并向下步出至(19,30)。源原版一基 ordinal 转实际零基，地毯/楼梯到达停留，城镇/B1F CAVE 到达下移，有限边界 fail closed。85活动图、257方向 Warp；ROMX 5字节记录查表比较真实表尾，拒绝未登记路由，避免8位计数溢出。
- B1F/1F 固定夜色，原 Dragon's Den 音乐及地标40；地点牌分别1F/B1F，祠堂显示 Dragon Shrine 无楼层，存档公共地标归龙之穴。沿用 Surf/Whirlpool/水面动画、有限碰撞、浮标、树阻挡、骑车规则与单入口 Dig/Rope 返回烟墨市(20,2)。漩涡(10,20)复用 $07→$36 清除、自动反转、安全 VBlank；不新增 Flash visit 或剧情/徽章条件。祠堂禁止自行车/Fly/Surf/Flash/Dig/Rope。原项目队伍技能资格保持不变。无新增 WRAM/SRAM。

## 检查与防回归
- A阶段冻结 Gold 资源及封路合同；B阶段接入六方向 Warp 后同步运行时/审计；C阶段新增水晶图形及祠堂，原先8位 Warp 数和固定地图表长度不能表示实际新增内容，必须同步表尾查找、稳定槽位、地点/存档与技能审计。保留已有负向检查，不做历史脚本全面治理。
- `tools/johto_dragons_den_379a_stage.py` 现行审计独立读取 Gold，按 `CRYSTAL_SOURCE_ROOT` 对照 Crystal 地图块、图形/映射、原始逐格碰撞、Warp；无 Crystal 路径只能验证冻结合同。`tools/tests/test_ref379a_dragons_den_stage.py` 覆盖资源篡改、manifest、缺登记/路由、城市入口、Surf/Whirlpool/逃脱/地毯分派、祠堂回程及8位计数回归。现行总入口还检查全活动图接缝、视野、Warp/Field Moves、地名、表长度、ASM 局部符号。静态语义不证明所有 CPU/屏幕路径、实机动画或新链接。
- 历史开发记录（非本轮重跑）：A 26源码/968 pytest；B 26源码/974 pytest；C 26源码/976 pytest；各另6子测试。未跑全历史套件；按 REF-378 收口原则保留历史合同及缺真实图鉴/基础属性数据待办，不伪造数据。

## 容量与最小复测
- 用户本次提供实际 REF-379C Red MAP 摘要：总剩余965.7 KB，ROM0 $00 67 B，ROMX $42 2 B；对比基准为 REF-347，并非上一候选，不能把 -56.9 KB 全算为龙之穴。本轮仅缩短版本字符串1 B，正式版 ROM0 预计68 B，需实际新链接证实；$42 不再追加描述符，下一次增图前另行处理。旧导出 REF-378 真 MAP 76 B 仍原样保留，不冒充新 MAP。
- 用户正式构建后最小复测：显示 REF-379、启动/读档、真实 Red MAP ROM0 ≥64 B，$42 合法链接。严格 MAP 身份/指纹须由真实构建记录，不能从摘要伪造；无需重新跑完已验收的龙之穴路线，若出现实际异常再修复。

## 正式 REF-379 本轮真实验证
- `CRYSTAL_SOURCE_ROOT=/mnt/data/c379/pokecrystal-master PYTHONDONTWRITEBYTECODE=1 python tools/validate_current_project.py --gold-root /mnt/data/g379 --jobs 4 --timeout-seconds 180`：实际退出0，26/26源码、64个测试文件四组（207、235、297、237）合计976 pytest passed、6 subtests passed，0失败、0跳过、0超时；含仅修改版本的嵌套未来版源码门禁。全活动地图接缝几何/可达视野检查无错误；Gold边框门禁85图、26共同图集、142 Cherrygrove Surf视野，0错误、27 review notes（非全面实机视觉保证）。未重新运行全历史套件。
- `python tools/johto_rom0_space_preflight.py --root . --require-fresh-map`：实际退出1；旧导出缺 `patches/RPP_MAP_版本说明.md` 及用户真实构建指纹，不能通过正式379严格新鲜度验证。普通源码门禁明确 PASS_STATIC_ONLY，不替代真实链接。用户379C MAP摘要67 B符合安全线，本轮不伪造正式版MAP或重写旧构建证据。
