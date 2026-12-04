# CLEAN REF-389@ — 浅葱灯塔六层正式收口

用户确认已提交REF-388；使用原388A导出及388清理增量重建正式388源码，未获得实际新HEAD哈希/MAP或389A手机端导出。清理前置为已交付389A源码，用户反馈没问题。模式A双提交。先核对实际HEAD、工作区及 `git apply --check`，保护本地额外差异。

- `01_REF-389A_to_CLEAN_REF-389_INCREMENTAL.patch`：389A→完整389。
- `03_REF-388_RECONSTRUCTED_to_CLEAN_REF-389_FULL.patch`：重建388源码→完整389。01/03互斥；03未核实手机端实际HEAD，使用前须确认基线一致。
- `02_CLEAN_REF-389_TOOL_REVERSE.patch`：完整389→仅功能；第一笔功能提交后 `git apply -R 02_CLEAN_REF-389_TOOL_REVERSE.patch` 恢复离线工具及维护文档，再提交第二笔。
- 用户自行构建、核对新MAP（ROM0≥64B）及Commit/Push；不将旧MAP当作389链接证据。

## 功能与验收边界

Gold六层（ID46–51，槽124–129），2160角色格、29方向Warp（含12个单向落洞）；130活动地图、419方向Warp、58连接、51地标。40个原版Warp对象保留序号，12个落地普通地板不登记反向路由；复用烧焦塔坠落动画。用户反馈没问题并要求清理；未取得逐项设备记录和正式MAP。阿蜜、药品、NPC、道具、训练师、遇敌及剧情后置。

- 浅葱市(29,27)门，返回(29,28)；Dig/Rope固定回门外。1F–5F LIGHTHOUSE，6F VIOLET_CITY。无新增Fly点、地标、存档布局。资源主体$5D，调色板$5C；正式版号比389A短1字节，其他运行文件不改。
- 开发期原版资源及拓扑记录见 [REF389A_LIGHTHOUSE](REF389A_LIGHTHOUSE.md)。用户确认没问题，不推定每个落洞或存档场景均实测。
- 本轮不编译、链接、生成MAP或执行Git Commit/Push。下一批390阿露福遗迹内部六图。

- 本轮正式源码门禁：`python tools/validate_current_project.py --gold-root <独立Gold> --skip-pytest --diagnose --jobs 4`（设置Gold/Crystal及参考包环境变量），退出码0；未重复全量pytest。
