# R17M 衣柜外盒已单独发布，待实机验收

[版本说明](../../versions/spring95-r17m-wardrobe/README.md) · [清单](../../versions/spring95-r17m-wardrobe/manifest.json) · [历史计划与离线复现](15-r17m-wardrobe.md)

原计划随下次维护合并，随后已单独替换 Serve100.Game.dll 并重启游戏服务。前版为[地区 15 上线时的 R17M](13-spring95-r17m.md)。未修改客户端或角色数据。

## 版本与运行状态

仓库[补丁](../../patches/server/spring95-wardrobe.patch)与交付补丁摘要一致。应用后的 LocalCommerceExecutor.cs 与发布构建源逐字节一致。部署回执中的 Game 文件摘要与本地发布件及回归所用程序集一致。部署组已核验旧件备份、新进程、Host 摘要、18 个监听、团本大厅与恢复状态及管理服务。归档复核只使用已有回执和离线文件。

用同摘要发布件重跑[离线测试](../../patches/server/spring95-wardrobe-check.patch)，128 组模拟商品、普通礼盒和异常输入检查通过。测试使用模拟商城与内存资产，未覆盖真实商城、数据库事务或客户端操作。待用已购外盒验证扣一发一、内盒兑换八件永久装扮及重登后结果，无需重购。

## 后续维护与回退

后续保留该修复，不重复打补丁。版本标记未变，不能单凭标记判断 Game 版本。回退前核实现用 Game 仍匹配本清单，Host、Infrastructure、Protocol、数据库连接组件、配方及标记均未变，旧 Game 备份匹配[前版清单](../../versions/spring95-r17m/manifest.json)。如已有后续更新，先重新评估依赖。

本次回退范围仅为 Game，不套用前版的 Host 回退流程。维护窗口内恢复同批备份后须复核进程、摘要、监听和团本恢复。程序回退不会撤销已入账的资产变化。未实际执行回退。
