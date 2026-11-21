# RPP 一、二代招式总表与获取规划底稿

**用途：** 把招式身份、战斗数据、学习来源、TM/HM机器槽位、宝可梦兼容性、地图效果分开整理，作为后续机器分配和二代衔接的决策底稿。

**本轮范围：** 只读分析 `REF-371(1).zip`、`pokered-master.zip`、`pokegold_1.01.zip`；不改游戏代码、不决定最终TM/HM分配、不处理碎岩实现。

## 1. 核心结论

- Gold 原版共有 **251 个招式**：一代 165 个，二代新增 86 个。
- RPP 普通招式表有 **254 个编号（$01–$FE）**，按招式身份对应 Gold 251 中的 **184 个**（一代161、二代23；`FAINT_ATTACK` 对应 RPP `FEINT_ATTACK`）。
- RPP 缺少 Gold 的 **67 个**招式身份：一代4个、二代新增63个。
- RPP 另有 **70 个**不在 Gold 251 中的普通招式（后世招式/项目自定义）。
- RPP 独立扩展表有 **40 个槽位**：Power Whip、Play Rough 两个有名称，其余38个是占位；不能把占位算成已分配的正式招式。
- RPP 有 **208 只宝可梦**的兼容性表；机器兼容为55槽（7字节，含1个空位），Tutor 1–16 为2字节；Tutor 17–32 的稀疏兼容表目前为空。
- `FEATURES.md` 明确说明 RPP 的宝可梦招式池参考 XY/ORAS、并非原版逐只复刻；所以不建议把 Red/Gold 的兼容表整张覆盖进来。

### 已对齐的二代招式（23项）

- `FLAME_WHEEL`、`AEROBLAST`、`FAINT_ATTACK`（RPP `FEINT_ATTACK`）、`SLUDGE_BOMB`、`MUD_SLAP`、`ICY_WIND`、`OUTRAGE`、`GIGA_DRAIN`、`SPARK`、`STEEL_WING`、`SACRED_FIRE`、`DYNAMICPUNCH`、`MEGAHORN`、`DRAGONBREATH`、`IRON_TAIL`、`METAL_CLAW`、`CROSS_CHOP`、`TWISTER`、`CRUNCH`、`EXTREMESPEED`、`ANCIENTPOWER`、`SHADOW_BALL`、`WHIRLPOOL`

### 缺失招式概要

- 一代缺4项：`RAZOR_WIND`、`ROLLING_KICK`、`BARRAGE`、`SHARPEN`。
- 二代新增缺63项，详见“缺失招式”表。`ROCK_SMASH` 尚无 RPP 招式身份；`WHIRLPOOL` 已有战斗招式身份但未检出地图入口；`WATERFALL` 是一代战斗招式，RPP也未检出对应地图入口。

## 2. 规划原则

1. **先锁定招式身份，不先改机器。** Gold招式编号、RPP招式编号不一致；不能把Gold编号直接写进RPP。
2. **机器槽位与兼容性分开审。** RPP `tmlearn` 存的是TM/HM槽位位标记；只改 `data/tms.asm` 的招式映射，不会自动改变哪些宝可梦能学。
3. **获取方式与地图效果分开。** 一招可以来自升级、TM/HM或Tutor；地图效果应按宝可梦是否掌握该招式来判断，不应依赖它来自哪个机器。
4. **先维持50 TM + 5 HM。** Gold有50 TM + 7 HM；RPP扩HM到7会增加兼容位并涉及资料布局/读取逻辑，先不扩。
5. **二代新增招式不要全塞进TM。** 先挑少量通用招式；签名招式/稀有招式优先考虑Tutor或升级习得。Tutor 12–16目前有兼容位可用，17–32先不启用。
6. **剧情奖励按机器槽位追踪。** TM11、TM36走道馆奖励表；TM50由2号道路博士助手奖励并复用 `EVENT_GOT_HM05`；这些不能只改招式表。
7. **关东/城都共用一份机器表。** 当前 RPP 只有一套 `data/tms.asm`，建议同一个TM物品在两个地区始终教同一招式；地区差异放到Tutor或升级学习。

## 3. 一、二代招式总表（251项）

下表包含Gold招式身份、Red是否有、RPP身份/编号、同编号占用者、两版战斗数值、RPP等级习得数量、TM/HM/Tutor来源及建议。RPP战斗数据按招式常量顺序匹配；`data/moves.asm`首字段是旧动画兼容ID，不是招式身份。

| 世代 | Gold ID | 英文标识 | 中文参考名 | Red | RPP身份 | RPP ID | RPP同编号占用 | Gold属性/威力/命中/PP | RPP属性/威力/命中/PP | RPP升级物种数 | RPP TM/HM槽位（兼容数） | RPP Tutor槽位（兼容数） | Gold机器 | Red机器 | 地图状态 | 建议获取定位 | 备注 |
|---|---:|---|---|---|---|---|---|---|---|---:|---|---|---|---|---|---|---|
| 一代 | $01 | POUND | 拍击 | 有 | 有 | $01 | POUND | NORMAL/40/100/35 | NORMAL/40/100/35 | 18 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $02 | KARATE_CHOP | 空手劈 | 有 | 有 | $02 | KARATE_CHOP | FIGHTING/50/100/25 | FIGHTING/50/100/25 | 5 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $03 | DOUBLESLAP | 连环巴掌 | 有 | 有 | $03 | DOUBLESLAP | NORMAL/15/85/10 | NORMAL/15/85/10 | 14 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $04 | COMET_PUNCH | 连续拳 | 有 | 有 | $04 | COMET_PUNCH | NORMAL/18/85/15 | FIGHTING/18/85/15 | 3 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $05 | MEGA_PUNCH | 百万吨重拳 | 有 | 有 | $05 | MEGA_PUNCH | NORMAL/80/85/20 | NORMAL/80/85/20 | 13 | （） | （） |  | TM01 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $06 | PAY_DAY | 聚宝功 | 有 | 有 | $06 | PAY_DAY | NORMAL/40/100/20 | NORMAL/40/100/20 | 3 | （） | （） |  | TM16 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $07 | FIRE_PUNCH | 火焰拳 | 有 | 有 | $07 | FIRE_PUNCH | FIRE/75/100/15 | FIRE/75/100/15 | 5 | （） | Tutor 10（53） | TM48 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $08 | ICE_PUNCH | 冰冻拳 | 有 | 有 | $08 | ICE_PUNCH | ICE/75/100/15 | ICE/75/100/15 | 4 | （） | Tutor 11（56） | TM33 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $09 | THUNDERPUNCH | 雷电拳 | 有 | 有 | $09 | THUNDERPUNCH | ELECTRIC/75/100/15 | ELECTRIC/75/100/15 | 6 | （） | Tutor 09（57） | TM41 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $0A | SCRATCH | 抓 | 有 | 有 | $0A | SCRATCH | NORMAL/40/100/35 | NORMAL/40/100/35 | 22 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $0B | VICEGRIP | 夹住 | 有 | 有 | $0B | VICEGRIP | NORMAL/55/100/30 | NORMAL/55/100/30 | 3 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $0C | GUILLOTINE | 断头钳 | 有 | 有 | $0C | GUILLOTINE | NORMAL/0/30/5 | NORMAL/1/30/5 | 0 | （） | （） |  |  |  | 获取渠道待定；可评估升级/Tutor，不急着进 TM |  |
| 一代 | $0D | RAZOR_WIND | 旋风刀 | 有 | 缺失 |  | SPARK | NORMAL/80/75/10 | /// | 0 | （） | （） |  | TM02 |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $0D 在 RPP 被 SPARK 占用 |
| 一代 | $0E | SWORDS_DANCE | 剑舞 | 有 | 有 | $0E | SWORDS_DANCE | NORMAL/0/100/30 | NORMAL/0/100/30 | 18 | TM03（68） | （） |  | TM03 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $0F | CUT | 居合斩 | 有 | 有 | $0F | CUT | NORMAL/50/95/30 | NORMAL/50/95/30 | 0 | HM01（53） | （） | HM01 | HM01 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | Party field menu → TryCut / UsedCut；HM01 |
| 一代 | $10 | GUST | 起风 | 有 | 有 | $10 | GUST | FLYING/40/100/35 | FLYING/40/100/35 | 12 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $11 | WING_ATTACK | 翅膀攻击 | 有 | 有 | $11 | WING_ATTACK | FLYING/60/100/35 | FLYING/60/100/35 | 14 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $12 | WHIRLWIND | 吹飞 | 有 | 有 | $12 | WHIRLWIND | NORMAL/0/100/20 | NORMAL/0/100/20 | 3 | （） | （） |  | TM04 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $13 | FLY | 飞翔 | 有 | 有 | $13 | FLY | FLYING/70/95/15 | FLYING/90/95/15 | 0 | HM02（28） | （） | HM02 | HM02 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | Party field menu → ChooseFlyDestination；HM02 |
| 一代 | $14 | BIND | 绑紧 | 有 | 有 | $14 | BIND | NORMAL/15/75/20 | NORMAL/15/85/20 | 5 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $15 | SLAM | 摔打 | 有 | 有 | $15 | SLAM | NORMAL/80/75/20 | NORMAL/80/75/20 | 17 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $16 | VINE_WHIP | 藤鞭 | 有 | 有 | $16 | VINE_WHIP | GRASS/35/100/10 | GRASS/45/100/25 | 8 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $17 | STOMP | 踩踏 | 有 | 有 | $17 | STOMP | NORMAL/65/100/20 | NORMAL/65/100/20 | 17 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $18 | DOUBLE_KICK | 二连踢 | 有 | 有 | $18 | DOUBLE_KICK | FIGHTING/30/100/30 | FIGHTING/30/100/30 | 17 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $19 | MEGA_KICK | 百万吨重踢 | 有 | 有 | $19 | MEGA_KICK | NORMAL/120/75/5 | NORMAL/120/75/5 | 6 | TM05（103） | （） |  | TM05 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $1A | JUMP_KICK | 飞踢 | 有 | 有 | $1A | JUMP_KICK | FIGHTING/70/95/25 | FIGHTING/100/95/10 | 4 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $1B | ROLLING_KICK | 回旋踢 | 有 | 缺失 |  | AURA_SPHERE | FIGHTING/60/85/15 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $1B 在 RPP 被 AURA_SPHERE 占用 |
| 一代 | $1C | SAND_ATTACK | 泼沙 | 有 | 有 | $1C | SAND_ATTACK | GROUND/0/100/15 | GROUND/0/100/15 | 15 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $1D | HEADBUTT | 头锤 | 有 | 有 | $1D | HEADBUTT | NORMAL/70/100/15 | NORMAL/70/100/15 | 15 | TM34（192） | （） | TM02 |  | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | TryHeadbutt / UseHeadbuttOW；当前 TM34 |
| 一代 | $1E | HORN_ATTACK | 角撞 | 有 | 有 | $1E | HORN_ATTACK | NORMAL/65/100/25 | NORMAL/65/100/25 | 9 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $1F | FURY_ATTACK | 连环攻击 | 有 | 有 | $1F | FURY_ATTACK | NORMAL/15/85/20 | NORMAL/15/85/20 | 16 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $20 | HORN_DRILL | 角钻 | 有 | 有 | $20 | HORN_DRILL | NORMAL/1/30/5 | NORMAL/1/30/5 | 5 | TM07（26） | （） |  | TM07 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $21 | TACKLE | 撞击 | 有 | 有 | $21 | TACKLE | NORMAL/35/95/35 | NORMAL/40/100/35 | 59 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $22 | BODY_SLAM | 泰山压顶 | 有 | 有 | $22 | BODY_SLAM | NORMAL/85/100/15 | NORMAL/85/100/15 | 19 | TM08（162） | （） |  | TM08 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $23 | WRAP | 紧束 | 有 | 有 | $23 | WRAP | NORMAL/15/85/20 | NORMAL/15/90/20 | 12 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $24 | TAKE_DOWN | 猛撞 | 有 | 有 | $24 | TAKE_DOWN | NORMAL/90/85/20 | NORMAL/90/85/20 | 25 | TM09（200） | （） |  | TM09 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $25 | THRASH | 大闹一番 | 有 | 有 | $25 | THRASH | NORMAL/90/100/20 | NORMAL/120/100/10 | 17 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $26 | DOUBLE_EDGE | 舍身冲撞 | 有 | 有 | $26 | DOUBLE_EDGE | NORMAL/120/100/15 | NORMAL/120/100/15 | 37 | TM10（199） | （） |  | TM10 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $27 | TAIL_WHIP | 摇尾巴 | 有 | 有 | $27 | TAIL_WHIP | NORMAL/0/100/30 | NORMAL/0/100/30 | 37 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $28 | POISON_STING | 毒针 | 有 | 有 | $28 | POISON_STING | POISON/15/100/35 | POISON/15/100/35 | 14 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $29 | TWINEEDLE | 双针 | 有 | 有 | $29 | TWINEEDLE | BUG/25/100/20 | BUG/25/100/20 | 1 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $2A | PIN_MISSILE | 飞弹针 | 有 | 有 | $2A | PIN_MISSILE | BUG/14/85/20 | BUG/25/95/20 | 6 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $2B | LEER | 瞪眼 | 有 | 有 | $2B | LEER | NORMAL/0/100/30 | NORMAL/0/100/30 | 52 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $2C | BITE | 咬住 | 有 | 有 | $2C | BITE | DARK/60/100/25 | DARK/60/100/25 | 40 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $2D | GROWL | 叫声 | 有 | 有 | $2D | GROWL | NORMAL/0/100/40 | NORMAL/0/100/40 | 53 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $2E | ROAR | 吼叫 | 有 | 有 | $2E | ROAR | NORMAL/0/100/20 | NORMAL/0/100/20 | 6 | （） | （） | TM05 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $2F | SING | 唱歌 | 有 | 有 | $2F | SING | NORMAL/0/55/15 | NORMAL/0/55/15 | 14 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $30 | SUPERSONIC | 超音波 | 有 | 有 | $30 | SUPERSONIC | NORMAL/0/55/20 | NORMAL/0/55/20 | 20 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $31 | SONICBOOM | 音爆 | 有 | 有 | $31 | SONICBOOM | NORMAL/20/90/20 | NORMAL/1/90/20 | 10 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $32 | DISABLE | 定身法 | 有 | 有 | $32 | DISABLE | NORMAL/0/55/20 | NORMAL/0/100/20 | 23 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $33 | ACID | 溶解液 | 有 | 有 | $33 | ACID | POISON/40/100/30 | POISON/40/100/30 | 11 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $34 | EMBER | 火花 | 有 | 有 | $34 | EMBER | FIRE/40/100/25 | FIRE/40/100/25 | 18 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $35 | FLAMETHROWER | 喷射火焰 | 有 | 有 | $35 | FLAMETHROWER | FIRE/95/100/15 | FIRE/90/100/15 | 18 | TM37（68） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $36 | MIST | 白雾 | 有 | 有 | $36 | MIST | ICE/0/100/30 | ICE/0/100/30 | 23 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $37 | WATER_GUN | 水枪 | 有 | 有 | $37 | WATER_GUN | WATER/40/100/25 | WATER/40/100/25 | 24 | （） | （） |  | TM12 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $38 | HYDRO_PUMP | 水炮 | 有 | 有 | $38 | HYDRO_PUMP | WATER/120/80/5 | WATER/110/80/5 | 25 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $39 | SURF | 冲浪 | 有 | 有 | $39 | SURF | WATER/95/100/15 | WATER/90/100/15 | 0 | HM03（63） | Tutor 04（3） | HM03 | HM03 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | TrySurf；HM03；另有 Tutor 04 特例 |
| 一代 | $3A | ICE_BEAM | 冰冻光束 | 有 | 有 | $3A | ICE_BEAM | ICE/95/100/10 | ICE/90/100/10 | 7 | TM13（84） | （） |  | TM13 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $3B | BLIZZARD | 暴风雪 | 有 | 有 | $3B | BLIZZARD | ICE/120/70/5 | ICE/110/70/5 | 6 | TM14（84） | （） | TM14 | TM14 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $3C | PSYBEAM | 幻象光线 | 有 | 有 | $3C | PSYBEAM | PSYCHIC_TYPE/65/100/20 | PSYCHIC/65/100/20 | 19 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $3D | BUBBLEBEAM | 泡沫光线 | 有 | 有 | $3D | BUBBLEBEAM | WATER/65/100/20 | WATER/65/100/20 | 21 | （） | （） |  | TM11 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $3E | AURORA_BEAM | 极光束 | 有 | 有 | $3E | AURORA_BEAM | ICE/65/100/20 | ICE/65/100/20 | 9 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $3F | HYPER_BEAM | 破坏光线 | 有 | 有 | $3F | HYPER_BEAM | NORMAL/150/90/5 | NORMAL/150/90/5 | 8 | TM15（117） | （） | TM15 | TM15 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $40 | PECK | 啄 | 有 | 有 | $40 | PECK | FLYING/35/100/35 | FLYING/35/100/35 | 14 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $41 | DRILL_PECK | 啄钻 | 有 | 有 | $41 | DRILL_PECK | FLYING/80/100/20 | FLYING/80/100/20 | 11 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $42 | SUBMISSION | 地狱滚动 | 有 | 有 | $42 | SUBMISSION | FIGHTING/80/80/25 | FIGHTING/80/80/25 | 6 | TM17（89） | （） |  | TM17 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $43 | LOW_KICK | 踢倒 | 有 | 有 | $43 | LOW_KICK | FIGHTING/50/90/20 | FIGHTING/50/100/20 | 20 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $44 | COUNTER | 双倍奉还 | 有 | 有 | $44 | COUNTER | FIGHTING/1/100/20 | FIGHTING/1/100/20 | 21 | TM18（103） | （） |  | TM18 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $45 | SEISMIC_TOSS | 地球上投 | 有 | 有 | $45 | SEISMIC_TOSS | FIGHTING/1/100/20 | FIGHTING/1/100/20 | 11 | TM19（93） | （） |  | TM19 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $46 | STRENGTH | 怪力 | 有 | 有 | $46 | STRENGTH | NORMAL/80/100/15 | NORMAL/80/100/15 | 0 | HM04（117） | （） | HM04 | HM04 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | HandleBoulderInteraction / PrintStrengthTxt；HM04 |
| 一代 | $47 | ABSORB | 吸取 | 有 | 有 | $47 | ABSORB | GRASS/20/100/20 | GRASS/20/100/25 | 11 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $48 | MEGA_DRAIN | 超级吸取 | 有 | 有 | $48 | MEGA_DRAIN | GRASS/40/100/10 | GRASS/40/100/15 | 9 | （） | （） |  | TM21 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $49 | LEECH_SEED | 寄生种子 | 有 | 有 | $49 | LEECH_SEED | GRASS/0/90/10 | GRASS/0/90/10 | 7 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $4A | GROWTH | 生长 | 有 | 有 | $4A | GROWTH | NORMAL/0/100/40 | NORMAL/0/100/20 | 22 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $4B | RAZOR_LEAF | 飞叶快刀 | 有 | 有 | $4B | RAZOR_LEAF | GRASS/55/95/25 | GRASS/55/95/25 | 7 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $4C | SOLARBEAM | 日光束 | 有 | 有 | $4C | SOLARBEAM | GRASS/120/100/10 | GRASS/200/100/10 | 9 | TM22（63） | （） | TM22 | TM22 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $4D | POISONPOWDER | 毒粉 | 有 | 有 | $4D | POISONPOWDER | POISON/0/75/35 | POISON/0/75/35 | 18 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $4E | STUN_SPORE | 麻痹粉 | 有 | 有 | $4E | STUN_SPORE | GRASS/0/75/30 | GRASS/0/75/30 | 16 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $4F | SLEEP_POWDER | 催眠粉 | 有 | 有 | $4F | SLEEP_POWDER | GRASS/0/75/15 | GRASS/0/75/15 | 15 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $50 | PETAL_DANCE | 花瓣舞 | 有 | 有 | $50 | PETAL_DANCE | GRASS/70/100/20 | GRASS/120/100/10 | 8 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $51 | STRING_SHOT | 吐丝 | 有 | 有 | $51 | STRING_SHOT | BUG/0/95/40 | BUG/0/95/40 | 6 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $52 | DRAGON_RAGE | 龙之怒 | 有 | 有 | $52 | DRAGON_RAGE | DRAGON/40/100/10 | DRAGON/1/100/10 | 9 | （） | （） |  | TM23 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $53 | FIRE_SPIN | 火焰旋涡 | 有 | 有 | $53 | FIRE_SPIN | FIRE/15/70/15 | FIRE/35/85/15 | 17 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $54 | THUNDERSHOCK | 电击 | 有 | 有 | $54 | THUNDERSHOCK | ELECTRIC/40/100/30 | ELECTRIC/40/100/30 | 13 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $55 | THUNDERBOLT | 十万伏特 | 有 | 有 | $55 | THUNDERBOLT | ELECTRIC/95/100/15 | ELECTRIC/90/100/15 | 6 | TM24（77） | （） |  | TM24 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $56 | THUNDER_WAVE | 电磁波 | 有 | 有 | $56 | THUNDER_WAVE | ELECTRIC/0/100/20 | ELECTRIC/0/90/20 | 15 | TM45（60） | （） |  | TM45 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $57 | THUNDER | 打雷 | 有 | 有 | $57 | THUNDER | ELECTRIC/120/70/10 | ELECTRIC/110/70/10 | 15 | TM25（74） | （） | TM25 | TM25 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $58 | ROCK_THROW | 落石 | 有 | 有 | $58 | ROCK_THROW | ROCK/50/90/15 | ROCK/50/90/15 | 12 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $59 | EARTHQUAKE | 地震 | 有 | 有 | $59 | EARTHQUAKE | GROUND/100/100/10 | GROUND/100/100/10 | 16 | TM26（71） | （） | TM26 | TM26 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $5A | FISSURE | 地裂 | 有 | 有 | $5A | FISSURE | GROUND/1/30/5 | GROUND/1/30/5 | 0 | TM27（70） | （） |  | TM27 |  | 获取渠道待定；可评估升级/Tutor，不急着进 TM |  |
| 一代 | $5B | DIG | 挖洞 | 有 | 有 | $5B | DIG | GROUND/60/100/10 | GROUND/80/100/10 | 8 | TM28（81） | （） | TM28 | TM28 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | Party field menu .dig → Escape Rope behavior；当前 TM28 |
| 一代 | $5C | TOXIC | 剧毒 | 有 | 有 | $5C | TOXIC | POISON/0/85/10 | POISON/0/90/10 | 23 | TM06（202） | （） | TM06 | TM06 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $5D | CONFUSION | 念力 | 有 | 有 | $5D | CONFUSION | PSYCHIC_TYPE/50/100/25 | PSYCHIC/50/100/25 | 26 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $5E | PSYCHIC_M | 精神强念 | 有 | 有 | $5E | PSYCHIC_M | PSYCHIC_TYPE/90/100/10 | PSYCHIC/90/100/10 | 26 | TM29（64） | （） | TM29 | TM29 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $5F | HYPNOSIS | 催眠术 | 有 | 有 | $5F | HYPNOSIS | PSYCHIC_TYPE/0/60/20 | PSYCHIC/0/60/20 | 16 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $60 | MEDITATE | 瑜伽姿势 | 有 | 有 | $60 | MEDITATE | PSYCHIC_TYPE/0/100/40 | PSYCHIC/0/100/40 | 10 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $61 | AGILITY | 高速移动 | 有 | 有 | $61 | AGILITY | PSYCHIC_TYPE/0/100/30 | PSYCHIC/0/100/30 | 50 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $62 | QUICK_ATTACK | 电光一闪 | 有 | 有 | $62 | QUICK_ATTACK | NORMAL/40/100/30 | NORMAL/40/100/30 | 34 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $63 | RAGE | 愤怒 | 有 | 有 | $63 | RAGE | NORMAL/20/100/20 | NORMAL/20/100/20 | 18 | （） | （） |  | TM20 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $64 | TELEPORT | 瞬间移动 | 有 | 有 | $64 | TELEPORT | PSYCHIC_TYPE/0/100/20 | PSYCHIC/0/100/20 | 5 | （） | （） |  | TM30 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | Party field menu .teleport → return to last Pokémon Center |
| 一代 | $65 | NIGHT_SHADE | 黑夜魔影 | 有 | 有 | $65 | NIGHT_SHADE | GHOST/1/100/15 | GHOST/1/100/15 | 9 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $66 | MIMIC | 模仿 | 有 | 有 | $66 | MIMIC | NORMAL/0/100/10 | NORMAL/0/100/10 | 11 | TM31（192） | （） |  | TM31 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $67 | SCREECH | 刺耳声 | 有 | 有 | $67 | SCREECH | NORMAL/0/85/40 | NORMAL/0/85/40 | 33 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $68 | DOUBLE_TEAM | 影子分身 | 有 | 有 | $68 | DOUBLE_TEAM | NORMAL/0/100/15 | NORMAL/0/100/15 | 19 | TM32（202） | （） | TM32 | TM32 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $69 | RECOVER | 自我再生 | 有 | 有 | $69 | RECOVER | NORMAL/0/100/20 | NORMAL/0/100/10 | 24 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $6A | HARDEN | 变硬 | 有 | 有 | $6A | HARDEN | NORMAL/0/100/30 | NORMAL/0/100/30 | 15 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $6B | MINIMIZE | 变小 | 有 | 有 | $6B | MINIMIZE | NORMAL/0/100/20 | NORMAL/0/100/10 | 8 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $6C | SMOKESCREEN | 烟幕 | 有 | 有 | $6C | SMOKESCREEN | NORMAL/0/100/20 | NORMAL/0/100/20 | 18 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $6D | CONFUSE_RAY | 奇异之光 | 有 | 有 | $6D | CONFUSE_RAY | GHOST/0/100/10 | GHOST/0/100/10 | 28 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $6E | WITHDRAW | 缩入壳中 | 有 | 有 | $6E | WITHDRAW | WATER/0/100/40 | WATER/0/100/40 | 8 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $6F | DEFENSE_CURL | 变圆 | 有 | 有 | $6F | DEFENSE_CURL | NORMAL/0/100/40 | NORMAL/0/100/40 | 18 | （） | （） | TM40 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $70 | BARRIER | 屏障 | 有 | 有 | $70 | BARRIER | PSYCHIC_TYPE/0/100/30 | PSYCHIC/0/100/20 | 18 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $71 | LIGHT_SCREEN | 光墙 | 有 | 有 | $71 | LIGHT_SCREEN | PSYCHIC_TYPE/0/100/30 | PSYCHIC/0/100/30 | 25 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $72 | HAZE | 黑雾 | 有 | 有 | $72 | HAZE | ICE/0/100/30 | ICE/0/100/30 | 20 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $73 | REFLECT | 反射壁 | 有 | 有 | $73 | REFLECT | PSYCHIC_TYPE/0/100/20 | PSYCHIC/0/100/20 | 19 | TM33（122） | （） |  | TM33 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $74 | FOCUS_ENERGY | 聚气 | 有 | 有 | $74 | FOCUS_ENERGY | NORMAL/0/100/30 | NORMAL/0/100/30 | 40 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $75 | BIDE | 忍耐 | 有 | 有 | $75 | BIDE | NORMAL/0/100/10 | NORMAL/0/100/10 | 16 | （） | （） |  | TM34 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $76 | METRONOME | 挥指 | 有 | 有 | $76 | METRONOME | NORMAL/0/100/10 | NORMAL/0/100/10 | 10 | （） | （） |  | TM35 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $77 | MIRROR_MOVE | 鹦鹉学舌 | 有 | 有 | $77 | MIRROR_MOVE | FLYING/0/100/20 | FLYING/0/100/20 | 3 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $78 | SELFDESTRUCT | 自爆 | 有 | 有 | $78 | SELFDESTRUCT | NORMAL/200/100/5 | NORMAL/200/100/5 | 13 | （） | （） |  | TM36 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $79 | EGG_BOMB | 炸蛋 | 有 | 有 | $79 | EGG_BOMB | NORMAL/100/75/10 | NORMAL/100/90/10 | 7 | （） | （） |  | TM37 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $7A | LICK | 舌舔 | 有 | 有 | $7A | LICK | GHOST/20/100/30 | GHOST/30/100/30 | 16 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $7B | SMOG | 浊雾 | 有 | 有 | $7B | SMOG | POISON/20/70/20 | POISON/30/70/20 | 11 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $7C | SLUDGE | 污泥攻击 | 有 | 有 | $7C | SLUDGE | POISON/65/100/20 | POISON/65/100/20 | 4 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $7D | BONE_CLUB | 骨棒 | 有 | 有 | $7D | BONE_CLUB | GROUND/65/85/20 | GROUND/65/85/20 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $7E | FIRE_BLAST | 大字爆炎 | 有 | 有 | $7E | FIRE_BLAST | FIRE/120/85/5 | FIRE/110/85/5 | 14 | TM38（68） | （） | TM38 | TM38 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $7F | WATERFALL | 攀瀑 | 有 | 有 | $7F | WATERFALL | WATER/80/100/15 | WATER/80/100/15 | 5 | （） | （） | HM07 |  | 未检出地图入口 | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 | RPP 有战斗招式身份，但未检出对应野外地图入口；Gold HM07 move identity exists in RPP battle table; no RPP field-use routine found |
| 一代 | $80 | CLAMP | 贝壳夹击 | 有 | 有 | $80 | CLAMP | WATER/35/75/10 | WATER/35/85/15 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $81 | SWIFT | 高速星星 | 有 | 有 | $81 | SWIFT | NORMAL/60/100/20 | NORMAL/60/100/20 | 30 | TM39（101） | （） | TM39 | TM39 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $82 | SKULL_BASH | 火箭头锤 | 有 | 有 | $82 | SKULL_BASH | NORMAL/100/100/15 | NORMAL/130/100/10 | 3 | TM40（150） | （） |  | TM40 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $83 | SPIKE_CANNON | 尖刺加农炮 | 有 | 有 | $83 | SPIKE_CANNON | NORMAL/20/100/15 | NORMAL/20/100/15 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $84 | CONSTRICT | 缠绕 | 有 | 有 | $84 | CONSTRICT | NORMAL/10/100/35 | NORMAL/10/100/35 | 6 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $85 | AMNESIA | 瞬间失忆 | 有 | 有 | $85 | AMNESIA | PSYCHIC_TYPE/0/100/20 | PSYCHIC/0/100/20 | 32 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $86 | KINESIS | 折弯汤匙 | 有 | 有 | $86 | KINESIS | PSYCHIC_TYPE/0/80/15 | PSYCHIC/0/80/15 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $87 | SOFTBOILED | 生蛋 | 有 | 有 | $87 | SOFTBOILED | NORMAL/0/100/10 | NORMAL/0/100/10 | 6 | （） | （） |  | TM41 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | Party field menu .softboiled → use Potion-like heal |
| 一代 | $88 | HI_JUMP_KICK | 飞膝踢 | 有 | 有 | $88 | HI_JUMP_KICK | FIGHTING/85/90/20 | FIGHTING/130/90/10 | 3 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $89 | GLARE | 大蛇瞪眼 | 有 | 有 | $89 | GLARE | NORMAL/0/75/30 | NORMAL/0/100/30 | 7 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $8A | DREAM_EATER | 食梦 | 有 | 有 | $8A | DREAM_EATER | PSYCHIC_TYPE/100/100/15 | PSYCHIC/100/100/15 | 10 | TM42（45） | （） | TM42 | TM42 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $8B | POISON_GAS | 毒瓦斯 | 有 | 有 | $8B | POISON_GAS | POISON/0/55/40 | POISON/0/90/40 | 6 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $8C | BARRAGE | 投球 | 有 | 缺失 |  | BULLET_SEED | NORMAL/15/85/20 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $8C 在 RPP 被 BULLET_SEED 占用 |
| 一代 | $8D | LEECH_LIFE | 吸血 | 有 | 有 | $8D | LEECH_LIFE | BUG/20/100/15 | BUG/80/100/10 | 9 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $8E | LOVELY_KISS | 恶魔之吻 | 有 | 有 | $8E | LOVELY_KISS | NORMAL/0/75/10 | NORMAL/0/75/10 | 11 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $8F | SKY_ATTACK | 神鸟猛击 | 有 | 有 | $8F | SKY_ATTACK | FLYING/140/90/5 | FLYING/200/90/5 | 5 | （） | （） |  | TM43 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $90 | TRANSFORM | 变身 | 有 | 有 | $90 | TRANSFORM | NORMAL/0/100/10 | NORMAL/0/100/10 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $91 | BUBBLE | 泡沫 | 有 | 有 | $91 | BUBBLE | WATER/20/100/30 | WATER/40/100/30 | 13 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $92 | DIZZY_PUNCH | 迷昏拳 | 有 | 有 | $92 | DIZZY_PUNCH | NORMAL/70/100/10 | NORMAL/70/100/10 | 9 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $93 | SPORE | 蘑菇孢子 | 有 | 有 | $93 | SPORE | GRASS/0/100/15 | GRASS/0/100/15 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $94 | FLASH | 闪光 | 有 | 有 | $94 | FLASH | NORMAL/0/70/20 | NORMAL/0/100/20 | 0 | TM50（88） | （） | HM05 | HM05 | 活动 | 保留地图技能身份；获取方式与地图效果分开决定 | Party field menu .flash → JohtoFlashEligibility349；当前 TM50，不是 HM05 |
| 一代 | $95 | PSYWAVE | 精神波 | 有 | 有 | $95 | PSYWAVE | PSYCHIC_TYPE/1/80/15 | PSYCHIC/1/100/15 | 12 | TM46（72） | （） |  | TM46 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $96 | SPLASH | 蹦蹦跳 | 有 | 有 | $96 | SPLASH | NORMAL/0/100/40 | NORMAL/0/100/40 | 1 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $97 | ACID_ARMOR | 溶化 | 有 | 有 | $97 | ACID_ARMOR | POISON/0/100/40 | POISON/0/100/20 | 3 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $98 | CRABHAMMER | 螃蟹拳 | 有 | 有 | $98 | CRABHAMMER | WATER/90/85/10 | WATER/100/90/10 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $99 | EXPLOSION | 大爆炸 | 有 | 有 | $99 | EXPLOSION | NORMAL/250/100/5 | NORMAL/250/100/5 | 13 | TM47（21） | （） |  | TM47 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $9A | FURY_SWIPES | 乱抓 | 有 | 有 | $9A | FURY_SWIPES | NORMAL/18/80/15 | NORMAL/18/80/15 | 13 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $9B | BONEMERANG | 骨头回力镖 | 有 | 有 | $9B | BONEMERANG | GROUND/50/90/10 | GROUND/50/90/10 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $9C | REST | 睡觉 | 有 | 有 | $9C | REST | PSYCHIC_TYPE/0/100/10 | PSYCHIC/0/100/10 | 24 | TM44（202） | （） | TM44 | TM44 |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 一代 | $9D | ROCK_SLIDE | 岩崩 | 有 | 有 | $9D | ROCK_SLIDE | ROCK/75/90/10 | ROCK/75/90/10 | 11 | TM48（56） | （） |  | TM48 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $9E | HYPER_FANG | 必杀门牙 | 有 | 有 | $9E | HYPER_FANG | NORMAL/80/90/15 | NORMAL/80/90/15 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $9F | SHARPEN | 棱角化 | 有 | 缺失 |  | HONE_CLAWS | NORMAL/0/100/30 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $9F 在 RPP 被 HONE_CLAWS 占用 |
| 一代 | $A0 | CONVERSION | 属性转换 | 有 | 有 | $A0 | CONVERSION | NORMAL/0/100/30 | NORMAL/0/100/30 | 5 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $A1 | TRI_ATTACK | 三重攻击 | 有 | 有 | $A1 | TRI_ATTACK | NORMAL/80/100/10 | NORMAL/80/100/10 | 13 | （） | （） |  | TM49 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $A2 | SUPER_FANG | 愤怒门牙 | 有 | 有 | $A2 | SUPER_FANG | NORMAL/1/90/10 | NORMAL/1/90/10 | 7 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $A3 | SLASH | 劈开 | 有 | 有 | $A3 | SLASH | NORMAL/70/100/20 | NORMAL/70/100/20 | 18 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $A4 | SUBSTITUTE | 替身 | 有 | 有 | $A4 | SUBSTITUTE | NORMAL/0/100/10 | NORMAL/0/100/10 | 8 | （） | （） |  | TM50 |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 一代 | $A5 | STRUGGLE | 拼命 | 有 | 有 | $A5 | STRUGGLE | NORMAL/50/100/1 | UNK_TYPE/50/100/10 | 0 | （） | （） |  |  |  | 获取渠道待定；可评估升级/Tutor，不急着进 TM |  |
| 二代新增 | $A6 | SKETCH | 写生 | 无 | 缺失 |  | METAL_CLAW | NORMAL/0/100/1 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $A6 在 RPP 被 METAL_CLAW 占用 |
| 二代新增 | $A7 | TRIPLE_KICK | 三连踢 | 无 | 缺失 |  | BULLET_PUNCH | FIGHTING/10/90/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $A7 在 RPP 被 BULLET_PUNCH 占用 |
| 二代新增 | $A8 | THIEF | 小偷 | 无 | 缺失 |  | FLASH_CANNON | DARK/40/100/10 | /// | 0 | （） | （） | TM46 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $A8 在 RPP 被 FLASH_CANNON 占用 |
| 二代新增 | $A9 | SPIDER_WEB | 蛛网 | 无 | 缺失 |  | IRON_TAIL | BUG/0/100/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $A9 在 RPP 被 IRON_TAIL 占用 |
| 二代新增 | $AA | MIND_READER | 心之眼 | 无 | 缺失 |  | METEOR_MASH | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $AA 在 RPP 被 METEOR_MASH 占用 |
| 二代新增 | $AB | NIGHTMARE | 恶梦 | 无 | 缺失 |  | CRUNCH | GHOST/0/100/15 | /// | 0 | （） | （） | TM50 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $AB 在 RPP 被 CRUNCH 占用 |
| 二代新增 | $AC | FLAME_WHEEL | 火焰轮 | 无 | 有 | $C8 | DARK_PULSE | FIRE/60/100/25 | FIRE/60/100/25 | 15 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $AD | SNORE | 打鼾 | 无 | 缺失 |  | FEINT_ATTACK | NORMAL/40/100/15 | /// | 0 | （） | （） | TM13 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $AD 在 RPP 被 FEINT_ATTACK 占用 |
| 二代新增 | $AE | CURSE | 诅咒 | 无 | 缺失 |  | NIGHT_SLASH | CURSE_TYPE/0/100/10 | /// | 0 | （） | （） | TM03 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $AE 在 RPP 被 NIGHT_SLASH 占用 |
| 二代新增 | $AF | FLAIL | 抓狂 | 无 | 缺失 |  | MOONBLAST | NORMAL/1/100/15 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $AF 在 RPP 被 MOONBLAST 占用 |
| 二代新增 | $B0 | CONVERSION2 | 属性转换2 | 无 | 缺失 |  | DRAININGKISS | NORMAL/0/100/30 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B0 在 RPP 被 DRAININGKISS 占用 |
| 二代新增 | $B1 | AEROBLAST | 气旋攻击 | 无 | 有 | $F9 | DISARM_VOICE | FLYING/100/95/5 | FLYING/100/100/5 | 2 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $B2 | COTTON_SPORE | 棉孢子 | 无 | 缺失 |  | DAZZLINGLEAM | GRASS/0/85/40 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B2 在 RPP 被 DAZZLINGLEAM 占用 |
| 二代新增 | $B3 | REVERSAL | 起死回生 | 无 | 缺失 |  | DRACO_METEOR | FIGHTING/1/100/15 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B3 在 RPP 被 DRACO_METEOR 占用 |
| 二代新增 | $B4 | SPITE | 怨恨 | 无 | 缺失 |  | DRAGONBREATH | GHOST/0/100/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B4 在 RPP 被 DRAGONBREATH 占用 |
| 二代新增 | $B5 | POWDER_SNOW | 细雪 | 无 | 缺失 |  | DRAGON_CLAW | ICE/40/100/25 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B5 在 RPP 被 DRAGON_CLAW 占用 |
| 二代新增 | $B6 | PROTECT | 守住 | 无 | 缺失 |  | DRAGON_PULSE | NORMAL/0/100/10 | /// | 0 | （） | （） | TM17 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B6 在 RPP 被 DRAGON_PULSE 占用 |
| 二代新增 | $B7 | MACH_PUNCH | 音速拳 | 无 | 缺失 |  | TWISTER | FIGHTING/40/100/30 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B7 在 RPP 被 TWISTER 占用 |
| 二代新增 | $B8 | SCARY_FACE | 鬼面 | 无 | 缺失 |  | OUTRAGE | NORMAL/0/90/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $B8 在 RPP 被 OUTRAGE 占用 |
| 二代新增 | $B9 | FAINT_ATTACK | 欺诈 | 无 | 有 | $AD | SHADOW_CLAW | DARK/60/100/20 | DARK/60/100/20 | 25 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 | RPP 用 FEINT_ATTACK 表示（拼写/标识别名） |
| 二代新增 | $BA | SWEET_KISS | 天使之吻 | 无 | 缺失 |  | STEEL_WING | NORMAL/0/75/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $BA 在 RPP 被 STEEL_WING 占用 |
| 二代新增 | $BB | BELLY_DRUM | 腹鼓 | 无 | 缺失 |  | IRON_DEFENSE | NORMAL/0/100/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $BB 在 RPP 被 IRON_DEFENSE 占用 |
| 二代新增 | $BC | SLUDGE_BOMB | 污泥炸弹 | 无 | 有 | $DF | AIR_SLASH | POISON/90/100/10 | POISON/90/100/10 | 9 | （） | （） | TM36 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $BD | MUD_SLAP | 泥巴射击 | 无 | 有 | $E6 | FIRE_FANG | GROUND/20/100/10 | GROUND/20/100/10 | 35 | （） | （） | TM31 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $BE | OCTAZOOKA | 章鱼桶炮 | 无 | 缺失 |  | FLARE_BLITZ | WATER/65/85/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $BE 在 RPP 被 FLARE_BLITZ 占用 |
| 二代新增 | $BF | SPIKES | 撒菱 | 无 | 缺失 |  | BLAST_BURN | GROUND/0/100/20 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $BF 在 RPP 被 BLAST_BURN 占用 |
| 二代新增 | $C0 | ZAP_CANNON | 电磁炮 | 无 | 缺失 |  | ICE_FANG | ELECTRIC/100/50/5 | /// | 0 | （） | （） | TM07 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C0 在 RPP 被 ICE_FANG 占用 |
| 二代新增 | $C1 | FORESIGHT | 识破 | 无 | 缺失 |  | THUNDER_FANG | NORMAL/0/100/40 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C1 在 RPP 被 THUNDER_FANG 占用 |
| 二代新增 | $C2 | DESTINY_BOND | 同命 | 无 | 缺失 |  | WATER_PULSE | GHOST/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C2 在 RPP 被 WATER_PULSE 占用 |
| 二代新增 | $C3 | PERISH_SONG | 灭亡之歌 | 无 | 缺失 |  | AQUA_TAIL | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C3 在 RPP 被 AQUA_TAIL 占用 |
| 二代新增 | $C4 | ICY_WIND | 冰冻之风 | 无 | 有 | $CF | HYDRO_CANNON | ICE/55/95/15 | ICE/55/95/15 | 10 | （） | （） | TM16 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $C5 | DETECT | 看穿 | 无 | 缺失 |  | FRENZY_PLANT | FIGHTING/0/100/5 | /// | 0 | （） | （） | TM43 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C5 在 RPP 被 FRENZY_PLANT 占用 |
| 二代新增 | $C6 | BONE_RUSH | 骨棒乱打 | 无 | 缺失 |  | SUCKER_PUNCH | GROUND/25/80/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C6 在 RPP 被 SUCKER_PUNCH 占用；RPP 注释记载以 Sacred Fire 替代低使用率 Bone Rush 槽位 |
| 二代新增 | $C7 | LOCK_ON | 锁定 | 无 | 缺失 |  | SHADOW_BALL | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C7 在 RPP 被 SHADOW_BALL 占用 |
| 二代新增 | $C8 | OUTRAGE | 逆鳞 | 无 | 有 | $B8 | FLAME_WHEEL | DRAGON/90/100/15 | DRAGON/120/100/10 | 23 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $C9 | SANDSTORM | 沙暴 | 无 | 缺失 |  | HEALINGLIGHT | ROCK/0/100/10 | /// | 0 | （） | （） | TM37 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $C9 在 RPP 被 HEALINGLIGHT 占用 |
| 二代新增 | $CA | GIGA_DRAIN | 终极吸取 | 无 | 有 | $D8 | HEX | GRASS/60/100/5 | GRASS/75/100/10 | 13 | TM21（37） | （） | TM19 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $CB | ENDURE | 挺住 | 无 | 缺失 |  | SHADOW_PUNCH | NORMAL/0/100/10 | /// | 0 | （） | （） | TM20 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $CB 在 RPP 被 SHADOW_PUNCH 占用 |
| 二代新增 | $CC | CHARM | 撒娇 | 无 | 缺失 |  | AERIAL_ACE | NORMAL/0/100/20 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $CC 在 RPP 被 AERIAL_ACE 占用 |
| 二代新增 | $CD | ROLLOUT | 滚动 | 无 | 缺失 |  | ACROBATICS | ROCK/30/90/20 | /// | 0 | （） | （） | TM04 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $CD 在 RPP 被 ACROBATICS 占用 |
| 二代新增 | $CE | FALSE_SWIPE | 点到为止 | 无 | 缺失 |  | AIR_CUTTER | NORMAL/40/100/40 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $CE 在 RPP 被 AIR_CUTTER 占用 |
| 二代新增 | $CF | SWAGGER | 虚张声势 | 无 | 缺失 |  | ICY_WIND | NORMAL/0/90/15 | /// | 0 | （） | （） | TM34 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $CF 在 RPP 被 ICY_WIND 占用 |
| 二代新增 | $D0 | MILK_DRINK | 牛奶饮料 | 无 | 缺失 |  | ICE_SHARD | NORMAL/0/100/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D0 在 RPP 被 ICE_SHARD 占用 |
| 二代新增 | $D1 | SPARK | 电光 | 无 | 有 | $0D | SHEER_COLD | ELECTRIC/65/100/20 | ELECTRIC/65/100/20 | 9 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $D2 | FURY_CUTTER | 连斩 | 无 | 缺失 |  | ELECTRO_BALL | BUG/10/95/20 | /// | 0 | （） | （） | TM49 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D2 在 RPP 被 ELECTRO_BALL 占用 |
| 二代新增 | $D3 | STEEL_WING | 钢翼 | 无 | 有 | $BA | NUZZLE | STEEL/70/90/25 | STEEL/80/100/25 | 9 | TM04（32） | （） | TM47 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $D4 | MEAN_LOOK | 黑色目光 | 无 | 缺失 |  | DISCHARGE | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D4 在 RPP 被 DISCHARGE 占用 |
| 二代新增 | $D5 | ATTRACT | 迷人 | 无 | 缺失 |  | VOLT_TACKLE | NORMAL/0/100/15 | /// | 0 | （） | （） | TM45 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D5 在 RPP 被 VOLT_TACKLE 占用 |
| 二代新增 | $D6 | SLEEP_TALK | 梦话 | 无 | 缺失 |  | MUDDY_WATER | NORMAL/0/100/10 | /// | 0 | （） | （） | TM35 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D6 在 RPP 被 MUDDY_WATER 占用 |
| 二代新增 | $D7 | HEAL_BELL | 治愈铃声 | 无 | 缺失 |  | WHIRLPOOL | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D7 在 RPP 被 WHIRLPOOL 占用 |
| 二代新增 | $D8 | RETURN | 报恩 | 无 | 缺失 |  | GIGA_DRAIN | NORMAL/1/100/20 | /// | 0 | （） | （） | TM27 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D8 在 RPP 被 GIGA_DRAIN 占用 |
| 二代新增 | $D9 | PRESENT | 礼物 | 无 | 缺失 |  | ENERGY_BALL | NORMAL/1/90/15 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $D9 在 RPP 被 ENERGY_BALL 占用 |
| 二代新增 | $DA | FRUSTRATION | 迁怒 | 无 | 缺失 |  | LEAF_BLADE | NORMAL/1/100/20 | /// | 0 | （） | （） | TM21 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $DA 在 RPP 被 LEAF_BLADE 占用 |
| 二代新增 | $DB | SAFEGUARD | 神秘守护 | 无 | 缺失 |  | WOOD_HAMMER | NORMAL/0/100/25 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $DB 在 RPP 被 WOOD_HAMMER 占用 |
| 二代新增 | $DC | PAIN_SPLIT | 分担痛楚 | 无 | 缺失 |  | POISON_JAB | NORMAL/0/100/20 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $DC 在 RPP 被 POISON_JAB 占用 |
| 二代新增 | $DD | SACRED_FIRE | 神圣之火 | 无 | 有 | $F8 | GUNK_SHOT | FIRE/100/95/5 | FIRE/100/95/5 | 1 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $DE | MAGNITUDE | 震级 | 无 | 缺失 |  | POISON_FANG | GROUND/1/100/30 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $DE 在 RPP 被 POISON_FANG 占用 |
| 二代新增 | $DF | DYNAMICPUNCH | 爆裂拳 | 无 | 有 | $F2 | SLUDGE_BOMB | FIGHTING/100/50/5 | FIGHTING/100/50/5 | 7 | TM01（83） | （） | TM01 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $E0 | MEGAHORN | 超级角击 | 无 | 有 | $E2 | SILVER_WIND | BUG/120/85/10 | BUG/120/85/10 | 11 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $E1 | DRAGONBREATH | 龙息 | 无 | 有 | $B4 | BUG_BUZZ | DRAGON/60/100/20 | DRAGON/60/100/20 | 14 | TM23（33） | （） | TM24 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $E2 | BATON_PASS | 接棒 | 无 | 缺失 |  | MEGAHORN | NORMAL/0/100/40 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $E2 在 RPP 被 MEGAHORN 占用 |
| 二代新增 | $E3 | ENCORE | 再来一次 | 无 | 缺失 |  | X_SCISSOR | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $E3 在 RPP 被 X_SCISSOR 占用 |
| 二代新增 | $E4 | PURSUIT | 追打 | 无 | 缺失 |  | SIGNAL_BEAM | DARK/40/100/20 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $E4 在 RPP 被 SIGNAL_BEAM 占用 |
| 二代新增 | $E5 | RAPID_SPIN | 高速旋转 | 无 | 缺失 |  | EARTH_POWER | NORMAL/20/100/40 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $E5 在 RPP 被 EARTH_POWER 占用 |
| 二代新增 | $E6 | SWEET_SCENT | 甜甜香气 | 无 | 缺失 |  | MUD_SLAP | NORMAL/0/100/20 | /// | 0 | （） | （） | TM12 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $E6 在 RPP 被 MUD_SLAP 占用 |
| 二代新增 | $E7 | IRON_TAIL | 铁尾 | 无 | 有 | $A9 | MUD_BOMB | STEEL/100/75/15 | STEEL/100/75/15 | 11 | TM16（102） | （） | TM23 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $E8 | METAL_CLAW | 金属爪 | 无 | 有 | $A6 | EXTRASENSORY | STEEL/50/95/35 | STEEL/50/95/35 | 14 | TM20（39） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $E9 | VITAL_THROW | 借力摔 | 无 | 缺失 |  | ZEN_HEADBUTT | FIGHTING/70/100/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $E9 在 RPP 被 ZEN_HEADBUTT 占用 |
| 二代新增 | $EA | MORNING_SUN | 晨光 | 无 | 缺失 |  | PSYCHO_CUT | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $EA 在 RPP 被 PSYCHO_CUT 占用 |
| 二代新增 | $EB | SYNTHESIS | 光合作用 | 无 | 缺失 |  | HYPER_VOICE | GRASS/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $EB 在 RPP 被 HYPER_VOICE 占用 |
| 二代新增 | $EC | MOONLIGHT | 月光 | 无 | 缺失 |  | EXTREMESPEED | NORMAL/0/100/5 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $EC 在 RPP 被 EXTREMESPEED 占用 |
| 二代新增 | $ED | HIDDEN_POWER | 觉醒力量 | 无 | 缺失 |  | GIGA_IMPACT | NORMAL/1/100/15 | /// | 0 | （） | （） | TM10 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $ED 在 RPP 被 GIGA_IMPACT 占用 |
| 二代新增 | $EE | CROSS_CHOP | 十字劈 | 无 | 有 | $F4 | POWER_GEM | FIGHTING/100/80/5 | FIGHTING/100/85/5 | 6 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $EF | TWISTER | 龙卷风 | 无 | 有 | $B7 | ROCK_BLAST | DRAGON/40/100/20 | DRAGON/40/100/20 | 11 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $F0 | RAIN_DANCE | 求雨 | 无 | 缺失 |  | ROCK_POLISH | WATER/0/90/5 | /// | 0 | （） | （） | TM18 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $F0 在 RPP 被 ROCK_POLISH 占用 |
| 二代新增 | $F1 | SUNNY_DAY | 大晴天 | 无 | 缺失 |  | ROCK_TOMB | FIRE/0/90/5 | /// | 0 | （） | （） | TM11 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $F1 在 RPP 被 ROCK_TOMB 占用 |
| 二代新增 | $F2 | CRUNCH | 咬碎 | 无 | 有 | $AB | DYNAMICPUNCH | DARK/80/100/15 | DARK/80/100/15 | 25 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $F3 | MIRROR_COAT | 镜面反射 | 无 | 缺失 |  | STORM_THROW | PSYCHIC_TYPE/1/100/20 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $F3 在 RPP 被 STORM_THROW 占用 |
| 二代新增 | $F4 | PSYCH_UP | 自我暗示 | 无 | 缺失 |  | CROSS_CHOP | NORMAL/0/100/10 | /// | 0 | （） | （） | TM09 |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $F4 在 RPP 被 CROSS_CHOP 占用 |
| 二代新增 | $F5 | EXTREMESPEED | 神速 | 无 | 有 | $EC | LOW_SWEEP | NORMAL/80/100/5 | NORMAL/80/100/5 | 9 | （） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $F6 | ANCIENTPOWER | 原始之力 | 无 | 有 | $FA | HURRICANE | ROCK/60/100/5 | ROCK/60/100/5 | 38 | TM35（20） | （） |  |  |  | 已有升级习得；若要给机器，先检查是否重复强化 |  |
| 二代新增 | $F7 | SHADOW_BALL | 暗影球 | 无 | 有 | $C7 | BABYDOLLEYES | GHOST/80/100/15 | GHOST/80/100/15 | 22 | TM30（92） | （） | TM30 |  |  | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 |  |
| 二代新增 | $F8 | FUTURE_SIGHT | 预知未来 | 无 | 缺失 |  | SACRED_FIRE | PSYCHIC_TYPE/80/90/15 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $F8 在 RPP 被 SACRED_FIRE 占用 |
| 二代新增 | $F9 | ROCK_SMASH | 碎岩 | 无 | 缺失 |  | AEROBLAST | FIGHTING/20/100/15 | /// | 0 | （） | （） | TM08 |  | 未实现招式身份 | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $F9 在 RPP 被 AEROBLAST 占用；RPP 未定义此招式；Rock Smash 仍在 TODO；No ROCK_SMASH constant or RPP field-use routine found; TODO marks Rock Smash deferred |
| 二代新增 | $FA | WHIRLPOOL | 漩涡 | 无 | 有 | $D7 | ANCIENTPOWER | WATER/15/70/15 | WATER/35/85/15 | 9 | （） | （） | HM06 |  | 未检出地图入口 | Gold TM/HM 候选；需单独审核 RPP 兼容表与奖励/文本 | RPP 有战斗招式身份，但未检出对应野外地图入口；Gold HM06 move identity exists in RPP battle table; no RPP field-use routine found |
| 二代新增 | $FB | BEAT_UP | 围攻 | 无 | 缺失 |  | DIVE | DARK/10/100/10 | /// | 0 | （） | （） |  |  |  | 先决定是否补招式身份；暂不分配 TM/Tutor | RPP 普通招式表未找到该 Gold 招式身份；不可只改 TM 表来补；Gold 同编号 $FB 在 RPP 被 DIVE 占用 |

## 4. Gold / Red / RPP 的 TM/HM 槽位对照

兼容比例分母：Red 151只、Gold 251只、RPP 208只；绝对数量不能直接横比。

| 槽位 | Gold招式 | Gold兼容数/比例 | Red招式 | Red兼容数/比例 | RPP当前招式 | RPP兼容数/比例 | RPP来源注释/地点 | 对照结论 | 直接引用文件 | 风险提示 |
|---|---|---:|---|---:|---|---:|---|---|---|---|
| TM01 | DYNAMICPUNCH | 81/0.323 | MEGA_PUNCH | 48/0.318 | DYNAMICPUNCH | 83/0.399 | Safari Zone | Gold/RPP相同 | data/mapObjects/SafariZoneEast.asm；data/mart_inventories.asm；data/tm_prices.asm；engine/items/items.asm；engine/items/tm_prices.asm；engine/menu/bag_pockets.asm；engine/menu/item_descriptions.asm；home.asm；home/rom0_relief_349.asm；scripts/SilphCo2F.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM02 | HEADBUTT | 173/0.689 | RAZOR_WIND | 17/0.113 | DRAGON_CLAW | 11/0.053 | Rocket Hideout, Celadon Dept | RPP使用Gold未收录招式 | data/mapObjects/RocketHideout4.asm；data/martInventories/celadon_2.asm；data/mart_inventories.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM03 | CURSE | 242/0.964 | SWORDS_DANCE | 28/0.185 | SWORDS_DANCE | 68/0.327 | Silph Co | 不同，但RPP招式在Gold招式表中 | data/mapObjects/SilphCo7F.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM04 | ROLLOUT | 64/0.255 | WHIRLWIND | 17/0.113 | STEEL_WING | 32/0.154 | Route 4 | 不同，但RPP招式在Gold招式表中 | data/mapObjects/Route4.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM05 | ROAR | 46/0.183 | MEGA_KICK | 47/0.311 | MEGA_KICK | 103/0.495 | Celadon Dept | 不同，但RPP招式在Gold招式表中 | data/martInventories/celadon_2.asm；data/mart_inventories.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM06 | TOXIC | 242/0.964 | TOXIC | 145/0.96 | TOXIC | 202/0.971 | Koga Prize | Gold/RPP相同 | data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM07 | ZAP_CANNON | 75/0.299 | HORN_DRILL | 19/0.126 | HORN_DRILL | 26/0.125 | Rocket Hideout | 不同，但RPP招式在Gold招式表中 | data/mapObjects/RocketHideout2.asm；data/martInventories/celadon_2.asm；data/mart_inventories.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM08 | ROCK_SMASH | 115/0.458 | BODY_SLAM | 104/0.689 | BODY_SLAM | 162/0.779 | SS Anne | 不同，但RPP招式在Gold招式表中 | data/mapObjects/SSAnne8.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM09 | PSYCH_UP | 59/0.235 | TAKE_DOWN | 139/0.921 | TAKE_DOWN | 200/0.962 | Silph Co, Celadon Dept | 不同，但RPP招式在Gold招式表中 | data/mapObjects/SilphCo5F.asm；data/martInventories/celadon_2.asm；data/mart_inventories.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM10 | HIDDEN_POWER | 242/0.964 | DOUBLE_EDGE | 137/0.907 | DOUBLE_EDGE | 199/0.957 | Rocket Hideout | 不同，但RPP招式在Gold招式表中 | data/mapObjects/RocketHideout3.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM11 | SUNNY_DAY | 177/0.705 | BUBBLEBEAM | 57/0.377 | WATER_PULSE | 82/0.394 | Misty Prize | RPP使用Gold未收录招式 | data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM12 | SWEET_SCENT | 34/0.135 | WATER_GUN | 57/0.377 | MUDDY_WATER | 69/0.332 | Mt Moon | RPP使用Gold未收录招式 | data/mapObjects/MtMoon1.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM13 | SNORE | 242/0.964 | ICE_BEAM | 56/0.371 | ICE_BEAM | 84/0.404 | Celadon Dept Roof | 不同，但RPP招式在Gold招式表中 | data/prizes.asm；data/tm_prices.asm；scripts/CeladonMartRoof.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM14 | BLIZZARD | 80/0.319 | BLIZZARD | 59/0.391 | BLIZZARD | 84/0.404 | Pokemon Mansion | Gold/RPP相同 | data/mapObjects/Mansion4.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM15 | HYPER_BEAM | 121/0.482 | HYPER_BEAM | 76/0.503 | HYPER_BEAM | 117/0.562 | Beach House | Gold/RPP相同 | data/tm_prices.asm；scripts/BeachHouse.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM16 | ICY_WIND | 77/0.307 | PAY_DAY | 18/0.119 | IRON_TAIL | 102/0.49 | Route 12 | 不同，但RPP招式在Gold招式表中 | data/mapObjects/Route12.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM17 | PROTECT | 242/0.964 | SUBMISSION | 53/0.351 | SUBMISSION | 89/0.428 | Celadon Dept | 不同，但RPP招式在Gold招式表中 | data/martInventories/celadon_2.asm；data/mart_inventories.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM18 | RAIN_DANCE | 124/0.494 | COUNTER | 46/0.305 | COUNTER | 103/0.495 | Celadon Dept | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；scripts/CeladonMart3.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM19 | GIGA_DRAIN | 54/0.215 | SEISMIC_TOSS | 53/0.351 | SEISMIC_TOSS | 93/0.447 | Route 25 | 不同，但RPP招式在Gold招式表中 | data/mapObjects/Route25.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM20 | ENDURE | 242/0.964 | RAGE | 145/0.96 | METAL_CLAW | 39/0.188 | Route 15 | 不同，但RPP招式在Gold招式表中 | data/mapObjects/Route15.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM21 | FRUSTRATION | 242/0.964 | MEGA_DRAIN | 29/0.192 | GIGA_DRAIN | 37/0.178 | Erika Prize | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM22 | SOLARBEAM | 55/0.219 | SOLARBEAM | 26/0.172 | SOLARBEAM | 63/0.303 | Pokemon Mansion | Gold/RPP相同 | data/mapObjects/Mansion4.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM23 | IRON_TAIL | 97/0.386 | DRAGON_RAGE | 12/0.079 | DRAGONBREATH | 33/0.159 | Victory Road | 不同，但RPP招式在Gold招式表中 | data/mapObjects/VictoryRoad2.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM24 | DRAGONBREATH | 19/0.076 | THUNDERBOLT | 50/0.331 | THUNDERBOLT | 77/0.37 | Lt Surge Prize | 不同，但RPP招式在Gold招式表中 | data/prizes.asm；data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM25 | THUNDER | 69/0.275 | THUNDER | 50/0.331 | THUNDER | 74/0.356 | Power Plant | Gold/RPP相同 | data/mapObjects/PowerPlant.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM26 | EARTHQUAKE | 58/0.231 | EARTHQUAKE | 30/0.199 | EARTHQUAKE | 71/0.341 | Silph Co | Gold/RPP相同 | data/mapObjects/SilphCo10F.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM27 | RETURN | 242/0.964 | FISSURE | 30/0.199 | FISSURE | 70/0.337 | Giovanni Prize | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM28 | DIG | 69/0.275 | DIG | 40/0.265 | DIG | 81/0.389 | Cerulean City | Gold/RPP相同 | data/tm_prices.asm；scripts/CeruleanCity.asm；scripts/TrashedHouse.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM29 | PSYCHIC_M | 58/0.231 | PSYCHIC_M | 34/0.225 | PSYCHIC_M | 64/0.308 | Saffron City | Gold/RPP相同 | data/tm_prices.asm；scripts/SaffronHouse2.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM30 | SHADOW_BALL | 56/0.223 | TELEPORT | 32/0.212 | SHADOW_BALL | 92/0.442 | Route 9 | Gold/RPP相同 | data/mapObjects/Route9.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM31 | MUD_SLAP | 149/0.594 | MIMIC | 145/0.96 | MIMIC | 192/0.923 | Saffron City | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；scripts/CopycatsHouse2F.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM32 | DOUBLE_TEAM | 242/0.964 | DOUBLE_TEAM | 145/0.96 | DOUBLE_TEAM | 202/0.971 | Safari Zone, Celadon Dept | Gold/RPP相同 | data/mapObjects/SafariZoneWest.asm；data/martInventories/celadon_2.asm；data/mart_inventories.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM33 | ICE_PUNCH | 60/0.239 | REFLECT | 89/0.589 | REFLECT | 122/0.587 | Power Plant, Celadon Dept | 不同，但RPP招式在Gold招式表中 | data/mapObjects/PowerPlant.asm；data/martInventories/celadon_2.asm；data/mart_inventories.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM34 | SWAGGER | 242/0.964 | BIDE | 145/0.96 | HEADBUTT | 192/0.923 | Mt Moon, Celadon Dept | 不同，但RPP招式在Gold招式表中 | data/mapObjects/MtMoon3.asm；data/martInventories/celadon_2.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM35 | SLEEP_TALK | 242/0.964 | METRONOME | 28/0.185 | ANCIENTPOWER | 20/0.096 | Pokemon Lab | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；scripts/CinnabarLab3.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM36 | SLUDGE_BOMB | 38/0.151 | SELFDESTRUCT | 20/0.132 | ROCK_TOMB | 63/0.303 | Brock Prize | RPP使用Gold未收录招式 | data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM37 | SANDSTORM | 51/0.203 | EGG_BOMB | 4/0.026 | FLAMETHROWER | 68/0.327 | Celadon Prize Exchange | 不同，但RPP招式在Gold招式表中 | data/mart_inventories.asm；data/prizes.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM38 | FIRE_BLAST | 63/0.251 | FIRE_BLAST | 46/0.305 | FIRE_BLAST | 68/0.327 | Blaine Prize | Gold/RPP相同 | data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM39 | SWIFT | 120/0.478 | SWIFT | 63/0.417 | SWIFT | 101/0.486 | Route 12 | Gold/RPP相同 | data/tm_prices.asm；scripts/Route12Gate2F.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM40 | DEFENSE_CURL | 87/0.347 | SKULL_BASH | 99/0.656 | SKULL_BASH | 150/0.721 | Safari Zone | 不同，但RPP招式在Gold招式表中 | data/mapObjects/SafariZoneNorth.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM41 | THUNDERPUNCH | 50/0.199 | SOFTBOILED | 2/0.013 | AERIAL_ACE | 70/0.337 | Celadon Dept | RPP使用Gold未收录招式 | data/martInventories/celadon_2.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM42 | DREAM_EATER | 53/0.211 | DREAM_EATER | 6/0.04 | DREAM_EATER | 45/0.216 | Viridian City | Gold/RPP相同 | data/tm_prices.asm；scripts/ViridianCity.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM43 | DETECT | 104/0.414 | SKY_ATTACK | 12/0.079 | DARK_PULSE | 48/0.231 | Celadon City | RPP使用Gold未收录招式 | data/tm_prices.asm；scripts/CeladonCity.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM44 | REST | 242/0.964 | REST | 145/0.96 | REST | 202/0.971 | SS Anne | Gold/RPP相同 | data/mapObjects/SSAnne10.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM45 | ATTRACT | 226/0.9 | THUNDER_WAVE | 30/0.199 | THUNDER_WAVE | 60/0.288 | Route 24 | 不同，但RPP招式在Gold招式表中 | data/mapObjects/Route24.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM46 | THIEF | 111/0.442 | PSYWAVE | 34/0.225 | PSYWAVE | 72/0.346 | Sabrina Prize | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；engine/gym_leader_rewards.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM47 | STEEL_WING | 27/0.108 | EXPLOSION | 18/0.119 | EXPLOSION | 21/0.101 | Victory Road | 不同，但RPP招式在Gold招式表中 | data/mapObjects/VictoryRoad3.asm；data/tm_prices.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM48 | FIRE_PUNCH | 53/0.211 | ROCK_SLIDE | 22/0.146 | ROCK_SLIDE | 56/0.269 | Celadon Dept Roof | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；scripts/CeladonMartRoof.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM49 | FURY_CUTTER | 42/0.167 | TRI_ATTACK | 21/0.139 | DAZZLINGLEAM | 47/0.226 | Celadon Dept Roof | RPP使用Gold未收录招式 | data/tm_prices.asm；scripts/CeladonMartRoof.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| TM50 | NIGHTMARE | 51/0.203 | SUBSTITUTE | 145/0.96 | FLASH | 88/0.423 | Route 2 | 不同，但RPP招式在Gold招式表中 | data/tm_prices.asm；engine/menu/bag_pockets.asm；engine/menu/item_descriptions.asm；scripts/Route2Gate.asm | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| HM01 | CUT | 60/0.239 | CUT | 27/0.179 | CUT | 53/0.255 | SS Anne | Gold/RPP相同 |  | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| HM02 | FLY | 25/0.1 | FLY | 13/0.086 | FLY | 28/0.135 | Route 16 | Gold/RPP相同 |  | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| HM03 | SURF | 65/0.259 | SURF | 41/0.272 | SURF | 63/0.303 | Safari Zone Secret House | Gold/RPP相同 |  | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| HM04 | STRENGTH | 105/0.418 | STRENGTH | 56/0.371 | STRENGTH | 117/0.562 | Fuchsia City | Gold/RPP相同 |  | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| HM05 | FLASH | 88/0.351 | FLASH | 27/0.179 | DIVE | 43/0.207 | Not available until v3, Sorry | RPP使用Gold未收录招式 |  | 机器槽位改招式时，RPP的tmlearn兼容位仍按机器编号生效；需决定是否同步改208只宝可梦的对应兼容位。 |
| HM06 | WHIRLPOOL | 47/0.187 |  | / |  | / |  | Gold有该HM；RPP没有对应机器槽 |  | 若新增该HM，RPP兼容表由55位扩至至少57位，需改资料布局/读取逻辑。 |
| HM07 | WATERFALL | 32/0.127 |  | / |  | / |  | Gold有该HM；RPP没有对应机器槽 |  | 若新增该HM，RPP兼容表由55位扩至至少57位，需改资料布局/读取逻辑。 |

## 5. Gold招式身份在RPP中的缺失清单

| 世代 | Gold编号 | 招式 | 中文参考名 | RPP同编号占用招式 | 说明 |
|---|---|---|---|---|---|
| 一代 | $0D | RAZOR_WIND | 旋风刀 | SPARK | Gen1原招式在RPP同编号被替换 |
| 一代 | $1B | ROLLING_KICK | 回旋踢 | AURA_SPHERE | Gen1原招式在RPP同编号被替换 |
| 一代 | $8C | BARRAGE | 投球 | BULLET_SEED | Gen1原招式在RPP同编号被替换 |
| 一代 | $9F | SHARPEN | 棱角化 | HONE_CLAWS | Gen1原招式在RPP同编号被替换 |
| 二代新增 | $A6 | SKETCH | 写生 | METAL_CLAW | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $A7 | TRIPLE_KICK | 三连踢 | BULLET_PUNCH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $A8 | THIEF | 小偷 | FLASH_CANNON | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $A9 | SPIDER_WEB | 蛛网 | IRON_TAIL | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $AA | MIND_READER | 心之眼 | METEOR_MASH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $AB | NIGHTMARE | 恶梦 | CRUNCH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $AD | SNORE | 打鼾 | FEINT_ATTACK | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $AE | CURSE | 诅咒 | NIGHT_SLASH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $AF | FLAIL | 抓狂 | MOONBLAST | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B0 | CONVERSION2 | 属性转换2 | DRAININGKISS | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B2 | COTTON_SPORE | 棉孢子 | DAZZLINGLEAM | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B3 | REVERSAL | 起死回生 | DRACO_METEOR | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B4 | SPITE | 怨恨 | DRAGONBREATH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B5 | POWDER_SNOW | 细雪 | DRAGON_CLAW | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B6 | PROTECT | 守住 | DRAGON_PULSE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B7 | MACH_PUNCH | 音速拳 | TWISTER | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $B8 | SCARY_FACE | 鬼面 | OUTRAGE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $BA | SWEET_KISS | 天使之吻 | STEEL_WING | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $BB | BELLY_DRUM | 腹鼓 | IRON_DEFENSE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $BE | OCTAZOOKA | 章鱼桶炮 | FLARE_BLITZ | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $BF | SPIKES | 撒菱 | BLAST_BURN | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C0 | ZAP_CANNON | 电磁炮 | ICE_FANG | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C1 | FORESIGHT | 识破 | THUNDER_FANG | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C2 | DESTINY_BOND | 同命 | WATER_PULSE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C3 | PERISH_SONG | 灭亡之歌 | AQUA_TAIL | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C5 | DETECT | 看穿 | FRENZY_PLANT | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C6 | BONE_RUSH | 骨棒乱打 | SUCKER_PUNCH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C7 | LOCK_ON | 锁定 | SHADOW_BALL | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $C9 | SANDSTORM | 沙暴 | HEALINGLIGHT | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $CB | ENDURE | 挺住 | SHADOW_PUNCH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $CC | CHARM | 撒娇 | AERIAL_ACE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $CD | ROLLOUT | 滚动 | ACROBATICS | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $CE | FALSE_SWIPE | 点到为止 | AIR_CUTTER | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $CF | SWAGGER | 虚张声势 | ICY_WIND | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D0 | MILK_DRINK | 牛奶饮料 | ICE_SHARD | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D2 | FURY_CUTTER | 连斩 | ELECTRO_BALL | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D4 | MEAN_LOOK | 黑色目光 | DISCHARGE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D5 | ATTRACT | 迷人 | VOLT_TACKLE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D6 | SLEEP_TALK | 梦话 | MUDDY_WATER | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D7 | HEAL_BELL | 治愈铃声 | WHIRLPOOL | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D8 | RETURN | 报恩 | GIGA_DRAIN | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $D9 | PRESENT | 礼物 | ENERGY_BALL | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $DA | FRUSTRATION | 迁怒 | LEAF_BLADE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $DB | SAFEGUARD | 神秘守护 | WOOD_HAMMER | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $DC | PAIN_SPLIT | 分担痛楚 | POISON_JAB | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $DE | MAGNITUDE | 震级 | POISON_FANG | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $E2 | BATON_PASS | 接棒 | MEGAHORN | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $E3 | ENCORE | 再来一次 | X_SCISSOR | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $E4 | PURSUIT | 追打 | SIGNAL_BEAM | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $E5 | RAPID_SPIN | 高速旋转 | EARTH_POWER | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $E6 | SWEET_SCENT | 甜甜香气 | MUD_SLAP | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $E9 | VITAL_THROW | 借力摔 | ZEN_HEADBUTT | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $EA | MORNING_SUN | 晨光 | PSYCHO_CUT | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $EB | SYNTHESIS | 光合作用 | HYPER_VOICE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $EC | MOONLIGHT | 月光 | EXTREMESPEED | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $ED | HIDDEN_POWER | 觉醒力量 | GIGA_IMPACT | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $F0 | RAIN_DANCE | 求雨 | ROCK_POLISH | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $F1 | SUNNY_DAY | 大晴天 | ROCK_TOMB | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $F3 | MIRROR_COAT | 镜面反射 | STORM_THROW | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $F4 | PSYCH_UP | 自我暗示 | CROSS_CHOP | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $F8 | FUTURE_SIGHT | 预知未来 | SACRED_FIRE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $F9 | ROCK_SMASH | 碎岩 | AEROBLAST | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |
| 二代新增 | $FB | BEAT_UP | 围攻 | DIVE | Gold招式身份未在RPP普通招式表中；同编号可能已被RPP其他招式占用 |

## 6. 六个重点机器槽位影响

| 机器 | Red原版 | Gold原版 | RPP当前 | 获取位置/脚本 | 对话/奖励影响 | 玩法/兼容影响 | 建议 |
|---|---|---|---|---|---|---|---|
| TM04 | 吹飞 WHIRLWIND | 滚动 ROLLOUT | 钢翼 STEEL_WING | 4号道路道具球：data/mapObjects/Route4.asm | 低：目前是地图道具球，没有检出专属NPC奖励脚本。 | 中：RPP钢翼70威力；机器位兼容32/208。Red TM04兼容17/151，Gold TM04兼容64/251。 | 先决定要保留哪一代的机器身份；不必动道具位置。 |
| TM11 | 泡沫光线 BUBBLEBEAM | 大晴天 SUNNY_DAY | 水之波动 WATER_PULSE | 华蓝道馆馆主奖励：engine/gym_leader_rewards.asm（Misty奖励表） | 高：馆主奖励数据直接发TM_11；若改机器编号或改奖励文案需检查奖励流程。 | 中：RPP水之波动60威力；兼容82/208。Red泡沫光线57/151，Gold大晴天177/251。 | 保留TM11奖励槽位，只改招式时仍需复核兼容表。 |
| TM12 | 水枪 WATER_GUN | 甜甜香气 SWEET_SCENT | 浊流 MUDDY_WATER | 月见山1F道具球：data/mapObjects/MtMoon1.asm | 低：直接地图道具球，未检出专属NPC奖励脚本；位置不必改。 | 高：RPP浊流90威力/85命中/10PP，早期月见山获得；RPP兼容69/208。Red水枪40威力，TM12兼容57/151。 | 最优先做平衡讨论；如果恢复水枪，先决定是否沿用当前69只兼容名单。 |
| TM34 | 忍耐 BIDE | 虚张声势 SWAGGER | 头锤 HEADBUTT | 月见山3F道具球；玉虹百货2F也出售：data/mapObjects/MtMoon3.asm、data/martInventories/celadon_2.asm | 中：同时影响地图拾取和商店库存；头锤还具有野外撞树功能，不能只改机器表。 | 高：RPP头锤70威力且已有野外使用；兼容192/208。Gold头锤实际是TM02，不是TM34。 | 头锤的地图功能与机器来源分开；决定TM34前先确认是否要保留头锤作为TM。 |
| TM36 | 自爆 SELFDESTRUCT | 污泥炸弹 SLUDGE_BOMB | 岩石封锁 ROCK_TOMB | 深灰道馆Brock奖励：engine/gym_leader_rewards.asm；奖励数据用TM_36但事件位名EVENT_GOT_TM34 | 高：道馆奖励、事件标记和奖励文本流程相关；不要直接把TM编号换掉。 | 中：RPP岩石封锁60威力/95命中；兼容63/208。 | 如果恢复原版，优先保持奖励事件槽不变，单独审核奖励招式和兼容位。 |
| TM50 | 替身 SUBSTITUTE（TM50）；Flash为HM05 | 恶梦 NIGHTMARE；Flash为HM05 | 闪光 FLASH；HM05为潜水 DIVE（未开放） | 2号道路博士助手：scripts/Route2Gate.asm；给TM_50并复用EVENT_GOT_HM05 | 很高：博士助手奖励、EVENT_GOT_HM05历史标记、Flash野外入口都关联。 | 很高：RPP TM50 Flash兼容88/208；HM05 Dive兼容43/208；Flash field menu仍活动，Dive标记Unused。 | 不要和TM还原批次一起改；先单独决定Flash是否继续TM，HM05是否恢复Flash。 |

## 7. RPP 当前 Move Tutor

| 槽位 | 招式 | 中文参考名 | 教学地点注释 | 兼容物种数 | 状态 | 建议 |
|---:|---|---|---|---:|---|---|
| 1 | FRENZY_PLANT | 硬化植物 | Saffron City House | 2 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 2 | BLAST_BURN | 爆炸烈焰 | Saffron City House | 2 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 3 | HYDRO_CANNON | 加农水炮 | Saffron City House | 2 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 4 | SURF | 冲浪 | Route 19 (Beach House) ***Only for Pikachu family | 3 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 5 | GUNK_SHOT | 垃圾射击 | Cinnabar Island | 22 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 6 | DRACO_METEOR | 流星群 | Indigo Plateau Lobby | 8 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 7 | MOONBLAST | 月亮之力 | Mt. Moon Square (pond) | 19 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 8 | HEX | 祸不单行 | Lavender Town House | 31 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 9 | THUNDERPUNCH | 雷电拳 | Celadon Mansion 1F | 57 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 10 | FIRE_PUNCH | 火焰拳 | Celadon Mansion 1F | 53 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 11 | ICE_PUNCH | 冰冻拳 | Celadon Mansion 1F | 56 | 已配置 | 已有教学数据；若改招式，必须复核该 Tutor 槽兼容位。 |
| 12 | （空位） |  | placeholder | 0 | 占位/未配置（兼容位可用） | 槽位目前无招式，但1–16号兼容位已内嵌在宝可梦资料中，可作为后续候选。 |
| 13 | （空位） |  | placeholder | 0 | 占位/未配置（兼容位可用） | 槽位目前无招式，但1–16号兼容位已内嵌在宝可梦资料中，可作为后续候选。 |
| 14 | （空位） |  | placeholder | 0 | 占位/未配置（兼容位可用） | 槽位目前无招式，但1–16号兼容位已内嵌在宝可梦资料中，可作为后续候选。 |
| 15 | （空位） |  | placeholder | 0 | 占位/未配置（兼容位可用） | 槽位目前无招式，但1–16号兼容位已内嵌在宝可梦资料中，可作为后续候选。 |
| 16 | （空位） |  | placeholder | 0 | 占位/未配置（兼容位可用） | 槽位目前无招式，但1–16号兼容位已内嵌在宝可梦资料中，可作为后续候选。 |
| 17 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 18 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 19 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 20 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 21 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 22 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 23 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 24 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 25 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 26 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 27 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 28 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 29 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 30 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 31 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |
| 32 | （空位） |  | BaseStatsTutorHighCompat当前只有终止符 | 0 | 高位占位/未配置 | 17–32号高位兼容表当前为空；启用前需增加稀疏兼容数据与教学入口。 |

## 8. RPP 地图/野外技能现状

| 招式 | 中文参考名 | RPP招式编号 | RPP机器槽位 | RPP Tutor槽位 | 地图/野外状态 | 源码观察 | 证据文件 |
|---|---|---|---|---|---|---|---|
| CUT | 居合斩 | $0F | HM01 |  | 活动 | Party field menu → TryCut / UsedCut；HM01 | engine/overworld/field_moves.asm; engine/menu/start_sub_menus.asm |
| FLY | 飞翔 | $13 | HM02 |  | 活动 | Party field menu → ChooseFlyDestination；HM02 | engine/menu/start_sub_menus.asm; engine/johto_pilot_fly_map.asm |
| SURF | 冲浪 | $39 | HM03 | Tutor 04 | 活动 | TrySurf；HM03；另有 Tutor 04 特例 | engine/overworld/field_moves.asm; engine/menu/start_sub_menus.asm |
| STRENGTH | 怪力 | $46 | HM04 |  | 活动 | HandleBoulderInteraction / PrintStrengthTxt；HM04 | engine/overworld/field_moves.asm; engine/overworld/push_boulder.asm |
| FLASH | 闪光 | $94 | TM50 |  | 活动 | Party field menu .flash → JohtoFlashEligibility349；当前 TM50，不是 HM05 | engine/menu/start_sub_menus.asm; engine/johto_dark_cave_stage2.asm |
| HEADBUTT | 头锤 | $1D | TM34 |  | 活动 | TryHeadbutt / UseHeadbuttOW；当前 TM34 | engine/overworld/field_moves.asm; engine/overworld/headbutt.asm |
| DIG | 挖洞 | $5B | TM28 |  | 活动 | Party field menu .dig → Escape Rope behavior；当前 TM28 | engine/menu/start_sub_menus.asm |
| TELEPORT | 瞬间移动 | $64 |  |  | 活动 | Party field menu .teleport → return to last Pokémon Center | engine/menu/start_sub_menus.asm |
| SOFTBOILED | 生蛋 | $87 |  |  | 活动 | Party field menu .softboiled → use Potion-like heal | engine/menu/start_sub_menus.asm |
| DIVE | 潜水 | $FB | HM05 |  | 占位/未启用 | HM05 item slot and party menu label remain; source comments mark Unused / not available until v3 | data/tms.asm; engine/menu/bills_pc.asm; engine/menu/text_box.asm |
| WHIRLPOOL | 漩涡 | $D7 |  |  | 未检出地图入口 | Gold HM06 move identity exists in RPP battle table; no RPP field-use routine found | constants/move_constants.asm; data/moves.asm |
| WATERFALL | 攀瀑 | $7F |  |  | 未检出地图入口 | Gold HM07 move identity exists in RPP battle table; no RPP field-use routine found | constants/move_constants.asm; data/moves.asm |
| ROCK_SMASH | 碎岩 | 无 |  |  | 未实现招式身份 | No ROCK_SMASH constant or RPP field-use routine found; TODO marks Rock Smash deferred | TODO.md; constants/move_constants.asm |

## 9. RPP 不在 Gold 251 中的普通招式（70项）

| RPP ID | 英文标识 | 中文参考名 | 显示名 | 属性 | 威力 | 命中 | PP | 效果 | 升级习得物种数 | TM/HM槽位（兼容数） | Tutor槽位（兼容数） | 定位 |
|---:|---|---|---|---|---:|---:|---:|---|---:|---|---|---|
| $1B | AURA_SPHERE | 波导弹 | Aura Sphere | FIGHTING | 80 | 100 | 20 | SWIFT_EFFECT | 6 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $8C | BULLET_SEED | 种子机关枪 | Bullet Seed | GRASS | 25 | 100 | 30 | TWO_TO_FIVE_ATTACKS_EFFECT | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $9F | HONE_CLAWS | 磨爪 | Hone Claws | DARK | 0 | 100 | 15 | HONE_CLAWS_EFFECT | 11 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $A7 | BULLET_PUNCH | 子弹拳 | Bullet Punch | STEEL | 40 | 100 | 30 | NO_ADDITIONAL_EFFECT | 1 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $A8 | FLASH_CANNON | 加农光炮 | Flash Cannon | STEEL | 80 | 100 | 10 | SPECIAL_DOWN_SIDE_EFFECT | 10 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $AA | METEOR_MASH | 彗星拳 | Meteor Mash | STEEL | 90 | 90 | 10 | ATTACK_UP1_SIDE_EFFECT | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $AC | DARK_PULSE | 恶之波动 | Dark Pulse | DARK | 80 | 100 | 15 | FLINCH_SIDE_EFFECT1 | 11 | TM43（48） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $AE | NIGHT_SLASH | 暗袭要害 | Night Slash | DARK | 70 | 100 | 15 | NO_ADDITIONAL_EFFECT | 14 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $AF | MOONBLAST | 月亮之力 | Moonblast | FAIRY | 95 | 100 | 15 | SPECIAL_DOWN_SIDE_EFFECT | 9 | （） | Tutor 07（19） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $B0 | DRAININGKISS | 吸取之吻 | DrainingKiss | FAIRY | 50 | 100 | 10 | DRAIN_HP_EFFECT | 3 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $B1 | DISARM_VOICE | 魅惑之声 | Disarm Voice | FAIRY | 40 | 100 | 15 | SWIFT_EFFECT | 13 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $B2 | DAZZLINGLEAM | 魔法闪耀 | DazzlinGleam | FAIRY | 80 | 100 | 10 | NO_ADDITIONAL_EFFECT | 17 | TM49（47） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $B3 | DRACO_METEOR | 流星群 | Draco Meteor | DRAGON | 130 | 90 | 5 | SELF_SPECIAL_DOWN1_EFFECT | 6 | （） | Tutor 06（8） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $B5 | DRAGON_CLAW | 龙爪 | Dragon Claw | DRAGON | 80 | 100 | 15 | NO_ADDITIONAL_EFFECT | 1 | TM02（11） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $B6 | DRAGON_PULSE | 龙之波动 | Dragon Pulse | DRAGON | 85 | 100 | 10 | NO_ADDITIONAL_EFFECT | 6 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $B9 | SHADOW_CLAW | 暗影爪 | Shadow Claw | GHOST | 70 | 100 | 15 | NO_ADDITIONAL_EFFECT | 5 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $BB | IRON_DEFENSE | 铁壁 | Iron Defense | STEEL | 0 | 100 | 15 | DEFENSE_UP2_EFFECT | 18 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $BC | AIR_SLASH | 空气斩 | Air Slash | FLYING | 75 | 95 | 15 | FLINCH_SIDE_EFFECT2 | 15 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $BD | FIRE_FANG | 火焰牙 | Fire Fang | FIRE | 65 | 95 | 15 | FIRE_FANG_EFFECT | 10 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $BE | FLARE_BLITZ | 闪焰冲锋 | Flare Blitz | FIRE | 120 | 100 | 15 | BURN_SIDE_EFFECT1 | 13 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $BF | BLAST_BURN | 爆炸烈焰 | Blast Burn | FIRE | 150 | 90 | 5 | HYPER_BEAM_EFFECT | 0 | （） | Tutor 02（2） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C0 | ICE_FANG | 冰冻牙 | Ice Fang | ICE | 65 | 95 | 15 | ICE_FANG_EFFECT | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C1 | THUNDER_FANG | 雷电牙 | Thunder Fang | ELECTRIC | 65 | 95 | 15 | THUNDER_FANG_EFFECT | 1 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C2 | WATER_PULSE | 水之波动 | Water Pulse | WATER | 60 | 100 | 20 | CONFUSION_SIDE_EFFECT | 27 | TM11（82） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C3 | AQUA_TAIL | 水流尾 | Aqua Tail | WATER | 90 | 100 | 10 | NO_ADDITIONAL_EFFECT | 15 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C4 | HYDRO_CANNON | 加农水炮 | Hydro Cannon | WATER | 150 | 90 | 5 | HYPER_BEAM_EFFECT | 0 | （） | Tutor 03（2） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C5 | FRENZY_PLANT | 硬化植物 | Frenzy Plant | GRASS | 150 | 90 | 5 | HYPER_BEAM_EFFECT | 0 | （） | Tutor 01（2） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C6 | SUCKER_PUNCH | 突袭 | Sucker Punch | DARK | 70 | 100 | 5 | NO_ADDITIONAL_EFFECT | 9 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $C9 | HEALINGLIGHT | 治愈之光 | HealingLight | FAIRY | 0 | 100 | 20 | HEAL_EFFECT | 37 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $CA | HEX | 祸不单行 | Hex | GHOST | 65 | 100 | 10 | NO_ADDITIONAL_EFFECT | 19 | （） | Tutor 08（31） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $CB | SHADOW_PUNCH | 暗影拳 | Shadow Punch | GHOST | 60 | 100 | 20 | SWIFT_EFFECT | 3 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $CC | AERIAL_ACE | 燕返 | Aerial Ace | FLYING | 60 | 100 | 20 | SWIFT_EFFECT | 10 | TM41（70） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $CD | ACROBATICS | 杂技 | Acrobatics | FLYING | 110 | 100 | 15 | NO_ADDITIONAL_EFFECT | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $CE | AIR_CUTTER | 空气利刃 | Air Cutter | FLYING | 60 | 100 | 25 | NO_ADDITIONAL_EFFECT | 5 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D0 | ICE_SHARD | 冰砾 | Ice Shard | ICE | 40 | 100 | 30 | NO_ADDITIONAL_EFFECT | 9 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D1 | SHEER_COLD | 绝对零度 | Sheer Cold | ICE | 1 | 30 | 5 | OHKO_EFFECT | 3 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D2 | ELECTRO_BALL | 电球 | Electro Ball | ELECTRIC | 80 | 100 | 10 | NO_ADDITIONAL_EFFECT | 13 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D3 | NUZZLE | 蹭蹭脸颊 | Nuzzle | ELECTRIC | 20 | 100 | 20 | NUZZLE_EFFECT | 0 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D4 | DISCHARGE | 放电 | Discharge | ELECTRIC | 80 | 100 | 15 | PARALYZE_SIDE_EFFECT1 | 17 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D5 | VOLT_TACKLE | 伏特攻击 | Volt Tackle | ELECTRIC | 120 | 100 | 15 | PARALYZE_SIDE_EFFECT1 | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D6 | MUDDY_WATER | 浊流 | Muddy Water | WATER | 90 | 85 | 10 | ACCURACY_DOWN_SIDE_EFFECT | 4 | TM12（69） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $D9 | ENERGY_BALL | 能量球 | Energy Ball | GRASS | 90 | 100 | 10 | SPECIAL_DOWN_SIDE_EFFECT | 3 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $DA | LEAF_BLADE | 叶刃 | Leaf Blade | GRASS | 90 | 100 | 15 | NO_ADDITIONAL_EFFECT | 7 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $DB | WOOD_HAMMER | 木槌 | Wood Hammer | GRASS | 120 | 100 | 15 | RECOIL_EFFECT | 3 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $DC | POISON_JAB | 毒击 | Poison Jab | POISON | 80 | 100 | 20 | POISON_SIDE_EFFECT2 | 15 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $DD | GUNK_SHOT | 垃圾射击 | Gunk Shot | POISON | 120 | 80 | 5 | POISON_SIDE_EFFECT2 | 12 | （） | Tutor 05（22） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $DE | POISON_FANG | 毒牙 | Poison Fang | POISON | 50 | 100 | 15 | POISON_FANG_EFFECT | 11 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E0 | SILVER_WIND | 银色旋风 | Silver Wind | BUG | 60 | 100 | 5 | SILVER_WIND_EFFECT | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E1 | BUG_BUZZ | 虫鸣 | Bug Buzz | BUG | 90 | 100 | 10 | SPECIAL_DOWN_SIDE_EFFECT | 4 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E3 | X_SCISSOR | 十字剪 | X-Scissor | BUG | 80 | 100 | 15 | NO_ADDITIONAL_EFFECT | 13 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E4 | SIGNAL_BEAM | 信号光束 | Signal Beam | BUG | 75 | 100 | 15 | CONFUSION_SIDE_EFFECT | 13 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E5 | EARTH_POWER | 大地之力 | Earth Power | GROUND | 90 | 100 | 10 | SPECIAL_DOWN_SIDE_EFFECT | 12 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E7 | MUD_BOMB | 泥巴炸弹 | Mud Bomb | GROUND | 65 | 85 | 10 | ACCURACY_DOWN_SIDE_EFFECT | 11 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E8 | EXTRASENSORY | 神通力 | Extrasensory | PSYCHIC | 80 | 100 | 20 | FLINCH_SIDE_EFFECT1 | 16 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $E9 | ZEN_HEADBUTT | 意念头锤 | Zen Headbutt | PSYCHIC | 80 | 90 | 15 | FLINCH_SIDE_EFFECT2 | 18 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $EA | PSYCHO_CUT | 精神利刃 | Psycho Cut | PSYCHIC | 70 | 100 | 20 | NO_ADDITIONAL_EFFECT | 3 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $EB | HYPER_VOICE | 巨声 | Hyper Voice | NORMAL | 90 | 100 | 10 | NO_ADDITIONAL_EFFECT | 16 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $ED | GIGA_IMPACT | 终极冲击 | Giga Impact | NORMAL | 150 | 90 | 5 | HYPER_BEAM_EFFECT | 12 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $EE | POWER_GEM | 力量宝石 | Power Gem | ROCK | 80 | 100 | 20 | NO_ADDITIONAL_EFFECT | 11 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $EF | ROCK_BLAST | 岩石爆击 | Rock Blast | ROCK | 25 | 95 | 10 | TWO_TO_FIVE_ATTACKS_EFFECT | 8 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $F0 | ROCK_POLISH | 岩石打磨 | Rock Polish | ROCK | 0 | 100 | 20 | SPEED_UP2_EFFECT | 0 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $F1 | ROCK_TOMB | 岩石封锁 | Rock Tomb | ROCK | 60 | 95 | 15 | SPEED_DOWN_SIDE_EFFECT | 7 | TM36（63） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $F3 | STORM_THROW | 山岚摔 | Storm Throw | FIGHTING | 60 | 90 | 10 | NO_ADDITIONAL_EFFECT | 12 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $F5 | LOW_SWEEP | 下盘踢 | Low Sweep | FIGHTING | 65 | 100 | 20 | SPEED_DOWN_SIDE_EFFECT | 5 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $F6 | HURRICANE | 暴风 | Hurricane | FLYING | 110 | 70 | 10 | CONFUSION_SIDE_EFFECT | 12 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $F7 | BABYDOLLEYES | 圆瞳 | BabyDollEyes | FAIRY | 0 | 100 | 30 | ATTACK_DOWN1_EFFECT | 20 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $FB | DIVE | 潜水 | Dive | WATER | 80 | 100 | 10 | CHARGE_EFFECT | 0 | HM05（43） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $FC | LUSTER_PURGE | 洁净光芒 | Luster Purge | PSYCHIC | 70 | 100 | 5 | SPECIAL_DOWN_SIDE_EFFECT | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $FD | MIND_BLAST | Mind Blast（项目自定义） | Mind Blast | PSYCHIC | 100 | 100 | 10 | SILVER_WIND_EFFECT | 2 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |
| $FE | IRON_HEAD | 铁头 | Iron Head | STEEL | 80 | 100 | 15 | FLINCH_SIDE_EFFECT2 | 3 | （） | （） | 不在 Gold 原版 251 招式表内；属于 RPP 后世招式/自定义扩展，是否保留由项目设计决定 |

## 10. 40个扩展招式槽

| 序号 | 完整身份 | 名称 | 状态 | 属性 | 威力 | 命中 | PP | 效果 | 当前正式获取分配 | 说明 |
|---:|---|---|---|---|---:|---:|---:|---|---|---|
| 1 | $0100 + 0 | Power Whip | 已命名的实验招式数据 | GRASS | 120 | 85 | 10 | NO_ADDITIONAL_EFFECT | 未发现正式 TM/HM/Tutor/等级学习分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 2 | $0100 + 1 | Play Rough | 已命名的实验招式数据 | FAIRY | 90 | 90 | 10 | ATTACK_DOWN_SIDE_EFFECT | 未发现正式 TM/HM/Tutor/等级学习分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 3 | $0100 + 2 | Ext Move 03 | 占位招式 | NORMAL | 40 | 100 | 35 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 4 | $0100 + 3 | Ext Move 04 | 占位招式 | NORMAL | 40 | 100 | 35 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 5 | $0100 + 4 | Ext Move 05 | 占位招式 | NORMAL | 80 | 85 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 6 | $0100 + 5 | Ext Move 06 | 占位招式 | NORMAL | 50 | 95 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 7 | $0100 + 6 | Ext Move 07 | 占位招式 | FLYING | 40 | 100 | 35 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 8 | $0100 + 7 | Ext Move 08 | 占位招式 | FLYING | 35 | 100 | 35 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 9 | $0100 + 8 | Ext Move 09 | 占位招式 | NORMAL | 55 | 100 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 10 | $0100 + 9 | Ext Move 10 | 占位招式 | NORMAL | 80 | 100 | 15 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 11 | $0100 + 10 | Ext Move 11 | 占位招式 | NORMAL | 40 | 100 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 12 | $0100 + 11 | Ext Move 12 | 占位招式 | NORMAL | 65 | 100 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 13 | $0100 + 12 | Ext Move 13 | 占位招式 | FLYING | 60 | 100 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 14 | $0100 + 13 | Ext Move 14 | 占位招式 | NORMAL | 45 | 95 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 15 | $0100 + 14 | Ext Move 15 | 占位招式 | NORMAL | 55 | 100 | 15 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 16 | $0100 + 15 | Ext Move 16 | 占位招式 | FLYING | 40 | 100 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 17 | $0100 + 16 | Ext Move 17 | 占位招式 | FLYING | 35 | 100 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 18 | $0100 + 17 | Ext Move 18 | 占位招式 | NORMAL | 50 | 100 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 19 | $0100 + 18 | Ext Move 19 | 占位招式 | NORMAL | 80 | 85 | 15 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 20 | $0100 + 19 | Ext Move 20 | 占位招式 | NORMAL | 75 | 100 | 10 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 21 | $0100 + 20 | Ext Move 21 | 占位招式 | NORMAL | 42 | 100 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 22 | $0100 + 21 | Ext Move 22 | 占位招式 | NORMAL | 66 | 100 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 23 | $0100 + 22 | Ext Move 23 | 占位招式 | FLYING | 38 | 100 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 24 | $0100 + 23 | Ext Move 24 | 占位招式 | FLYING | 42 | 100 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 25 | $0100 + 24 | Ext Move 25 | 占位招式 | NORMAL | 48 | 100 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 26 | $0100 + 25 | Ext Move 26 | 占位招式 | NORMAL | 60 | 100 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 27 | $0100 + 26 | Ext Move 27 | 占位招式 | FLYING | 62 | 100 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 28 | $0100 + 27 | Ext Move 28 | 占位招式 | NORMAL | 82 | 85 | 15 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 29 | $0100 + 28 | Ext Move 29 | 占位招式 | NORMAL | 78 | 100 | 15 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 30 | $0100 + 29 | Ext Move 30 | 占位招式 | NORMAL | 55 | 95 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 31 | $0100 + 30 | Ext Move 31 | 占位招式 | NORMAL | 43 | 100 | 35 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 32 | $0100 + 31 | Ext Move 32 | 占位招式 | FLYING | 43 | 100 | 25 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 33 | $0100 + 32 | Ext Move 33 | 占位招式 | FLYING | 37 | 100 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 34 | $0100 + 33 | Ext Move 34 | 占位招式 | NORMAL | 70 | 95 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 35 | $0100 + 34 | Ext Move 35 | 占位招式 | NORMAL | 47 | 100 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 36 | $0100 + 35 | Ext Move 36 | 占位招式 | FLYING | 63 | 100 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 37 | $0100 + 36 | Ext Move 37 | 占位招式 | NORMAL | 45 | 100 | 30 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 38 | $0100 + 37 | Ext Move 38 | 占位招式 | NORMAL | 83 | 100 | 15 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 39 | $0100 + 38 | Ext Move 39 | 占位招式 | NORMAL | 58 | 100 | 20 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |
| 40 | $0100 + 39 | Ext Move 40 | 占位招式 | NORMAL | 85 | 90 | 10 | NO_ADDITIONAL_EFFECT | 占位，无正式获取分配 | 独立16位身份，不占用旧8位招式编号；40个槽位中2个有名称、38个为Ext Move占位。 |

## 11. RPP 208只宝可梦的机器/Tutor兼容矩阵（压缩表示）

每行列出对应宝可梦可学的TM/HM与Tutor槽位，等价于XLSX里的0/1矩阵；`—`表示无兼容位。

| 图鉴顺序 | 宝可梦文件名 | TM槽位 | HM槽位 | Tutor槽位 | 保留位56 |
|---:|---|---|---|---|---:|
| 1 | bulbasaur | TM03、TM06、TM08、TM09、TM10、TM21、TM22、TM31、TM32、TM33、TM34、TM44、TM50 | HM01、HM04 | 05 | 0 |
| 2 | ivysaur | TM03、TM06、TM08、TM09、TM10、TM21、TM22、TM26、TM27、TM31、TM32、TM33、TM34、TM40、TM44、TM50 | HM01、HM04 | 05 | 0 |
| 3 | venusaur | TM03、TM06、TM08、TM09、TM10、TM15、TM21、TM22、TM26、TM27、TM31、TM32、TM33、TM34、TM40、TM44、TM50 | HM01、HM04 | 01、05 | 0 |
| 4 | charmander | TM01、TM02、TM03、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM20、TM22、TM23、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM44 | HM01、HM04 | 09、10 | 0 |
| 5 | charmeleon | TM01、TM02、TM03、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM20、TM22、TM23、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM44 | HM01、HM04 | 09、10 | 0 |
| 6 | charizard | TM01、TM02、TM03、TM04、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM20、TM22、TM23、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM44 | HM01、HM02、HM04 | 02、09、10 | 0 |
| 7 | squirtle | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM40、TM44、TM48 | HM03、HM04、HM05 | 11 | 0 |
| 8 | wartortle | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM40、TM44、TM48 | HM03、HM04、HM05 | 11 | 0 |
| 9 | blastoise | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM40、TM44、TM48 | HM03、HM04、HM05 | 03、11 | 0 |
| 10 | caterpie | — | — | — | 0 |
| 11 | metapod | — | — | — | 0 |
| 12 | butterfree | TM06、TM09、TM10、TM15、TM21、TM22、TM29、TM31、TM32、TM33、TM34、TM39、TM41、TM42、TM43、TM44、TM46、TM50 | — | 08 | 0 |
| 13 | weedle | — | — | — | 0 |
| 14 | kakuna | — | — | — | 0 |
| 15 | beedrill | TM03、TM04、TM06、TM09、TM10、TM15、TM32、TM33、TM39、TM41、TM44、TM50 | HM01 | — | 0 |
| 16 | pidgey | TM04、TM06、TM09、TM10、TM31、TM32、TM33、TM34、TM39、TM41、TM43、TM44 | HM02 | — | 0 |
| 17 | pidgeotto | TM04、TM06、TM09、TM10、TM31、TM32、TM33、TM34、TM39、TM41、TM43、TM44 | HM02 | — | 0 |
| 18 | pidgeot | TM04、TM06、TM09、TM10、TM15、TM31、TM32、TM33、TM34、TM39、TM41、TM43、TM44 | HM02 | — | 0 |
| 19 | rattata | TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM44 | HM01、HM04 | — | 0 |
| 20 | raticate | TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM44 | HM01、HM04 | — | 0 |
| 21 | spearow | TM04、TM06、TM09、TM10、TM31、TM32、TM34、TM39、TM41、TM44 | HM02 | — | 0 |
| 22 | fearow | TM04、TM06、TM09、TM10、TM15、TM31、TM32、TM34、TM39、TM41、TM44 | HM02 | — | 0 |
| 23 | ekans | TM06、TM08、TM09、TM10、TM16、TM21、TM26、TM27、TM28、TM31、TM32、TM34、TM40、TM43、TM44、TM48 | HM04 | 05 | 0 |
| 24 | arbok | TM06、TM08、TM09、TM10、TM15、TM16、TM21、TM26、TM27、TM28、TM31、TM32、TM34、TM40、TM43、TM44、TM48 | HM04 | 05 | 0 |
| 25 | pikachu | TM01、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM50 | HM04 | 04、09 | 0 |
| 26 | raichu | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM50 | HM04 | 04、09 | 0 |
| 27 | sandshrew | TM01、TM03、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM20、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM39、TM40、TM44、TM48 | HM01、HM04 | — | 0 |
| 28 | sandslash | TM01、TM03、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM20、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM39、TM40、TM44、TM48 | HM01、HM04 | — | 0 |
| 29 | nidoranf | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | — | 0 |
| 30 | nidorina | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | — | 0 |
| 31 | nidoqueen | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM23、TM24、TM25、TM26、TM27、TM28、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | 09、10、11 | 0 |
| 32 | nidoranm | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | — | 0 |
| 33 | nidorino | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | — | 0 |
| 34 | nidoking | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM23、TM24、TM25、TM26、TM27、TM28、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | 09、10、11 | 0 |
| 35 | clefairy | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM16、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 07、09、10、11 | 0 |
| 36 | clefable | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | HM04 | 07、09、10、11 | 0 |
| 37 | vulpix | TM05、TM06、TM08、TM09、TM10、TM16、TM22、TM28、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM43、TM44、TM50 | — | 08 | 0 |
| 38 | ninetales | TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM22、TM28、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM43、TM44、TM50 | — | 08 | 0 |
| 39 | jigglypuff | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM40、TM44、TM45、TM46、TM49、TM50 | HM04 | 09、10、11 | 0 |
| 40 | wigglytuff | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM40、TM44、TM45、TM46、TM49、TM50 | HM04 | 09、10、11 | 0 |
| 41 | zubat | TM03、TM04、TM06、TM08、TM09、TM10、TM21、TM30、TM31、TM32、TM33、TM34、TM39、TM41、TM42、TM43、TM44 | HM02 | — | 0 |
| 42 | golbat | TM03、TM04、TM06、TM08、TM09、TM10、TM15、TM21、TM30、TM31、TM32、TM33、TM34、TM39、TM41、TM42、TM43、TM44 | HM02 | — | 0 |
| 43 | oddish | TM03、TM06、TM09、TM10、TM21、TM22、TM31、TM32、TM33、TM34、TM43、TM44、TM49、TM50 | HM01 | 07 | 0 |
| 44 | gloom | TM03、TM06、TM09、TM10、TM21、TM22、TM31、TM32、TM33、TM34、TM43、TM44、TM49、TM50 | HM01 | 07 | 0 |
| 45 | vileplume | TM03、TM06、TM08、TM09、TM10、TM15、TM21、TM22、TM31、TM32、TM33、TM34、TM43、TM44、TM49、TM50 | HM01 | 07 | 0 |
| 46 | paras | TM03、TM06、TM08、TM09、TM10、TM18、TM20、TM21、TM22、TM28、TM31、TM32、TM33、TM34、TM40、TM41、TM44、TM50 | HM01 | — | 0 |
| 47 | parasect | TM03、TM06、TM08、TM09、TM10、TM15、TM18、TM20、TM21、TM22、TM28、TM31、TM32、TM33、TM34、TM40、TM41、TM44、TM50 | HM01 | — | 0 |
| 48 | venonat | TM04、TM06、TM09、TM10、TM21、TM22、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM41、TM44、TM46、TM49、TM50 | — | — | 0 |
| 49 | venomoth | TM04、TM06、TM09、TM10、TM15、TM21、TM22、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM41、TM44、TM46、TM49、TM50 | HM02 | 08 | 0 |
| 50 | diglett | TM06、TM08、TM09、TM10、TM20、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM41、TM44、TM48 | HM01 | — | 0 |
| 51 | dugtrio | TM06、TM08、TM09、TM10、TM15、TM20、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM41、TM44、TM48 | HM01 | — | 0 |
| 52 | meowth | TM06、TM08、TM09、TM10、TM11、TM12、TM16、TM20、TM24、TM25、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM41、TM42、TM43、TM44、TM50 | HM01 | 05 | 0 |
| 53 | persian | TM06、TM08、TM09、TM10、TM11、TM12、TM15、TM16、TM20、TM24、TM25、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM41、TM42、TM43、TM44、TM50 | HM01、HM04 | 05 | 0 |
| 54 | psyduck | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM28、TM29、TM31、TM32、TM34、TM39、TM40、TM41、TM44、TM46、TM50 | HM03、HM04、HM05 | 11 | 0 |
| 55 | golduck | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM28、TM29、TM31、TM32、TM34、TM39、TM40、TM41、TM44、TM46、TM50 | HM03、HM04、HM05 | 11 | 0 |
| 56 | mankey | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM39、TM40、TM41、TM44、TM48 | HM04 | 05、09、10、11 | 0 |
| 57 | primeape | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM39、TM40、TM41、TM44、TM48 | HM04 | 05、09、10、11 | 0 |
| 58 | growlithe | TM06、TM08、TM09、TM10、TM16、TM18、TM22、TM23、TM28、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM44 | HM04 | — | 0 |
| 59 | arcanine | TM06、TM08、TM09、TM10、TM15、TM16、TM18、TM22、TM23、TM28、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM44 | HM04 | — | 0 |
| 60 | poliwag | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM17、TM18、TM19、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM34、TM40、TM44、TM46 | HM03、HM04、HM05 | — | 0 |
| 61 | poliwhirl | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM17、TM18、TM19、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM34、TM40、TM44、TM46 | HM03、HM04、HM05 | 11 | 0 |
| 62 | poliwrath | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM17、TM18、TM19、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM34、TM40、TM44、TM46 | HM03、HM04、HM05 | 11 | 0 |
| 63 | abra | TM01、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM24、TM29、TM30、TM32、TM34、TM39、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 08、09、10、11 | 0 |
| 64 | kadabra | TM01、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM24、TM29、TM30、TM32、TM34、TM39、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 08、09、10、11 | 0 |
| 65 | alakazam | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM24、TM29、TM30、TM32、TM34、TM39、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 08、09、10、11 | 0 |
| 66 | machop | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM04 | 09、10、11 | 0 |
| 67 | machoke | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM04 | 09、10、11 | 0 |
| 68 | machamp | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM04 | 09、10、11 | 0 |
| 69 | bellsprout | TM03、TM06、TM09、TM10、TM21、TM22、TM31、TM32、TM33、TM44、TM50 | HM01 | — | 0 |
| 70 | weepinbell | TM03、TM06、TM09、TM10、TM21、TM22、TM31、TM32、TM33、TM44、TM50 | HM01 | — | 0 |
| 71 | victreebel | TM03、TM06、TM08、TM09、TM10、TM15、TM21、TM22、TM31、TM32、TM33、TM44、TM50 | HM01 | — | 0 |
| 72 | tentacool | TM03、TM06、TM09、TM10、TM11、TM12、TM13、TM14、TM21、TM30、TM31、TM32、TM33、TM34、TM40、TM44、TM45、TM46、TM49、TM50 | HM01、HM03、HM05 | 05、08 | 0 |
| 73 | tentacruel | TM03、TM06、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM21、TM30、TM31、TM32、TM33、TM34、TM40、TM44、TM45、TM46、TM49、TM50 | HM01、HM03、HM05 | 05、08 | 0 |
| 74 | geodude | TM01、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM44、TM47、TM48 | HM04 | 09、10 | 0 |
| 75 | graveler | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM44、TM47、TM48 | HM04 | 09、10 | 0 |
| 76 | golem | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM35、TM36、TM37、TM38、TM44、TM47、TM48 | HM04 | 09、10 | 0 |
| 77 | ponyta | TM05、TM06、TM07、TM08、TM09、TM10、TM16、TM22、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM44 | HM04 | — | 0 |
| 78 | rapidash | TM05、TM06、TM07、TM08、TM09、TM10、TM15、TM16、TM22、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM44 | HM04 | — | 0 |
| 79 | slowpoke | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM43、TM44、TM45、TM46、TM49、TM50 | HM03、HM04、HM05 | 08 | 0 |
| 80 | slowbro | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM43、TM44、TM45、TM46、TM49、TM50 | HM03、HM04、HM05 | 08、11 | 0 |
| 81 | magnemite | TM06、TM09、TM10、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM44、TM45、TM50 | — | — | 0 |
| 82 | magneton | TM06、TM09、TM10、TM15、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM44、TM45、TM50 | — | — | 0 |
| 83 | farfetchd | TM03、TM04、TM06、TM08、TM09、TM10、TM16、TM31、TM32、TM33、TM34、TM39、TM40、TM41、TM44 | HM01、HM02 | — | 0 |
| 84 | doduo | TM03、TM04、TM05、TM06、TM08、TM09、TM10、TM31、TM32、TM33、TM34、TM40、TM41、TM44 | HM02 | — | 0 |
| 85 | dodrio | TM03、TM04、TM05、TM06、TM08、TM09、TM10、TM15、TM31、TM32、TM33、TM34、TM40、TM41、TM44 | HM02 | — | 0 |
| 86 | seel | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM31、TM32、TM33、TM34、TM40、TM44 | HM03、HM05 | — | 0 |
| 87 | dewgong | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM31、TM32、TM33、TM34、TM40、TM44 | HM03、HM05 | — | 0 |
| 88 | grimer | TM01、TM06、TM08、TM09、TM10、TM12、TM21、TM24、TM25、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM44、TM47、TM48 | HM04 | 05、09、10、11 | 0 |
| 89 | muk | TM01、TM06、TM08、TM09、TM10、TM12、TM15、TM21、TM24、TM25、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM44、TM47、TM48 | HM04 | 05、09、10、11 | 0 |
| 90 | shellder | TM06、TM07、TM09、TM10、TM11、TM12、TM13、TM14、TM30、TM31、TM32、TM33、TM39、TM44、TM47 | HM03、HM05 | — | 0 |
| 91 | cloyster | TM06、TM07、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM30、TM31、TM32、TM33、TM39、TM44、TM47 | HM03、HM05 | — | 0 |
| 92 | gastly | TM06、TM21、TM24、TM25、TM29、TM30、TM31、TM32、TM42、TM43、TM44、TM46、TM47、TM49 | — | 07、08、09、10、11 | 0 |
| 93 | haunter | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM21、TM24、TM25、TM29、TM30、TM31、TM32、TM40、TM42、TM43、TM44、TM46、TM47、TM49 | HM04 | 07、08、09、10、11 | 0 |
| 94 | gengar | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM21、TM24、TM25、TM29、TM30、TM31、TM32、TM40、TM42、TM43、TM44、TM46、TM47、TM49 | HM04 | 07、08、09、10、11 | 0 |
| 95 | onix | TM03、TM06、TM07、TM08、TM09、TM10、TM15、TM16、TM18、TM23、TM26、TM27、TM28、TM31、TM32、TM34、TM35、TM36、TM40、TM44、TM47、TM48 | HM04 | — | 0 |
| 96 | drowzee | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 09、10、11 | 0 |
| 97 | hypno | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | HM04 | 09、10、11 | 0 |
| 98 | krabby | TM03、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM20、TM28、TM31、TM32、TM34、TM36、TM44 | HM01、HM03、HM05 | — | 0 |
| 99 | kingler | TM03、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM20、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM44 | HM01、HM03、HM04、HM05 | — | 0 |
| 100 | voltorb | TM06、TM09、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM47、TM50 | — | — | 0 |
| 101 | electrode | TM06、TM09、TM15、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM47、TM50 | — | — | 0 |
| 102 | exeggcute | TM03、TM06、TM09、TM10、TM21、TM22、TM29、TM31、TM32、TM33、TM34、TM42、TM44、TM46、TM47、TM50 | HM04 | — | 0 |
| 103 | exeggutor | TM03、TM05、TM06、TM09、TM10、TM15、TM21、TM22、TM29、TM31、TM32、TM33、TM34、TM40、TM42、TM44、TM46、TM47、TM50 | HM04 | — | 0 |
| 104 | cubone | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM13、TM14、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM41、TM44、TM48 | HM04 | 09、10 | 0 |
| 105 | marowak | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM41、TM44、TM48 | HM04 | 09、10 | 0 |
| 106 | hitmonlee | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM31、TM32、TM34、TM36、TM39、TM40、TM44、TM48 | HM04 | — | 0 |
| 107 | hitmonchan | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM31、TM32、TM34、TM36、TM39、TM40、TM44、TM48 | HM04 | 09、10、11 | 0 |
| 108 | lickitung | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM24、TM25、TM26、TM27、TM30、TM31、TM32、TM34、TM35、TM36、TM37、TM38、TM40、TM42、TM44、TM48 | HM01、HM03、HM04 | 05、09、10、11 | 0 |
| 109 | koffing | TM06、TM09、TM10、TM24、TM25、TM30、TM31、TM32、TM34、TM37、TM38、TM43、TM44、TM47、TM50 | — | 05 | 0 |
| 110 | weezing | TM06、TM09、TM10、TM15、TM24、TM25、TM30、TM31、TM32、TM34、TM37、TM38、TM43、TM44、TM47、TM50 | HM04 | 05 | 0 |
| 111 | rhyhorn | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM23、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM34、TM35、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | — | 0 |
| 112 | rhydon | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM23、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM34、TM35、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | 09、10、11 | 0 |
| 113 | chansey | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM42、TM44、TM45、TM46、TM48、TM49、TM50 | HM04 | 09、10、11 | 0 |
| 114 | tangela | TM03、TM06、TM08、TM09、TM10、TM15、TM21、TM22、TM31、TM32、TM34、TM35、TM40、TM44、TM50 | HM01 | — | 0 |
| 115 | kangaskhan | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM26、TM27、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM41、TM44、TM48 | HM03、HM04 | 09、10、11 | 0 |
| 116 | horsea | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM23、TM31、TM32、TM34、TM39、TM40、TM44 | HM03、HM05 | — | 0 |
| 117 | seadra | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM23、TM31、TM32、TM34、TM35、TM39、TM40、TM44 | HM03、HM05 | — | 0 |
| 118 | goldeen | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM31、TM32、TM34、TM39、TM40、TM44 | HM03、HM05 | — | 0 |
| 119 | seaking | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM31、TM32、TM34、TM39、TM40、TM44 | HM03、HM05 | — | 0 |
| 120 | staryu | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM46、TM49、TM50 | HM03、HM05 | — | 0 |
| 121 | starmie | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM46、TM49、TM50 | HM03、HM05 | — | 0 |
| 122 | mrmime | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM41、TM42、TM44、TM45、TM46、TM49、TM50 | — | 08、09、10、11 | 0 |
| 123 | scyther | TM03、TM04、TM06、TM09、TM10、TM15、TM17、TM18、TM19、TM20、TM31、TM32、TM34、TM39、TM40、TM41、TM44 | HM01、HM04 | — | 0 |
| 124 | jynx | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM17、TM18、TM19、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM42、TM44、TM46、TM50 | — | 08、11 | 0 |
| 125 | electabuzz | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM46、TM50 | HM04 | 09、10、11 | 0 |
| 126 | magmar | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM29、TM30、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM44、TM46 | HM04 | 09、10 | 0 |
| 127 | pinsir | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM41、TM44、TM48 | HM01、HM04 | — | 0 |
| 128 | tauros | TM01、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM22、TM24、TM25、TM26、TM27、TM30、TM31、TM32、TM34、TM36、TM40、TM44、TM45 | HM03、HM04 | — | 0 |
| 129 | magikarp | — | — | — | 0 |
| 130 | gyarados | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM23、TM24、TM25、TM26、TM27、TM31、TM32、TM33、TM34、TM37、TM38、TM40、TM41、TM43、TM44 | HM03、HM04、HM05 | 06 | 0 |
| 131 | lapras | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM22、TM23、TM24、TM25、TM29、TM31、TM32、TM33、TM34、TM35、TM40、TM44、TM46 | HM03、HM04、HM05 | — | 0 |
| 132 | ditto | — | — | — | 0 |
| 133 | eevee | TM05、TM06、TM08、TM09、TM10、TM16、TM28、TM31、TM32、TM33、TM34、TM39、TM40、TM44 | — | — | 0 |
| 134 | vaporeon | TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM28、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44 | HM03、HM04、HM05 | — | 0 |
| 135 | jolteon | TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM24、TM25、TM28、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM50 | HM04 | — | 0 |
| 136 | flareon | TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM28、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM44 | HM04 | — | 0 |
| 137 | porygon | TM06、TM09、TM10、TM13、TM14、TM15、TM16、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM41、TM43、TM44、TM45、TM46、TM49、TM50 | — | — | 0 |
| 138 | omanyte | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM26、TM27、TM31、TM32、TM33、TM34、TM35、TM36、TM44、TM48 | HM03、HM04、HM05 | — | 0 |
| 139 | omastar | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM17、TM19、TM26、TM27、TM31、TM32、TM33、TM34、TM35、TM36、TM44、TM48 | HM03、HM04、HM05 | — | 0 |
| 140 | kabuto | TM03、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM20、TM21、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM35、TM36、TM44、TM48 | HM03、HM05 | — | 0 |
| 141 | kabutops | TM02、TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM17、TM19、TM20、TM21、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM35、TM36、TM41、TM44、TM48 | HM01、HM03、HM05 | — | 0 |
| 142 | aerodactyl | TM02、TM03、TM04、TM06、TM09、TM10、TM15、TM16、TM19、TM23、TM26、TM27、TM32、TM34、TM35、TM36、TM37、TM38、TM39、TM40、TM41、TM44、TM48 | HM02、HM04 | — | 0 |
| 143 | snorlax | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM22、TM24、TM25、TM26、TM27、TM29、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM46、TM48 | HM03、HM04 | 05、09、10、11 | 0 |
| 144 | articuno | TM04、TM06、TM09、TM10、TM11、TM13、TM14、TM15、TM31、TM32、TM33、TM34、TM39、TM41、TM44、TM46 | HM02 | — | 0 |
| 145 | zapdos | TM04、TM06、TM09、TM10、TM15、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM41、TM44、TM45、TM49、TM50 | HM02 | — | 0 |
| 146 | moltres | TM04、TM06、TM09、TM10、TM15、TM22、TM23、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM41、TM44、TM50 | HM02 | — | 0 |
| 147 | dratini | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM23、TM24、TM25、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM44、TM45、TM46 | HM03、HM05 | 06 | 0 |
| 148 | dragonair | TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM23、TM24、TM25、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM44、TM45、TM46 | HM03、HM05 | 06 | 0 |
| 149 | dragonite | TM02、TM04、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM20、TM23、TM24、TM25、TM26、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM44、TM45、TM46 | HM02、HM03、HM04、HM05 | 06、09、10、11 | 0 |
| 150 | mewtwo | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM39、TM40、TM41、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | HM04 | 08、09、10、11 | 0 |
| 151 | mew | TM01、TM02、TM03、TM04、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM21、TM22、TM23、TM24、TM25、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM35、TM36、TM37、TM38、TM39、TM40、TM41、TM42、TM43、TM44、TM45、TM46、TM47、TM48、TM49、TM50 | HM01、HM02、HM03、HM04、HM05 | 01、02、03、05、06、07、08、09、10、11 | 1 |
| 152 | lugia | TM04、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM22、TM23、TM24、TM25、TM26、TM27、TM29、TM30、TM31、TM32、TM33、TM34、TM35、TM36、TM40、TM41、TM42、TM44、TM45、TM46、TM50 | HM02、HM03、HM04、HM05 | — | 0 |
| 153 | houndour | TM06、TM08、TM09、TM10、TM16、TM18、TM22、TM23、TM28、TM30、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM42、TM43、TM44 | HM04 | 08 | 0 |
| 154 | houndoom | TM06、TM08、TM09、TM10、TM15、TM16、TM18、TM22、TM23、TM28、TM30、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM42、TM43、TM44 | HM04 | 08 | 0 |
| 155 | murkrow | TM04、TM06、TM09、TM10、TM18、TM29、TM30、TM31、TM32、TM34、TM39、TM41、TM42、TM43、TM44、TM45 | HM02 | 07、08 | 0 |
| 156 | honchkrow | TM04、TM06、TM09、TM10、TM15、TM18、TM29、TM30、TM31、TM32、TM34、TM39、TM41、TM42、TM43、TM44、TM45 | HM02 | 07、08 | 0 |
| 157 | heracross | TM03、TM05、TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM41、TM44、TM48 | HM01、HM04 | — | 0 |
| 158 | espeon | TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM42、TM44、TM46、TM49、TM50 | HM04 | 08 | 0 |
| 159 | umbreon | TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM42、TM43、TM44、TM46、TM50 | HM04 | 07、08 | 0 |
| 160 | glaceon | TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM28、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44 | HM04 | — | 0 |
| 161 | leafeon | TM03、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM21、TM22、TM28、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM41、TM44、TM50 | HM04 | — | 0 |
| 162 | sylveon | TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM42、TM44、TM46、TM49、TM50 | HM04 | 07 | 0 |
| 163 | scizor | TM03、TM04、TM06、TM09、TM10、TM15、TM17、TM18、TM19、TM20、TM31、TM32、TM34、TM39、TM40、TM41、TM44 | HM01、HM04 | — | 0 |
| 164 | steelix | TM03、TM06、TM07、TM08、TM09、TM10、TM15、TM16、TM18、TM23、TM26、TM27、TM28、TM31、TM32、TM34、TM35、TM36、TM40、TM44、TM47、TM48 | HM04 | — | 0 |
| 165 | crobat | TM03、TM04、TM06、TM08、TM09、TM10、TM15、TM21、TM30、TM31、TM32、TM33、TM34、TM39、TM41、TM42、TM43、TM44 | HM02 | — | 0 |
| 166 | politoed | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM17、TM18、TM19、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM34、TM40、TM44、TM46 | HM03、HM04、HM05 | 11 | 0 |
| 167 | slowking | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM26、TM27、TM28、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM40、TM41、TM43、TM44、TM45、TM46、TM49、TM50 | HM03、HM04、HM05 | 08、11 | 0 |
| 168 | bellossom | TM06、TM08、TM10、TM15、TM21、TM22、TM32、TM39、TM44、TM49、TM50 | HM01 | 07 | 0 |
| 169 | kingdra | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM23、TM31、TM32、TM34、TM35、TM39、TM40、TM44 | HM03、HM05 | 06 | 0 |
| 170 | blissey | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM42、TM44、TM45、TM46、TM48、TM49、TM50 | HM04 | 09、10、11 | 0 |
| 171 | porygon2 | TM06、TM09、TM10、TM13、TM14、TM15、TM16、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM41、TM43、TM44、TM45、TM46、TM49、TM50 | — | — | 0 |
| 172 | porygonz | TM06、TM09、TM10、TM13、TM14、TM15、TM16、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM41、TM43、TM44、TM45、TM46、TM49、TM50 | — | — | 0 |
| 173 | magmortar | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM29、TM30、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM44、TM46 | HM04 | 09、10 | 0 |
| 174 | electivire | TM01、TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM46、TM50 | HM04 | 09、10、11 | 0 |
| 175 | magnezone | TM06、TM09、TM10、TM15、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM44、TM45、TM50 | — | — | 0 |
| 176 | rhyperior | TM01、TM03、TM05、TM06、TM07、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM23、TM24、TM25、TM26、TM27、TM28、TM31、TM32、TM34、TM35、TM36、TM37、TM38、TM40、TM44、TM48 | HM01、HM03、HM04 | 09、10、11 | 0 |
| 177 | tangrowth | TM03、TM06、TM08、TM09、TM10、TM15、TM21、TM22、TM31、TM32、TM34、TM35、TM40、TM44、TM50 | HM01、HM04 | — | 0 |
| 178 | lickilicky | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM24、TM25、TM26、TM27、TM30、TM31、TM32、TM34、TM35、TM36、TM37、TM38、TM40、TM42、TM44、TM48 | HM01、HM03、HM04 | 05、09、10、11 | 0 |
| 179 | togepi | TM05、TM06、TM08、TM09、TM10、TM11、TM18、TM22、TM29、TM30、TM31、TM32、TM34、TM37、TM38、TM39、TM40、TM42、TM44、TM45、TM46、TM49、TM50 | — | — | 0 |
| 180 | togetic | TM04、TM05、TM06、TM08、TM09、TM10、TM11、TM15、TM18、TM19、TM22、TM23、TM29、TM30、TM31、TM32、TM34、TM37、TM38、TM39、TM40、TM41、TM42、TM44、TM45、TM46、TM49、TM50 | HM02 | — | 0 |
| 181 | togekiss | TM04、TM06、TM08、TM09、TM10、TM11、TM15、TM18、TM19、TM22、TM23、TM29、TM30、TM31、TM32、TM34、TM37、TM38、TM39、TM40、TM41、TM42、TM44、TM45、TM46、TM49、TM50 | HM02 | — | 0 |
| 182 | sneasel | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM13、TM14、TM16、TM20、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM41、TM43、TM44、TM46 | HM01、HM03、HM04 | 07、08、11 | 0 |
| 183 | weavile | TM01、TM03、TM05、TM06、TM08、TM09、TM10、TM13、TM14、TM15、TM16、TM20、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM41、TM43、TM44、TM46 | HM01、HM03、HM04 | 07、08、11 | 0 |
| 184 | skarmory | TM03、TM04、TM06、TM09、TM10、TM15、TM16、TM17、TM18、TM19、TM23、TM26、TM27、TM31、TM32、TM33、TM34、TM36、TM39、TM40、TM41、TM43、TM44、TM48、TM50 | HM01、HM02、HM04 | — | 0 |
| 185 | misdreavus | TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM21、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM41、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 07、08 | 0 |
| 186 | mismagius | TM06、TM08、TM09、TM10、TM15、TM17、TM18、TM19、TM21、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM41、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 07、08 | 0 |
| 187 | miltank | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM18、TM19、TM22、TM24、TM25、TM26、TM27、TM30、TM31、TM32、TM34、TM36、TM40、TM44、TM45 | HM03、HM04 | 09 | 0 |
| 188 | chinchou | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM24、TM25、TM30、TM31、TM32、TM33、TM34、TM44、TM45、TM46、TM49、TM50 | HM03、HM05 | — | 0 |
| 189 | lanturn | TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM24、TM25、TM30、TM31、TM32、TM33、TM34、TM44、TM45、TM46、TM49、TM50 | HM03、HM04、HM05 | — | 0 |
| 190 | slugma | TM06、TM08、TM09、TM10、TM18、TM22、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM47、TM48 | HM04 | 05 | 0 |
| 191 | magcargo | TM06、TM08、TM09、TM10、TM15、TM18、TM22、TM26、TM27、TM28、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM47、TM48 | HM04 | 05 | 0 |
| 192 | torkoal | TM05、TM06、TM08、TM09、TM10、TM15、TM16、TM22、TM23、TM26、TM27、TM28、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM44、TM48 | HM04 | 08 | 0 |
| 193 | latias | TM02、TM03、TM04、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM22、TM23、TM24、TM25、TM26、TM27、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM41、TM42、TM44、TM45、TM46、TM50 | HM02、HM03、HM05 | 06 | 0 |
| 194 | latios | TM02、TM03、TM04、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM15、TM16、TM22、TM23、TM24、TM25、TM26、TM27、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM41、TM42、TM44、TM45、TM46、TM50 | HM02、HM03、HM05 | 06 | 0 |
| 195 | hitmontop | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM31、TM32、TM34、TM36、TM39、TM40、TM44、TM48 | HM04 | — | 0 |
| 196 | tyrogue | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM26、TM27、TM31、TM32、TM34、TM36、TM39、TM40、TM44、TM48 | HM04 | — | 0 |
| 197 | pichu | TM01、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM24、TM25、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM50 | — | 04、09 | 0 |
| 198 | cleffa | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM16、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM40、TM42、TM43、TM44、TM45、TM46、TM49、TM50 | — | 07、09、10、11 | 0 |
| 199 | igglybuff | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM37、TM38、TM40、TM44、TM45、TM46、TM49、TM50 | — | 09、10、11 | 0 |
| 200 | smoochum | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM17、TM18、TM19、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM42、TM44、TM46、TM50 | — | 08、11 | 0 |
| 201 | elekid | TM01、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM39、TM40、TM44、TM45、TM46、TM50 | HM04 | 09、10、11 | 0 |
| 202 | magby | TM01、TM05、TM06、TM08、TM09、TM10、TM16、TM17、TM18、TM19、TM29、TM30、TM31、TM32、TM34、TM36、TM37、TM38、TM40、TM44、TM46 | HM04 | 09、10 | 0 |
| 203 | mime_jr | TM01、TM05、TM06、TM08、TM09、TM10、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM40、TM41、TM42、TM44、TM45、TM46、TM49、TM50 | — | 09、10、11 | 0 |
| 204 | happiny | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM13、TM14、TM16、TM17、TM18、TM19、TM22、TM24、TM25、TM29、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM42、TM44、TM45、TM46、TM48、TM49、TM50 | HM04 | 09、10、11 | 0 |
| 205 | munchlax | TM01、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM22、TM24、TM25、TM26、TM27、TM29、TM30、TM31、TM32、TM33、TM34、TM36、TM37、TM38、TM40、TM44、TM46、TM48 | HM03、HM04 | 05、09、10、11 | 0 |
| 206 | zigzagoon | TM02、TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM44、TM45 | HM01、HM03、HM04 | — | 0 |
| 207 | linoone | TM02、TM03、TM05、TM06、TM08、TM09、TM10、TM11、TM12、TM13、TM14、TM15、TM16、TM17、TM18、TM19、TM20、TM24、TM25、TM28、TM30、TM31、TM32、TM34、TM39、TM40、TM44、TM45 | HM01、HM03、HM04 | — | 0 |
| 208 | hooh | TM04、TM06、TM09、TM10、TM15、TM22、TM23、TM31、TM32、TM33、TM34、TM37、TM38、TM39、TM41、TM44、TM50 | HM02 | — | 0 |

## 12. 需要特别注意的源码事实

- RPP `data/moves.asm` 的每行首字段是**旧动画兼容ID**，不是扩展后的真实招式身份；真实身份以 `constants/move_constants.asm` 的编号顺序为准。
- RPP `data/tms.asm` 顺序是 TM01–TM50 后接 HM01–HM05；每只宝可梦的 `tmlearn` 机器位按1–55编号。
- RPP `data/baseStats/*.asm` 每只宝可梦有7条 `tmlearn`（机器位）和2条 `m_tutor`（Tutor 1–16）；当前 `data/base_stats_tutor_extensions.asm` 只有终止符。
- RPP Mew 的最后一个 `tmlearn` 还设置了第56位；当前并没有第56个机器槽，按保留位记录，不将其当作HM06。
- RPP `FEATURES.md` 记载 Flash 是TM而不是HM；源码也显示 TM50=FLASH，HM05=DIVE（未开放/Unused），Flash仍有Party field menu入口。
- RPP当前明确的地图技能路径包括 Cut、Fly、Surf、Strength、Flash、Headbutt；Dig、Teleport、Softboiled也有Party field menu入口。Dive标注Unused；未检出Whirlpool/Waterfall的地图入口；Rock Smash没有招式常量且TODO仍延期。
- 兼容物种数的分母不同：Red 151、Gold 251、RPP 208；比例可作参考，但物种集合不同，不能只凭数量判断兼容名单一致。

## 13. 推荐下一步

**先做决策，不直接改代码：**
1. 选定一份全游戏共用的50 TM基础表。关东和城都共用背包/机器槽位，不建议同一TM在不同地区教不同招式。
2. 先审查RPP当前TM中最明显失衡的项目（尤其TM12浊流在月见山早期获得），再决定恢复Red原招式、采用Gold招式或保留RPP招式。
3. 每个机器改动明确两项：机器槽位是否换招式；208只宝可梦的兼容位是否沿用RPP当前自定义分布。不要默认两者一起恢复原版。
4. 二代招式中不适合做机器的，放进Tutor候选池；先评估Tutor 12–16，暂不启用17–32。
5. 最后单独规划HM05/Flash、Whirlpool、Waterfall和Rock Smash地图功能；碎岩仍是独立事项，本表不决定槽位。

## 14. 来源文件

- RPP：`constants/move_constants.asm`、`data/moves.asm`、`text/move_names.asm`、`data/tms.asm`、`data/move_tutors.asm`、`data/baseStats/*.asm`、`data/evos_moves.asm`、`engine/overworld/field_moves.asm`、`engine/menu/start_sub_menus.asm`、`engine/menu/bills_pc.asm`、`engine/menu/text_box.asm`、`FEATURES.md`、`TODO.md`。
- Gold：`constants/move_constants.asm`、`data/moves/moves.asm`、`constants/item_constants.asm`、`data/pokemon/base_stats/*.asm`。
- Red：`constants/move_constants.asm`、`constants/item_constants.asm`、`data/pokemon/base_stats/*.asm`。
- 中文招式名是便于阅读的参考译名；英文常量与源代码编号为核对依据。
