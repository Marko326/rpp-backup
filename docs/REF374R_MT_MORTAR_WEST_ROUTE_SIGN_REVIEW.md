# REF-374R 擂钵山西侧路线与换层文字框专项

## 实际路线及结论

用户反馈从圆朱市方向到 42 号路西侧第一个洞口，进入 1F Outside 后再进入一个内洞出现空气墙，同时没有出现楼层文字框。

在 REF-374Q 源码及 Gold `MountMortar1FOutside` / `MountMortar1FInside` 原版逐格角色中：

1. 42号路西洞进入 `1FOutside` 的 Warp #1 位置 `(X3,Y33)`。
2. 该区域可以陆地到达外侧 1F 内洞 Warp #5 `(X11,Y21)`。
3. 对应内侧 1F Warp #1 `(X11,Y47)`，其北面 `(X11,Y46)` 为 `FLOOR`，周围 Gold 通行地形没有形成必然堵死该入口的墙。
4. 内侧原版上方区块有不相通的通行区，需要经其他楼层或洞口绕行；不能把 Gold 原版分区直接称为空气墙。

仅凭这部分数据尚未定位用户实测的具体空气墙方向，因此 **不触动任何地形、碰撞、Warp 或到达站位**；保留用户反馈为未解决的功能问题。需要借助清楚的楼层提示辨认实测位置。

## 已证实并修复的地点牌问题

`engine/overworld/map_name_sign.asm::UpdateMapNameSign` 对地图变化已调用 `.GetIdentityKey`。但 REF-374Q 在对比新旧 Town Map 地点名指针和楼层标记时，发现 Outside 和 Inside 都是 `Mt.Mortar 1F`，便直接 `.sameLandmark` 取消。这样造成用户误以为已经换层但没有提示。

REF-374R 只在 `wCurMap=$FC`、`wCurRegion=JOHTO` 且新物理地图 ID 为 Mt.Mortar 1F Outside 或 Inside 时，允许同名同层的地图变化进入原有 `.newLandmark` 构建窗口路径。这仍然只在 `.mapChanged` 路径触发，不会每帧重复弹窗。进入 B1F / 2F 时原有楼层后缀变化会自然触发；关东、其他门房、普通室内仍按旧规则取消同名弹窗。

## 代码、数据及验证

- `python tools/johto_mortar_west_route_sign_374r_audit.py --root .`
- `python -m pytest -q tools/tests/test_johto_mortar_west_route_sign_374r.py`
- 旧 K/L/N/O/P/Q 擂钵山检查与全局 74 张活动地图地点牌合同（新增四张地图逐项登记）、ASM 标签检查、Warp／场地技能注册检查。
- 故障注入会破坏 1F Outside/Inside 例外、关东／城都隔离、入口坐标、游戏版本及 Gold 入口 FLOOR 角色，要求全部被拦截。

**限制：** 静态检查不等于模拟器逐步运行，不证明未知空气墙已解决；未编译 ROM，未做设备或 BANK0 空间验收，未 Commit 或 Push。
