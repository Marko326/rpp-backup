# TM/HM 原版恢复与影响评估｜红版、旧 Furret、RPP REF-371、火红

> 资料来源：用户提供的四份工程源码；只检查，未修改游戏。

## 总览与读表说明

- **原版红版 50 TM / 5 HM；RPP REF-371 50 TM / 5 HM；火红 50 TM / 8 HM**（火红另多 HM06 碎岩、HM07 攀瀑、HM08 潜水）。
- **RPP 与初代红版相同 TM 32 个，替换 18 个；另 HM05 从闪光变为潜水。** 旧 Furret 是另一份改造项目，不代表原版。
- **重要**：TM/HM 编号是机器槽位，不是招式内部编号。更换 `data/tms.asm` 的绑定，会改变该机器教的招式；宝可梦可学性按机器位索引，要单独验证。
- **RPP 上传 ZIP 缺少 `data/baseStats/*.asm`**（虽在 `data/base_stats.asm` 被 INCLUDE 引用），所以无法核算 REF-371 每只宝可梦的 TM/HM 可学性；表中留空，不用旧 Furret 冒充。
- 可学数量统计仅来自：红版 **151** 个物种基础数据文件、旧 Furret **256** 个基础数据文件、火红 **412** 条物种/形态记录；统计口径不同，**不可直接按数量比较可学范围**。
- RPP 获取处来自 `data/tms.asm` 的**注释**；对少数早期关键地点另外核对了地图物件/奖励脚本。
- 红版/RPP 威力引用各自招式数据表，**0=变化类招式**；没有 RPP 对应机器的火红额外 HM 显示 “—”。
- “低对话风险”表示未查到相应招式名称直写文本，**不等于**全局文案/存档/学习兼容已经验证无问题。

## 50 TM + 8 HM 四项目完整对照（XLSX「机器总表」同数据）

| 编号 | 红版原招式 | 旧Furret | RPP REF-371 | 火红 FRLG | RPP对红版 | RPP获取处（源码注释） | 红版威力 | RPP威力 | 红版可学数（151） | 旧项目可学数（256） | 火红可学数（412） | RPP可学数 | 对话风险 | 玩法风险 | 处理建议 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TM01 | 百万吨重拳 (MEGA_PUNCH) | 爆裂拳 (DYNAMICPUNCH) | 爆裂拳 (DYNAMICPUNCH) | 真气拳 (FOCUS_PUNCH) | 已替换 | Safari Zone | 80 | 100 | 48 | 102 | 115 | 无法核实（缺 baseStats） | 低 | 中 | 后续讨论 |
| TM02 | 旋风刀 (RAZOR_WIND) | 龙爪 (DRAGON_CLAW) | 龙爪 (DRAGON_CLAW) | 龙爪 (DRAGON_CLAW) | 已替换 | Rocket Hideout, Celadon Dept | 80 | 80 | 17 | 31 | 19 | 无法核实（缺 baseStats） | 低 | 中 | 后续讨论 |
| TM03 | 剑舞 (SWORDS_DANCE) | 剑舞 (SWORDS_DANCE) | 剑舞 (SWORDS_DANCE) | 水之波动 (WATER_PULSE) | 原位保留 | Silph Co | 0 | 0 | 28 | 99 | 152 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM04 | 吹飞 (WHIRLWIND) | 钢翼 (STEEL_WING) | 钢翼 (STEEL_WING) | 冥想 (CALM_MIND) | 已替换 | Route 4 | 0 | 80 | 17 | 45 | 61 | 无法核实（缺 baseStats） | 低 | 高 | 优先核查 |
| TM05 | 百万吨重踢 (MEGA_KICK) | 直冲钻 (DRILL_RUN) | 百万吨重踢 (MEGA_KICK) | 吼叫 (ROAR) | 原位保留 | Celadon Dept | 120 | 120 | 47 | 50 | 83 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM06 | 剧毒 (TOXIC) | 剧毒 (TOXIC) | 剧毒 (TOXIC) | 剧毒 (TOXIC) | 原位保留 | Koga Prize | 0 | 0 | 145 | 247 | 372 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM07 | 角钻 (HORN_DRILL) | 角钻 (HORN_DRILL) | 角钻 (HORN_DRILL) | 冰雹 (HAIL) | 原位保留 | Rocket Hideout | 1 | 1 | 19 | 36 | 96 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM08 | 泰山压顶 (BODY_SLAM) | 泰山压顶 (BODY_SLAM) | 泰山压顶 (BODY_SLAM) | 健美 (BULK_UP) | 原位保留 | SS Anne | 85 | 85 | 104 | 200 | 30 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM09 | 猛撞 (TAKE_DOWN) | 铁头 (IRON_HEAD) | 猛撞 (TAKE_DOWN) | 种子机关枪 (BULLET_SEED) | 原位保留 | Silph Co, Celadon Dept | 90 | 90 | 139 | 233 | 44 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM10 | 舍身冲撞 (DOUBLE_EDGE) | 舍身冲撞 (DOUBLE_EDGE) | 舍身冲撞 (DOUBLE_EDGE) | 觉醒力量 (HIDDEN_POWER) | 原位保留 | Rocket Hideout | 100 | 120 | 137 | 239 | 372 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM11 | 泡沫光线 (BUBBLEBEAM) | 泡沫光线 (BUBBLEBEAM) | 水之波动 (WATER_PULSE) | 大晴天 (SUNNY_DAY) | 已替换 | Misty Prize | 65 | 60 | 57 | 101 | 283 | 无法核实（缺 baseStats） | 高 | 中 | 连文案一起评估 |
| TM12 | 水枪 (WATER_GUN) | 浊流 (MUDDY_WATER) | 浊流 (MUDDY_WATER) | 挑衅 (TAUNT) | 已替换 | Mt Moon | 40 | 90 | 57 | 86 | 79 | 无法核实（缺 baseStats） | 低 | 高 | 优先恢复候选 |
| TM13 | 冰冻光束 (ICE_BEAM) | 冰冻光束 (ICE_BEAM) | 冰冻光束 (ICE_BEAM) | 冰冻光束 (ICE_BEAM) | 原位保留 | Celadon Dept Roof | 95 | 90 | 56 | 109 | 153 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM14 | 暴风雪 (BLIZZARD) | 暴风雪 (BLIZZARD) | 暴风雪 (BLIZZARD) | 暴风雪 (BLIZZARD) | 原位保留 | Pokemon Mansion | 120 | 110 | 59 | 109 | 141 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM15 | 破坏光线 (HYPER_BEAM) | 破坏光线 (HYPER_BEAM) | 破坏光线 (HYPER_BEAM) | 破坏光线 (HYPER_BEAM) | 原位保留 | Beach House | 150 | 150 | 76 | 140 | 189 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM16 | 聚宝功 (PAY_DAY) | 毒击 (POISON_JAB) | 铁尾 (IRON_TAIL) | 光墙 (LIGHT_SCREEN) | 已替换 | Route 12 | 40 | 100 | 18 | 69 | 82 | 无法核实（缺 baseStats） | 低 | 中 | 后续讨论 |
| TM17 | 地狱翻滚 (SUBMISSION) | 地狱翻滚 (SUBMISSION) | 地狱翻滚 (SUBMISSION) | 守住 (PROTECT) | 原位保留 | Celadon Dept | 80 | 80 | 53 | 111 | 372 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM18 | 双倍奉还 (COUNTER) | 双倍奉还 (COUNTER) | 双倍奉还 (COUNTER) | 求雨 (RAIN_DANCE) | 原位保留 | Celadon Dept | 1 | 1 | 46 | 141 | 268 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM19 | 地球上投 (SEISMIC_TOSS) | 波导弹 (AURA_SPHERE) | 地球上投 (SEISMIC_TOSS) | 终极吸取 (GIGA_DRAIN) | 原位保留 | Route 25 | 1 | 1 | 53 | 111 | 87 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM20 | 愤怒 (RAGE) | 金属爪 (METAL_CLAW) | 金属爪 (METAL_CLAW) | 神秘守护 (SAFEGUARD) | 已替换 | Route 15 | 20 | 50 | 145 | 68 | 77 | 无法核实（缺 baseStats） | 低 | 低 | 后续讨论 |
| TM21 | 超级吸取 (MEGA_DRAIN) | Frenzy Drain（自定义） (FRENZY_DRAIN) | 终极吸取 (GIGA_DRAIN) | 迁怒 (FRUSTRATION) | 已替换 | Erika Prize | 40 | 75 | 29 | 56 | 372 | 无法核实（缺 baseStats） | 高 | 中 | 连文案一起评估 |
| TM22 | 日光束 (SOLARBEAM) | 日光束 (SOLARBEAM) | 日光束 (SOLARBEAM) | 日光束 (SOLAR_BEAM) | 原位保留 | Pokemon Mansion | 120 | 200 | 26 | 82 | 124 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM23 | 龙之怒 (DRAGON_RAGE) | 龙之波动 (DRAGON_PULSE) | 龙息 (DRAGONBREATH) | 铁尾 (IRON_TAIL) | 已替换 | Victory Road | 1 | 60 | 12 | 39 | 142 | 无法核实（缺 baseStats） | 低 | 中 | 后续讨论 |
| TM24 | 十万伏特 (THUNDERBOLT) | 十万伏特 (THUNDERBOLT) | 十万伏特 (THUNDERBOLT) | 十万伏特 (THUNDERBOLT) | 原位保留 | Lt Surge Prize | 95 | 90 | 50 | 96 | 107 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM25 | 打雷 (THUNDER) | 打雷 (THUNDER) | 打雷 (THUNDER) | 打雷 (THUNDER) | 原位保留 | Power Plant | 120 | 110 | 50 | 90 | 101 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM26 | 地震 (EARTHQUAKE) | 地震 (EARTHQUAKE) | 地震 (EARTHQUAKE) | 地震 (EARTHQUAKE) | 原位保留 | Silph Co | 100 | 100 | 30 | 97 | 128 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM27 | 地裂 (FISSURE) | 热沙大地 (SCORCHING_SANDS) | 地裂 (FISSURE) | 报恩 (RETURN) | 原位保留 | Giovanni Prize | 1 | 1 | 30 | 31 | 372 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM28 | 挖洞 (DIG) | 挖洞 (DIG) | 挖洞 (DIG) | 挖洞 (DIG) | 原位保留 | Cerulean City | 100 | 80 | 40 | 109 | 158 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM29 | 精神强念 (PSYCHIC_M) | 精神强念 (PSYCHIC_M) | 精神强念 (PSYCHIC_M) | 精神强念 (PSYCHIC) | 原位保留 | Saffron City | 90 | 90 | 34 | 82 | 90 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM30 | 瞬间移动 (TELEPORT) | 暗影球 (SHADOW_BALL) | 暗影球 (SHADOW_BALL) | 暗影球 (SHADOW_BALL) | 已替换 | Route 9 | 0 | 80 | 32 | 116 | 131 | 无法核实（缺 baseStats） | 低 | 高 | 先核对地图效果 |
| TM31 | 模仿 (MIMIC) | 模仿 (MIMIC) | 模仿 (MIMIC) | 劈瓦 (BRICK_BREAK) | 原位保留 | Saffron City | 0 | 0 | 145 | 239 | 130 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM32 | 影子分身 (DOUBLE_TEAM) | 影子分身 (DOUBLE_TEAM) | 影子分身 (DOUBLE_TEAM) | 影子分身 (DOUBLE_TEAM) | 原位保留 | Safari Zone, Celadon Dept | 0 | 0 | 145 | 247 | 372 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM33 | 反射壁 (REFLECT) | 反射壁 (REFLECT) | 反射壁 (REFLECT) | 反射壁 (REFLECT) | 原位保留 | Power Plant, Celadon Dept | 0 | 0 | 89 | 143 | 68 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM34 | 忍耐 (BIDE) | 头锤 (HEADBUTT) | 头锤 (HEADBUTT) | 电击波 (SHOCK_WAVE) | 已替换 | Mt Moon, Celadon Dept | 0 | 70 | 145 | 230 | 122 | 无法核实（缺 baseStats） | 低 | 高 | 优先核查 |
| TM35 | 挥指 (METRONOME) | 挥指 (METRONOME) | 原始之力 (ANCIENTPOWER) | 喷射火焰 (FLAMETHROWER) | 已替换 | Pokemon Lab | 0 | 60 | 28 | 113 | 97 | 无法核实（缺 baseStats） | 高 | 中 | 连文案一起评估 |
| TM36 | 自爆 (SELFDESTRUCT) | 岩石封锁 (ROCK_TOMB) | 岩石封锁 (ROCK_TOMB) | 污泥炸弹 (SLUDGE_BOMB) | 已替换 | Brock Prize | 130 | 60 | 20 | 99 | 70 | 无法核实（缺 baseStats） | 高 | 高 | 不宜单独替换 |
| TM37 | 炸蛋 (EGG_BOMB) | 喷射火焰 (FLAMETHROWER) | 喷射火焰 (FLAMETHROWER) | 沙暴 (SANDSTORM) | 已替换 | Celadon Prize Exchange | 100 | 90 | 4 | 83 | 94 | 无法核实（缺 baseStats） | 中 | 中 | 后续讨论 |
| TM38 | 大字爆炎 (FIRE_BLAST) | 大字爆炎 (FIRE_BLAST) | 大字爆炎 (FIRE_BLAST) | 大字爆炎 (FIRE_BLAST) | 原位保留 | Blaine Prize | 120 | 110 | 46 | 83 | 94 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM39 | 高速星星 (SWIFT) | 高速星星 (SWIFT) | 高速星星 (SWIFT) | 岩石封锁 (ROCK_TOMB) | 原位保留 | Route 12 | 60 | 60 | 63 | 137 | 116 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM40 | 火箭头锤 (SKULL_BASH) | 火箭头锤 (SKULL_BASH) | 火箭头锤 (SKULL_BASH) | 燕返 (AERIAL_ACE) | 原位保留 | Safari Zone | 100 | 130 | 99 | 188 | 129 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM41 | 生蛋 (SOFTBOILED) | 双翼 (DUAL_WINGBEAT) | 燕返 (AERIAL_ACE) | 无理取闹 (TORMENT) | 已替换 | Celadon Dept | 0 | 60 | 2 | 35 | 71 | 无法核实（缺 baseStats） | 中 | 高 | 先核对野外效果 |
| TM42 | 食梦 (DREAM_EATER) | 食梦 (DREAM_EATER) | 食梦 (DREAM_EATER) | 硬撑 (FACADE) | 原位保留 | Viridian City | 100 | 100 | 6 | 59 | 372 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM43 | 神鸟猛击 (SKY_ATTACK) | 恶之波动 (DARK_PULSE) | 恶之波动 (DARK_PULSE) | 秘密之力 (SECRET_POWER) | 已替换 | Celadon City | 140 | 80 | 12 | 60 | 372 | 无法核实（缺 baseStats） | 高 | 中 | 连文案一起评估 |
| TM44 | 睡觉 (REST) | 睡觉 (REST) | 睡觉 (REST) | 睡觉 (REST) | 原位保留 | SS Anne | 0 | 0 | 145 | 249 | 372 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM45 | 电磁波 (THUNDER_WAVE) | 电磁波 (THUNDER_WAVE) | 电磁波 (THUNDER_WAVE) | 迷人 (ATTRACT) | 原位保留 | Route 24 | 0 | 0 | 30 | 75 | 338 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM46 | 精神波 (PSYWAVE) | 精神波 (PSYWAVE) | 精神波 (PSYWAVE) | 小偷 (THIEF) | 原位保留 | Sabrina Prize | 1 | 1 | 34 | 82 | 173 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM47 | 大爆炸 (EXPLOSION) | 大爆炸 (EXPLOSION) | 大爆炸 (EXPLOSION) | 钢翼 (STEEL_WING) | 原位保留 | Victory Road | 170 | 250 | 18 | 27 | 43 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM48 | 岩崩 (ROCK_SLIDE) | 岩崩 (ROCK_SLIDE) | 岩崩 (ROCK_SLIDE) | 特性互换 (SKILL_SWAP) | 原位保留 | Celadon Dept Roof | 75 | 75 | 22 | 91 | 50 | 无法核实（缺 baseStats） | 未专项核查 | 未专项核查 | 维持现状 |
| TM49 | 三重攻击 (TRI_ATTACK) | 魔法闪耀 (DAZZLINGLEAM) | 魔法闪耀 (DAZZLINGLEAM) | 抢夺 (SNATCH) | 已替换 | Celadon Dept Roof | 80 | 80 | 21 | 58 | 54 | 无法核实（缺 baseStats） | 高 | 中 | 连文案一起评估 |
| TM50 | 替身 (SUBSTITUTE) | 替身 (SUBSTITUTE) | 闪光 (FLASH) | 过热 (OVERHEAT) | 已替换 | Route 2 | 0 | 0 | 145 | 249 | 35 | 无法核实（缺 baseStats） | 高 | 高 | 暂缓，独立专题 |
| HM01 | 居合斩 (CUT) | 居合斩 (CUT) | 居合斩 (CUT) | 居合斩 (CUT) | 原位保留 | SS Anne | 50 | 50 | 27 | 80 | 113 | 无法核实（缺 baseStats） | — | — | 火红资料仅供参考 |
| HM02 | 飞翔 (FLY) | 飞翔 (FLY) | 飞翔 (FLY) | 飞翔 (FLY) | 原位保留 | Route 16 | 70 | 90 | 13 | 41 | 38 | 无法核实（缺 baseStats） | — | — | 火红资料仅供参考 |
| HM03 | 冲浪 (SURF) | 冲浪 (SURF) | 冲浪 (SURF) | 冲浪 (SURF) | 原位保留 | Safari Zone Secret House | 95 | 90 | 41 | 85 | 101 | 无法核实（缺 baseStats） | — | — | 火红资料仅供参考 |
| HM04 | 怪力 (STRENGTH) | 怪力 (STRENGTH) | 怪力 (STRENGTH) | 怪力 (STRENGTH) | 原位保留 | Fuchsia City | 80 | 80 | 56 | 154 | 190 | 无法核实（缺 baseStats） | — | — | 火红资料仅供参考 |
| HM05 | 闪光 (FLASH) | 闪光 (FLASH) | 潜水 (DIVE) | 闪光 (FLASH) | 已替换 | Not available until v3, Sorry | 0 | 80 | 27 | 108 | 155 | 无法核实（缺 baseStats） | 高 | 高 | 单独处理 |
| HM06 | — | — | 未配置 | 碎岩 (ROCK_SMASH) | 火红独有HM | —（RPP 无此 HM） | — | — | — | — | 208 | — | — | — | 火红资料仅供参考 |
| HM07 | — | — | 未配置 | 攀瀑 (WATERFALL) | 火红独有HM | —（RPP 无此 HM） | — | — | — | — | 74 | — | — | — | 火红资料仅供参考 |
| HM08 | — | — | 未配置 | 潜水 (DIVE) | 火红独有HM | —（RPP 无此 HM） | — | — | — | — | 76 | — | — | — | 火红资料仅供参考 |

## 18 项 TM 变更及 HM05 关联影响（XLSX「变更评估」同数据）

> 共 19 条：18 个改过的 TM + 1 个关键 HM05。
| 编号 | 红版原招式 | RPP目前招式 | 红版威力 | RPP威力 | RPP获取处（源码注释） | 对话风险 | 玩法风险 | 具体原因/已核实线索 | 要检查的关联项 | 建议 | REF-371核对文件 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TM01 | 百万吨重拳 (MEGA_PUNCH) | 爆裂拳 (DYNAMICPUNCH) | 80 | 100 | Safari Zone | 低 | 中 | 狩猎区等晚期地点；主要是攻击招式更换，暂无专门台词证据 | 替换技能属性与学习者变化；需核对旧存档已学招式 | 后续讨论 | data/tms.asm |
| TM02 | 旋风刀 (RAZOR_WIND) | 龙爪 (DRAGON_CLAW) | 80 | 80 | Rocket Hideout, Celadon Dept | 低 | 中 | 火箭队基地/玉虹百货店；可能涉及商店贩售名和价格 | 龙爪的属性及可学种类与旋风刀不同 | 后续讨论 | data/tms.asm |
| TM04 | 吹飞 (WHIRLWIND) | 钢翼 (STEEL_WING) | 0 | 80 | Route 4 | 低 | 高 | 4号道路道具球，已在 mapObjects 中核到 TM_04；早期拿到钢翼 | 主要改机器映射；地图拾取号不必改 | 优先核查 | data/mapObjects/Route4.asm |
| TM11 | 泡沫光线 (BUBBLEBEAM) | 水之波动 (WATER_PULSE) | 65 | 60 | Misty Prize | 高 | 中 | 华蓝道馆奖励；米丝蒂对话写死 Water Pulse | 需要改对话内容与水属性技能说明；核对徽章奖励不变 | 连文案一起评估 | text/maps/CeruleanGym.asm; scripts/CeruleanGym.asm |
| TM12 | 水枪 (WATER_GUN) | 浊流 (MUDDY_WATER) | 40 | 90 | Mt Moon | 低 | 高 | 月见山1F道具球 TM_12；未查到该拾取物直写浊流文本 | 水枪→浊流的能力差距明显；保留机器槽位时原领取坐标不变 | 优先恢复候选 | data/mapObjects/MtMoon1.asm; data/tms.asm |
| TM16 | 聚宝功 (PAY_DAY) | 铁尾 (IRON_TAIL) | 40 | 100 | Route 12 | 低 | 中 | 12号道路；聚宝功→铁尾改变经济效果与属性 | 若恢复聚宝功需核对金钱结算、技能可学性 | 后续讨论 | data/tms.asm |
| TM20 | 愤怒 (RAGE) | 金属爪 (METAL_CLAW) | 20 | 50 | Route 15 | 低 | 低 | 15号道路；愤怒→金属爪 | 主要是战斗属性和机器学习面变化 | 后续讨论 | data/tms.asm |
| TM21 | 超级吸取 (MEGA_DRAIN) | 终极吸取 (GIGA_DRAIN) | 40 | 75 | Erika Prize | 高 | 中 | 玉虹道馆艾莉佳台词写死 Giga Drain | 技能威力与回复比例变化；修改同时更换专属说明 | 连文案一起评估 | text/maps/CeladonGym.asm; scripts/CeladonGym.asm |
| TM23 | 龙之怒 (DRAGON_RAGE) | 龙息 (DRAGONBREATH) | 1 | 60 | Victory Road | 低 | 中 | 冠军之路；龙之怒（固定伤害）与龙息机制不同 | 高阶段平衡、伤害机制和可学性需评估 | 后续讨论 | data/tms.asm |
| TM30 | 瞬间移动 (TELEPORT) | 暗影球 (SHADOW_BALL) | 0 | 80 | Route 9 | 低 | 高 | 9号道路道具球 TM_30；暗影球→瞬间移动 | 瞬间移动涉及战斗/地图离开功能，不能仅按数值替换 | 先核对地图效果 | data/mapObjects/Route9.asm; data/tms.asm |
| TM34 | 忍耐 (BIDE) | 头锤 (HEADBUTT) | 0 | 70 | Mt Moon, Celadon Dept | 低 | 高 | 月见山3F道具球 TM_34，同时 RPP 注释称玉虹百货店也可得 | 头锤→忍耐；如有野外头锤入口须单独检查；深灰道馆实际发 TM36 | 优先核查 | data/mapObjects/MtMoon3.asm; engine/gym_leader_rewards.asm |
| TM35 | 挥指 (METRONOME) | 原始之力 (ANCIENTPOWER) | 0 | 60 | Pokemon Lab | 高 | 中 | 红莲研究所送 TM35，并有 AncientPower 与化石研究台词 | 恢复挥指必须重写研究所说明和可学性评估 | 连文案一起评估 | text/maps/CinnabarLab3.asm; scripts/CinnabarLab3.asm |
| TM36 | 自爆 (SELFDESTRUCT) | 岩石封锁 (ROCK_TOMB) | 130 | 60 | Brock Prize | 高 | 高 | RPP 深灰道馆奖励实际为 TM36 岩石封锁，有专属说明；西尔佛2F另有 TM36 事件 | 如果仅把 TM36 改为自爆，会让首馆送自爆；应先决定奖励/台词/事件 | 不宜单独替换 | engine/gym_leader_rewards.asm; text/maps/PewterGym_2.asm; scripts/SilphCo2F.asm |
| TM37 | 炸蛋 (EGG_BOMB) | 喷射火焰 (FLAMETHROWER) | 100 | 90 | Celadon Prize Exchange | 中 | 中 | 玉虹游戏城奖品兑换；涉及价格/售卖菜单 | 炸蛋与喷射火焰的适配和奖励价值明显不同 | 后续讨论 | data/tms.asm; data/tm_prices.asm |
| TM41 | 生蛋 (SOFTBOILED) | 燕返 (AERIAL_ACE) | 0 | 60 | Celadon Dept | 中 | 高 | RPP 注释说玉虹百货店；从生蛋（治疗技能）变为燕返 | 如恢复生蛋，需核对野外治疗效果与道具来源 | 先核对野外效果 | data/tms.asm |
| TM43 | 神鸟猛击 (SKY_ATTACK) | 恶之波动 (DARK_PULSE) | 140 | 80 | Celadon City | 高 | 中 | 玉虹市赠送 TM43，赠送台词写死 Dark Pulse | 恢复神鸟猛击需调整文本和技能学习限制 | 连文案一起评估 | text/maps/CeladonCity.asm; scripts/CeladonCity.asm |
| TM49 | 三重攻击 (TRI_ATTACK) | 魔法闪耀 (DAZZLINGLEAM) | 80 | 80 | Celadon Dept Roof | 高 | 中 | 玉虹百货店屋顶饮料交换，台词写死 DazzlinGleam | 恢复三重攻击需同步修改赠送说明/学习表 | 连文案一起评估 | text/maps/CeladonMartRoof.asm; scripts/CeladonMartRoof.asm |
| TM50 | 替身 (SUBSTITUTE) | 闪光 (FLASH) | 0 | 0 | Route 2 | 高 | 高 | 2号道路博士助手赠送闪光 TM；多处文本写死 Flash，HM05 是潜水 | 涉及野外闪光、赠送、存档 HM 限制、可学表；绝不能简单还原替身 | 暂缓，独立专题 | scripts/Route2Gate.asm; text/maps/Route2Gate.asm; text/maps/OaksLab.asm; engine/menu/bills_pc.asm |
| HM05 | 闪光 (FLASH) | 潜水 (DIVE) | 0 | 80 | Not available until v3, Sorry | 高 | 高 | RPP 当前 HM05=潜水；Red/Furret/FireRed 均是闪光 | 闪光已在 TM50，涉及场景使用和 HM 存储规则 | 单独处理 | data/tms.asm; text/maps/Route2Gate.asm |

## 结论与实际修改顺序（仅建议）

1. **最接近“无感还原”的是 TM12：** `MtMoon1` 的 TM_12 道具球槽位不变，只改机器教的招式即可使未来领到/使用的 TM12 变成水枪；但要核对学习位和已学的浊流不会自动改变。
2. **TM04 也比较容易：** 4号道路 TM_04 道具球已核实，没有发现专属钢翼台词。但仍要看其他获取途径与学习兼容。
3. **TM30、TM34 不应只按文本少就视为低风险：** 瞬间移动的野外用途、头锤的相关系统与奖励布局必须另外评估。
4. **TM11、TM21、TM35、TM36、TM43、TM49** 存在直接写出新招式名称的脚本/对话，改机器必须一起改文案。
5. **TM50/HM05** 涉及闪光使用、博士助手奖励、HM 存取规则，暂时保持不动，且与碎岩讨论独立。

## 核对源码路径

- 红版：`pokered-master/constants/item_constants.asm`；`data/moves/moves.asm`；`data/pokemon/base_stats/*.asm`。
- 旧 Furret：`Furret叫声修复带pic文件夹.zip/data/tms.asm`；`data/baseStats/*.asm`。
- RPP：`REF-371.zip/data/tms.asm`；`data/moves.asm`；`data/mapObjects/MtMoon1.asm`、`Route4.asm`、`MtMoon3.asm`、`Route9.asm`；相应 `scripts/` 和 `text/maps/`。
- 火红：`pokefirered-master/include/constants/items.h`；`src/data/pokemon/tmhm_learnsets.h`。
- 火红的 50 个 TM 并非按初代红版槽位排列，**同编号不能认为同招式**。
