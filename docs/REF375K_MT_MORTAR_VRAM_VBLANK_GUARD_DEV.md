# REF-375K@｜Gold 动态瀑布：防止非法 VRAM 读取破坏图案（开发候选，未实机验收）

## 复现

用户在 REF-375J ROM 录屏/截图 `72731.png` 中反馈：擂钵山瀑布上段原有完整水纹大量变成黑底稀疏点线；这比 375H 的水纹相位/外观跳变更严重。截图是可见现象，**没有设备上的 rLY/rSTAT/rVBK 或 VRAM dump**，无法据此宣称唯一根因已经确定。

## 根据本地源码确认的高危机制

- Gold 1.01 本地 `pokegold_1.01.zip` 中 `data/tileset_anims.asm` 的 Dark Cave 表是 19 槽：第 8 槽 `$40` 读入缓冲、10/12/14 下移、16 写回，18 重置。
- 375J 在 Red++ 的 `GbcVBlankHook` 中执行该流程。此 hook 位于 `AutoBgMapTransfer`、`VBlankCopyBgMap`、`VBlankCopy`、`VBlankCopyDouble` 和 OAM DMA 之后。375J **不检查当前扫描行和 LCD 模式**就访问 `vTileset+$400`。若 hook 在高负载帧延迟到可见区间，mode 3 的 VRAM 读取会无效（通常得到 `$ff`），之后第 16 阶段可把坏缓冲写回到 `$9400`，导致水纹丢失。
- 375J 的 VBlank 原本也没有确认 `rVBK=0`；如果显存属性 Bank1 正在选中，就不能将其数据视为图案 Bank0。上述是源码可验证的风险与观察相符，但并非无设备调试的唯一根因证明。

## 375K 最小改动

在 `color/vblank.asm` 的 `JohtoMtMortarAnimateCaveWater374M` 映射/战斗/菜单守卫之后、任何栈保存或 VRAM 访问之前增加：

- 只在 `rLY=$90..$95`、`rSTAT` LCD mode1、`rVBK=0` 时推进**整帧** Gold 图案和普通 `$14` 水面动画；其余帧跳过，保留未完成的 19 槽阶段，等待后续安全 VBlank。此阶段覆盖 144..149 行；留出较多扫描线，避免在下一可见帧读写 VRAM。
- `$40` 读取 16 字节时计算 XOR。按用户本地 Gold/红版完全一致的 `$40` PNG 生成的 2bpp 数据，XOR 为 `$66`，将行循环下移不改变此校验。异常数据不继续走 10/12/14/16，而是把 phase 设置回 8，在安全 VBlank 重读。
- 保留真正动态 `$40` 和 Gold 缓冲区算法、原始 `$14` 普通水面动画、375H/G 已稳定的 Field Move 菜单返回，**未更改地图/碰撞/VRAM 块布局或 BANK0**。

## 尚未通过的验证

- 不能运行 RGBDS ROM build，也没有 GB/CGB 设备或仿真器的 PPU 时序数据。不能保证 `GbcVBlankHook` 每次都早于 `$96`；如果某设备长期过载，动画会有跳帧甚至暂停，**不得称为完全消除视觉问题**。
- 旧存档载入、进入/离开洞穴、连续 A 键对话、Party Waterfall、START→Pokémon往返、不同机型/模拟器、地图调色板和 VBlank 帧预算都需要用户基于备份 SAV 验证。
- 若仍出现稀疏点线，应抓取异常前后 `rLY`, `rSTAT`, `rVBK`, `rSVBK`, `$9400..$940f`, `WRAM2:$d7a0/$d7b0..$d7bf`，才能把推断升级成唯一根因。

## 交付

单 ZIP 两份互斥 patch：01 以用户反馈的 `REF-375J@` 工作区为前置；02 以导出记录声明的 Git HEAD `c05a4fc9714195983a3c0575c961081e80487ad2` 对应的反向重建基线为前置。两者不可叠加。此 ZIP 不含 ROM，未代用户编译、提交或推送。使用本机 `git apply --check` 校验真实基线后再应用。
