# Spring95 六项集成候选与回退

仅完成离线构建及模拟回归，未部署。R17M 衣柜版仍为本次对照基线。此处三件摘要取代前一轮两项合并候选的交接摘要，旧记录保留。保留地区15及衣柜修复，其他未发布实验不在本包内。

## 复现

取同版衣柜源码的独立副本。仅将 src/Serve100.Game/LocalNpcPurchases.cs 的 CRLF 统一为 LF，其他文件保留原换行。按下表顺序逐份执行 `git -c core.autocrlf=false -c core.whitespace=cr-at-eol apply --check`，成功后去掉 `--check` 应用。补丁不要重复打。已从基线重放全部六份，1866个文件与构建副本逐字节一致。

|补丁顺序|SHA256|
|---|---|
|[creator28](../../patches/server/spring95-creator28.patch)|bb2d736a5b02a126f7074e0679e716458f5241509fbc9e1d9cff0a5dd4743156|
|[naen](../../patches/server/spring95-naen.patch)|8d50cf9ff7d1bacc0dd4707eaf33a1a691ac99cd5cb589dfd4ff7663bd044a4e|
|[first-job](../../patches/server/spring95-first-job.patch)|d6cd9d4200ac05b9ce27f1959ced67d8d3c76e51cc7c2f3da824f19ae4b571b8|
|[g4](../../patches/server/spring95-g4.patch)|3f590df64412f840343b0561a8f4ea472a64d17fa42ca6c8d56072f9fc842a79|
|[hope6170](../../patches/server/spring95-hope6170.patch)|21b9606ed4872aad88f25aab7960e837612b9176c2a571800fb4f24a0e59eabf|
|[pending-card](../../patches/server/spring95-pending-card.patch)|c208e125d567618b14e0a82f218b46a09fc5e77789ea3dced843dcca4d3bdf03|

使用同版 SDK、原构建配置与路径映射，单核串行 Release 构建 Serve100.Host 及依赖，零警告零错误。测试进程均使用下列三件及基线 Protocol、MySqlConnector。测试用限额和内存存储不能验证真实次数、网络、客户端或数据库。

## 同批复测结果

- [八图](25-team-routes.md) 希望与六图强袭77场景、普通超时空12场景通过。第4秒保护、第8秒再次请求可退，退出不补发。未开牌或超时处理未成功仍可能无奖。
- [魔界大战](26-g4.md) 普通、困难、四人挑战等16组通过。另8组异常配置全部拒绝，未提前清房。鸟背双人六房及结算162项断言通过。
- 安徒恩与卢克使用简化关卡、固定测试奖池，491项断言通过，复核6份阶段牌面、12行成员和模拟重读。漩涡、普雷同版资源同队双人通过，分别核对先发牌后回城与先回城后发牌的顺序。普雷两局核对逐人奖励与文件重读。未验证真实弹窗或网络重登。
- [奈恩](23-naen-creator.md) 两路扣款、限额、即时重试、换角色跨日模拟通过。[缔造者](22-creator28.md) 候选对照原版复核64种组合两轮换排、1092次单拖、混合布局和非活动页。衣柜128组模拟商品通过。
- [首次转职](27-first-job.md) Spring95 原3107项及新增945项、110模式1076项通过。自定义指令入口可解析，客户端能否发出、完整显示及重登保留均待实测。未修改已有角色。

## 部署组交接

先核对基线七项，任何漂移均应重新确认。升级与回退均成套处理以下三件，保留原 Protocol、MySqlConnector、服务端资源和配方。只在另行授权的维护窗口操作。

|组件|候选 SHA256|回退基线 SHA256|
|---|---|---|
|Serve100.Game.dll|6ec585c23a28303c7c3e45577e666a71143b482509300daa346db557e513979e|ea0f763d4d6ca562a61441404a9d714b7c4769500668e2ba62a28340348a75de|
|Serve100.Host.dll|ad374a50a388213a3ea233718552609bf795482433b0e3f1de38e830c2b30e46|9b840637d0310876ce54ea8557623e965a9f70d7c3f3ce33212e180781757553|
|Serve100.Infrastructure.dll|68aa21de3d1ef1350ead9236edc5679477075b16e055efe7380bfdf92fd80a14|5f31fc00f9fe3855daa8d14dcc6ea536829f8e4e3bbb9d25c8c5527ad4a2784d|

本地交接压缩包 SHA256 为 6800d47357e6c7ddb91ed036c7748dfe8bb9367cff2c3216a1183f23b24c66e6，不上传二进制。更换前备份现场三件及相关状态。更新后核查加载摘要、资源准备、角色读档及组队恢复。异常优先还原现场同批三件并复核原摘要。程序集回退不会撤销交易、奖励或转职。旧代码重存新角色时可能丢失试炼字段，回退前须停写并核对新增角色，禁止整库覆盖玩家进度。

[衣柜版基线](../../versions/spring95-r17m-wardrobe/README.md) · [版本清单](../../versions/spring95-r17m-wardrobe/manifest.json) · [分项验收](24-party-acceptance.md)

## [2026-12-29 来源复核](../2026-12-29/14-provenance.md)

已复查缔造者、奈恩、八图、希望和魔界大战五份差异与组队复核副本，首转原已单列。希望和魔界大战保留集成阶段追加的范围校验。
