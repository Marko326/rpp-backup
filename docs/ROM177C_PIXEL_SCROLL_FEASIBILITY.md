# ROM-1.77C 候选：对话像素级滚行可行性评估

状态：研究记录，尚未实现；ROM-1.77B 保持不变。维护者允许 CGB 与 DMG 在纯视觉效果上取舍，功能、双语、通信和存档兼容性不得退化。

## 三方源码依据

- Polished Crystal：`home/print_text.asm:PrintLetterDelay` 通过 `hBGMapHalf` 选择刷新区域；`home/text.asm:TextScroll` 仍是图块搬移及 5 帧等待，不是像素级滚动。`home/lcd.asm:LCDGeneric` 依赖 `rWBK`；Stats 的 `LCDSummaryScreenHideWindow/ShowWindow/ScrollBackground` 使用扫描线分区及 `rSCY`。参考原理，不直接引入其 LCD 引擎。
- RPP #445 (`54b4eb5f`)：一次性底部六行优先刷新，在 `GbcPrepareVBlank` 的调色板预处理前消费请求；不修改滚行算法。CHS 已在 1.77A/B 实现自身的刷新请求与限流。
- CHS：可读完整备份版本为 ROM-1.69C（另有 1.69），并核对后续相关增量补丁，不等于最新完整工作树。`src/home/text.asm:_ContTextNoPause` 和 `TextCommand_SCROLL` 均连续调用两次 `ScrollTextUpOneLine`。B 版在安全普通对话中将每次等待由 5 帧改为 3 帧，保留不安全场景的原等待；`RequestDialogueScrollRefresh` 与逐字刷新共用 `RequestDialogueBottomRefresh`。
- `src/engine/menus/display_text_id_init.asm` 普通对话复制到 `$9c00` 并设 `hWY=0`；`src/home2.asm` 默认 LCDC `$e3`、WX=7，LCD STAT 中断未启用；`src/home/header.asm` 的 LCD 向量仍为 `rst $38`（历史备份）。`src/home/vblank.asm` 每帧恢复 SCX/SCY/WY 并调度 BG、字体、OAM、声音等工作。不能只改 SCY 就滚动 Window。
- `src/dfs/dfs.asm` 字形加载含 `di` 及 STAT 模式等待；`src/engine/overworld/cgb_map_name_sign.asm` 已有 CGB bank 1 资源占用和 Window 所有权交接。`src/home/cgb_speed.asm` 已有 1x/2x 切换辅助函数；不得假定当前 CGB 必为 2x。

## 推荐实验：临时 BG 映射 + 两个扫描线边界

仅针对标准 NPC 对话的滚行过程。标准框位于 y=96..143，内部 y=104..135；四行图块含两行中文上下半字。目标每帧上移 2 像素，8 个位移阶段完成 16 像素（准备和收尾可能额外占帧，实际以录像为准）。

1. 先确认标准全屏 Window（WX=7/WY=0、`vBGMap1`、正常 LCDC/传输状态），无地点牌、特殊菜单、战斗或通信会话；检查 VRAM/属性、IRQ、DFS 和 ROM0 空间。复用 B 版资格检查，新增条件不能改变原有失败路径。
2. 候选暂存区：`vBGMap1` 第 18..23 行（0-based），前 4 行复制对话框内部含两侧边框的 20 列 tile ID，后 2 行为空白及侧边框。共 120 个 tile ID；CGB 如需对应属性再加 120 字节。必须确认此区当前无其他用途，并保存/恢复被覆盖内容或证明可丢弃。不是已经分配的空间。
3. 因普通对话 Window 已覆盖整屏，可研究动画期间临时关闭 Window、选择同一 `$9c00` 为 BG map，令 SCX/SCY=0。这样上下固定区域仍读取原图块；无需在中途重启 Window 行计数器。检查 LCDC、CGB 属性、OBJ 优先级及地图上半部是否视觉等价。
4. 在第 104 行之前的安全 HBlank 设置 SCY=40+位移，使内部显示暂存区；第 136 行之前恢复 SCY=0，使底部边框固定。每帧只变位移，不重新生成 DFS 字形。实际中断调度需验证模式 2/3 时序、最长 mode 3、STAT 请求及 VBlank/串行中断交互；不能直接复制 PC 的 banked 通用处理器。
5. 最终提交原有两次图块搬移的等价结果，确认底部实际刷新后恢复 LCDC、SCX/SCY/WX/WY、STAT/LYC、IE、IF 中本功能拥有的位、VRAM bank 与临时资源。禁止清除其他中断请求或长期屏蔽 VBlank/Serial；不在动画过程中加载新 DFS 字形。软复位/异常退出须安全。保留 A/B 输入及段落等待。

## CGB / DMG 取舍

- CGB 优先试验上述方案；若有必要使用既有 2x 辅助函数，需保存/恢复原速率并检查音频、通信、VBlank；不要为单次滚行频繁切速。CGB 属性写入单独处理。
- DMG 初始保持 B 版，之后只有同一 raster 核心通过 1x 时序、画面和输入验收才启用；DMG 不访问 rVBK/rWBK/rKEY1/HDMA。CGB 若在 1x 或不安全场景也回退 B 版。不要将 CGB 专用优化作为功能必要条件。
- 备选 CGB bank 1 动态合成像素图块：18×4=72 tiles，完整一帧 1152 字节 tile 数据（不含属性/图块索引、读源、合成开销）。8 阶段理论写入 9216 字节；HBlank DMA 仅加速搬运，不消除合成成本。优先级低于只改变 SCY 的方案；不建议 DMG 实现。
- 保底：继续使用 B 版 3+3 帧安全滚行（其他场景 5+5），不为了视觉效果牺牲稳定性。若新动画收益不足，取消实验并收口 B。

## 实施前门禁与验收

- 需要正式 1.77B 完整源码及链接 MAP/SYM，核对 ROM0/HRAM/WRAM 空间、LCD 向量和暂存区实际所有权；当前无最新完整树、无链接证明。
- 先做 CGB 普通 NPC 中英文快速模式小范围实验，逐帧确认 2 像素位移、边框/上方画面不动、无半字/残影/闪屏/音频异常；对比已有 B 录像，不重录旧版。再检查中慢速、连续滚行、A/B、结束返回地图、地点牌、战斗/图鉴/菜单及通信回退。DMG 先验证 B 路径无退化，再决定是否启用像素滚动。
- 保留已有 1.76/1.77A/B 录像基准、1.74/1.75 性能基准、跨世代名称互转待办。段落清屏等待独立评估，不混入此实验。

本记录只新增文档，不修改游戏代码、版本、存档或既有待办；未编译、链接或运行候选 ROM。所有位移/帧数/暂存区均为设计目标，非实测结果。
