# REF-414J@ — 真实高页资料样本、16位图鉴翻页与选择

## 基线与范围
- 用户最新完整导出 REF-414I(1).zip，常规功能备份，HEAD `847fefdc5f547a647fbffcfc8e020fe13b9dbf43`，未提交的414I累计差异已由导出内 `current_worktree.patch` 反向检查确认。原208种的种族值与图片资源已经恢复，Red MAP为414I。
- 目标仍为保留现有208只、增加缺失65只至273只。不改变原Species、Form、CatchRate、图鉴编号、地图或存档地址。高页目录样本并不等于已注册可玩物种；`NUM_POKEMON`仍为208，原生持久化仍拒绝高位。

## 本轮实现
1. `engine/species_dex_window_414j.asm`：独立16位窗口校验和左右翻页逻辑，容量范围1..498；实际旧图鉴的左右翻页、四项菜单、SELECT/START选择路径调用低页适配入口，保持正常原有翻页规则；过期或非法选择不会以低8位截断后进入错误物种。上下移动、列表渲染、16位游标的持久工作区仍需高页正式接线。新增接口不改变低页计数和存档。
2. `data/species_catalog_414j.asm` 与 `engine/species_catalog_414j.asm`：真实布鲁 `$101`（连续250，全国209）及布鲁皇 `$102`（连续251，全国210）的独立只读目录。六个类型化查询提供6项原版能力、属性、捕获率、经验、性别百分比、孵化周期、成长类型，名称、图鉴数字资料、进化、叫声和原版等级招式及明确映射。布鲁23级目标采用完整 `$102`；原有妙蛙种子 `$001`、妙蛙草 `$002`不混同。不能将目录行当成原生24B种族值、压缩名称、图鉴文本、进化/招式或图片指针。
3. 原版叫声参数加载器支持完整16位音高（CryPitch低字节、CryEcho高字节）和长度，回传波形ID；已核对RPP现有`Cry_42`三声道原始音符与公开Crystal Dunsparce波形匹配。不接入PlayCry或游戏触发，未听音验证。未知身份不写任何音频内存。
4. 原版`SCARY_FACE`($b8)和`CHARM`($cc)没有找到RPP对应真实招式，单独记录原版编号，映射0表示尚未实现，禁止当作已可学招式。其他7项按实际RPP常量名称映射。原版普通属性仅作为来源记录，最终项目属性、TM/招式平衡、完整图鉴文本、男女比和繁殖消费者尚未定案。

## 来源及资源限制
- 之前上传的Gold/Crystal/Polished Crystal参考ZIP本轮无法重新获取原始字节。实际数据参考公开pret/pokecrystal源码：
  - https://github.com/pret/pokecrystal/blob/master/data/pokemon/base_stats/snubbull.asm
  - https://github.com/pret/pokecrystal/blob/master/data/pokemon/base_stats/granbull.asm
  - https://github.com/pret/pokecrystal/blob/master/data/pokemon/evos_attacks.asm
  - https://github.com/pret/pokecrystal/blob/master/data/pokemon/dex_entries/snubbull.asm
  - https://github.com/pret/pokecrystal/blob/master/data/pokemon/dex_entries/granbull.asm
  - https://github.com/pret/pokecrystal/blob/master/data/pokemon/cries.asm
  - https://github.com/pret/pokecrystal/blob/master/audio/cries.asm
  - https://github.com/pret/pokecrystal/blob/master/constants/move_constants.asm
  - https://github.com/pret/pokecrystal/blob/master/constants/cry_constants.asm
- 本轮导出为完整的现有208种资源，不含待新增布鲁及布鲁皇的正背面图；公开PNG可查看但原文件下载失败。未伪造图片、图标、调色板或套用其他物种图片。下一批使用原版参考资源完成图片和实际原生资料适配，再处理高页战斗、存储授权及菜单显示。参考原版建议补充含`gfx/pokemon/snubbull/`、`gfx/pokemon/granbull/`的源码ZIP。

## 资源预算及验证
- 414I Red MAP：BANK `$70` 已使用 `$0e9b`=3739B，剩 `$3165`=12645B。新代码与资料均在原BANK `$70`，旧图鉴段因改远调用而减少源码指令，ROM0版本号等长，WRAM/SRAM均未修改。未编译链接，实际大小与相对跳转最终以本机MAP为准。
- 新增6项pytest通过，含实际ASM源指令模拟（不是模拟器）：完整16位窗口边界、旧菜单适配、样本指针及数据、低字节别名拒绝、音频参数写入和无效输入无写入。与414H/I和图鉴历史定向回归合计26项通过。全414专项重跑超时，不能宣称全套通过。2338份ASM源文件静态预检通过（含恢复的种族值文件）。未编译、未实机、未正式Commit/Push。
