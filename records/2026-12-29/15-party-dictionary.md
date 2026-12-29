# PartyDictionary 原队转攻坚与 95 武器图鉴上线核验

[版本](../../versions/spring95-party-dictionary/README.md) · [清单](../../versions/spring95-party-dictionary/manifest.json) · [来源](../../docs/provenance.md#party-dictionary) · [版本表](../../docs/spring95.md) · [记录索引](../README.md)

上海时间 2026-12-29 19:19 完成核验。Native30Raid → `Spring95-Linus63-Region96-PartyDictionary-BF2728EA9628`，已上线，实机待验。以下结果依据本批发布材料。

## 切换与加载

- 停服前在线、连接、活动团均为零。51 张表备份与原文件校验通过，角色存档汇总检查值一致。
- 服务恢复，攻坚恢复完成，启动日志错误计数为零。加载的四个业务 DLL 与清单一致，仅替换 Game、Infrastructure、Host。Protocol、服务端 PVF、线上节日目录未变。客户端 EXE、sk.dat、装备定义未改。
- 更新源与本机客户端全文件摘要一致。公网入口核对证书指纹、清单、下载大小及前 64 KiB。

## files

转团集成逐件核对交付与合并源码，前后 SHA-256 见清单。新增 `LocalRaidRecruiting.OriginalParty.cs`，其余八件为修改。

- `Serve100.Game/LocalPartyAuthority.cs`
- `Serve100.Game/LocalPartyWorld.cs`
- `Serve100.Game/LocalPartyWorld.Models.cs`
- `Serve100.Game/LocalRaidRecruiting.cs`
- `Serve100.Game/LocalRaidRecruiting.OriginalParty.cs`
- `Serve100.Host/LocalPartyModule.cs`
- `Serve100.Host/LocalRaidModule.cs`
- `Serve100.Host/LocalRaidRecruitDelivery.cs`
- `Serve100.Host/Program.Services.cs`

客户端仅替换 `etc/itemdictionary/(r)itemdictionary.etc`。原表 23442 行，移除 1904 行，涉及 100、105、110 级武器 ID 各 568、709、473 个，另含 39 个 1 级艾尔文泪湖之雾 ID。低等级变体缺少统一年代字段，其他后期变体仍可能显示。

## 离线验证

- 服务 Release 构建零警告、零错误，测试项目有可空注解警告。最终程序集转团 210、旧功能 378、卢克 1926、奖励矩阵 14863 项断言及封包测试通过。覆盖失败保队、重复创建、299 秒重连与 300 秒过期、控制室 225 秒边界。六组保底样本各 500/500。卢克使用本服大厅参数和模拟会话，其余三团使用模拟目录参数。
- 辞典回读 21538 行，其中武器 11850 行、非武器 9688 行。95 级 701 件全部保留。保留行和名称顺序全量核对，7 把代表武器定义及随机 500 个未编辑条目逐字节一致。

## 实机验收待办

1. 双端更新后先进入同一招募区，建议先测卢克 32，再测安徒恩 23、漩涡 45、普雷 50。普通邀请并接受，最多四人，不跨频道带队。
2. 核对按钮和请求投递。队员若能提交建团请求，应被拒且原队保留。原队长创建普通模式攻坚队后，两端应进入同一团，原普通队消失，重复提交不产生第二团。前三团保留队长和原槽位进入第一分队。**普雷仅登记名册，不预分配登船侧或船位，按原流程编队、开战、登船。**
3. 对比开战前后票数，每人应仅扣一次。核对掉线重返、控制室和奖励结算。
4. 图鉴应可查苍穹幕落太刀、夜语黑瞳太刀及界。太极天帝剑、吞噬本源太刀、神系列及艾尔文泪湖之雾太刀应隐藏。检查分类、收藏、装备链接、背包仓库和非武器检索。

## 回退预案

未记录实际回退。出现来源台账所列异常时，先停写，复核无人、无连接、无活动团，核对文件摘要、存档检查值及新增进度。

- 整批撤回时按清单 rollback 同组恢复 Native30Raid 的三个 DLL，复核 Protocol 和服务端 PVF，更新源与客户端同步恢复 `Spring95-Linus63-Region96-Native30Raid-6208CDAFD309`。重新核对加载、恢复日志和下载摘要。
- 仅撤回图鉴时，在字符串索引一致的基线上恢复原表，重建更新清单并回读验证。若已有后续更新，按新版重新合并，保留其他改动。
- 核对已扣门票、奖励和待领权益。程序回退不会撤销结算，有新进度时不得自动覆盖数据库。
