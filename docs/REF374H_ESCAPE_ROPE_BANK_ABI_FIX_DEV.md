# REF-374H — ESCAPE-01 Escape Rope/Dig 不可用修复（开发候选）

## 复现证据与失效原因

用户在手机安装 REF-374G 后，桐树林、呆呆兽之井等已列入八图安全回程的地点使用 Escape Rope 仍提示不能使用。原版 ESCAPE-01 实际没有把可靠入洞来源写入事件标记，因此 Rope 和共用许可流程的 Dig 均受到影响。

```
JohtoPilotResolveRegisteredWarp: C=稳定来源地图, [HL]=目标地图
  REF-374G: ld e,[hl]; callab JohtoEscapeRememberOutdoorSource374G
  callab → rst $18 → Bankswitch: ld bc,.Return  （C 被覆盖）
  callee: ld a,c; cp 预期室外来源    （读取到的不是来源 ID）
  => 无合法入口事件记录 → JohtoEscapeAllowed374G 拒绝 → ItemUseNotTime
```

原 `tools/johto_escape_374g_audit.py` 只确认了源码文字中存在调用和常量，漏掉了跨 Bank 参数 ABI，故原先“专项 PASS”不能支持设备可用结论。

## 本轮最小修复

- 入口解析阶段 `push hl;push bc;push de; ld d,c; ld e,[hl]; callab ...; pop de;pop bc;pop hl`，源地图与目标都在 `Bankswitch` 保留的 DE 中；callee 内五个来源判断改用 D。
- `CanUseEscapeRope` / `ItemUseEscapeRope`、Dig 公共分派、安全返回点、八图登记、旧档双签名和四组来源掩码均保持不变，不回退到最近治疗中心，不新增 WRAM/SRAM/ROM0 数据。
- 不改变黑暗洞穴／冰之通路原有回程、飞翔／骑车／碎岩／震动或待开发漩涡。

## 验证说明

- `python tools/johto_escape_374h_bank_abi_audit.py --root .`：验证调用宏与 Bankswitch 实际覆盖 BC、检查传参／恢复顺序、各来源常量及 Rope/Dig 共用流程。
- `python tools/johto_escape_374g_audit.py --root .`：旧审计扩展为强制核验 DE 传参，不能再让原 REF-374G 代码通过。
- `python -m pytest -q tools/tests/test_johto_escape_374h_bank_abi.py tools/tests/test_johto_escape_374g.py`：新回归模拟旧版失败，并对 8 处 ABI 问题做故障注入。
- 相关 ASM 局部标签、70 张活动地图登记、168 个 Warp／Field Moves 入口、旧震动与骑车等源码专项均应复跑。此处没有 ROM 编译、MAP 空间检查或完整模拟器执行证据。

## 手机最小复测与旧存档

安装 H 后，从桧皮镇正常进入呆呆兽之井，使用 Escape Rope 返回井口室外地板；从桧皮镇方向门房正常进入桐树林，使用 Escape Rope 返回桧皮镇侧室外地板。**已有 SAV 如果停在洞内且没有有效入口记录，必须先走出去再重新走进一次**，因为修复不倒填从未记录的来源。随后才能验收其他多入口/跨楼层组合。暂不应宣布全八图已设备验证。

## 交付规则

开发版号 `REF-374G@ → REF-374H@`；只提供以已应用 REF-374G 为前置的增量和以 REF-373 已核实 HEAD `c05a4fc9714195983a3c0575c961081e80487ad2` 为前置的累计全量，两者互斥。按项目约束不编译 ROM，不 Commit/Push，不生成正式提交日志。
