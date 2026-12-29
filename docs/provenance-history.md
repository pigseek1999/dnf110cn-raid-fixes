# 历史补丁明细

[最新补丁来源](provenance.md) · [全版本索引](../versions/README.md)

按现存文件逐项登记。版本栏列出所有直接收录的清单，无清单时用原试验或候选记录。点击文件可核对完整路径和改动，末列是测试、替代与回退依据。未证实机一律待验，已部署项按原记录恢复配套基线，未部署候选和测试只弃用，禁止把累计补丁重复叠加。

“本服差异”仅确认本仓库保存了本服适配。早期实现的原始来源或是否独立编写待核实，不按提交作者推断。V3 服务端的 [110cn 基线](https://github.com/lingzhang-web/110cn/commit/efa710132c07a945d976f78d89c060477db4cb92) 由 [还原说明](server.md) 确认，不能据此认定是上游修复。

|文件|直接收录或阶段|来源与代表修改处|本服改动及替代|验证与回退依据|
|---|---|---|---|---|
|[build.py](../experiments/luke-g/build.py)|卢克 G 客户端引导建队测试|本服差异，原始来源待核实 · build.py|卢克 G 实验，使用 110cn Tool/Festival2021，工具提交待核实|[原记录](../records/2026-12-27/11-luke-g.md)|
|[cards.py](../experiments/season-b/cards.py)|赛季双卡 B 联调|本服差异，原始来源待核实 · cards.py|赛季双卡生成实验|[原记录](../records/2026-12-27/07-season-b.md)|
|[channel-c.patch](../experiments/season-b/channel-c.patch)|双卡频道分流 C|本服差异，原始来源待核实 · LocalChannelCatalog.cs|B 两卡均进卢克，改为 23 与 32，回退 B|[原记录](../records/2026-12-27/08-season-c.md)|
|[server.patch](../experiments/season-b/server.patch)|赛季双卡 B 联调|本服差异，原始来源待核实 · LocalChannelCatalog.cs、Client110ChannelDirectoryPackets.cs|B 恢复组 10 与活动参数，后续 C 分流|[原记录](../records/2026-12-27/07-season-b.md)|
|[tabs.py](../experiments/season-b/tabs.py)|追忆·攻坚移到第三位|本服差异，原始来源待核实 · tabs.py|追忆攻坚页签位置实验|[原记录](../records/2026-12-27/09-tabs.md)|
|[failed.patch](../experiments/season-g10/failed.patch)|[experiment-g10](../versions/experiment-g10/README.md)、[experiment-v4](../versions/experiment-v4/README.md)|本服 V3 线改动，见上方基线 · LocalSpecialChannelRules.cs、Client110FestivalItemsModule.cs|G10 与赛季入口实验撤回，勿叠加等级|[原记录](../records/2026-12-26/07-group10.md)|
|[00-replay.patch](../patches/client/spring95/00-replay.patch)|[r2](../versions/spring95-r2/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本地自定义实现 · replay.py|5300 输入重放与差异核对工具|[原记录](../records/2026-12-27/22-spring95-r2.md)|
|[01-skills.patch](../patches/client/spring95/01-skills.patch)|[r2](../versions/spring95-r2/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · 01-skills.json|17 职业首学等级，134 条|[原记录](../records/2026-12-27/22-spring95-r2.md)|
|[02-towns.patch](../patches/client/spring95/02-towns.patch)|[r2](../versions/spring95-r2/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · 02-towns.json|城镇门槛及传送目标收口|[原记录](../records/2026-12-27/22-spring95-r2.md)|
|[03-stores.patch](../patches/client/spring95/03-stores.patch)|[r2](../versions/spring95-r2/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · 03-stores.json|房间商店与永久装扮筛选|[原记录](../records/2026-12-27/22-spring95-r2.md)|
|[04-awakening.patch](../patches/client/spring95/04-awakening.patch)|[r2](../versions/spring95-r2/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · 04-awakening.json|二觉及前置调整|[原记录](../records/2026-12-27/22-spring95-r2.md)|
|[05-late-entries.patch](../patches/client/spring95/05-late-entries.patch)|[r2](../versions/spring95-r2/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · 05-late-entries.json|后期入口清理|[原记录](../records/2026-12-27/22-spring95-r2.md)|
|[06-war.patch](../patches/client/spring95/06-war.patch)|[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · 06-war.json、war.py|魔界大战入口收尾|[原记录](../records/2026-12-27/27-spring95-r4.md)|
|[07-interface.patch](../patches/client/spring95/07-interface.patch)|[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · interface.py、review-r6.json|攻坚商店、频道及传送界面|[原记录](../records/2026-12-27/30-spring95-r6.md)|
|[k17.1-menu.patch](../patches/client/spring95/k17.1-menu.patch)|[k17.1](../versions/spring95-k17.1/README.md)|本服差异，原始来源待核实 · mainhudmenu_ver2.co、(r)cerashop.etc|恢复商城道具页并去两处 Esc 入口|[原记录](../records/2026-12-28/02-spring95-k17.1.md)|
|[enterablespecialchannel.cos.txt](../patches/client/v3/enterablespecialchannel.cos.txt)|[raid-v3](../versions/raid-v3/README.md)、[raid-v3-r1](../versions/raid-v3-r1/README.md)|本服差异，原始来源待核实 · enterablespecialchannel.cos.txt|四页双入口条件，V4 后回退至此|[原记录](../records/2026-12-26/05-entry-v3.md)|
|[season-g10-to-v3-r1.patch](../patches/recovery/season-g10-to-v3-r1.patch)|[experiment-g10](../versions/experiment-g10/README.md)、[experiment-v4](../versions/experiment-v4/README.md)、[raid-v3-r1](../versions/raid-v3-r1/README.md)|本服 V3 线改动，见上方基线 · Client110FestivalItemsModule.cs、LocalChannelCatalog.cs|撤回 G10，保留等级与入城断言|[原记录](../records/2026-12-27/02-restore.md)|
|[anton-luke-entry-a.patch](../patches/server/anton-luke-entry-a.patch)|安徒恩和卢克频道入口 A 联调|本服差异，原始来源待核实 · LocalChannelCatalog.cs|频道入口 A 未找到入口，已撤回，由 B 接替|[原记录](../records/2026-12-27/06-anton-luke.md)|
|[fiendwar-area.patch](../patches/server/fiendwar-area.patch)|漩涡自动进图候选修复与四团本奖励核查|本服差异，原始来源待核实 · LocalRaidRecruiting.Runtime.cs、LocalRaidSharedRuntime.Contracts.cs|漩涡非首领自动选图与加载，黑屏待实测|[原记录](../records/2026-12-27/05-fiendwar.md)|
|[spring95-creator28.patch](../patches/server/spring95-creator28.patch)|[r17n](../versions/spring95-r17n/README.md)|本服专项修订，外部参考待核实 · LocalGameplayExecution.cs|缔造者单拖、换排与非活动页|[原记录](../records/2026-12-28/22-creator28.md)|
|[spring95-first-job.patch](../patches/server/spring95-first-job.patch)|[r17n](../versions/spring95-r17n/README.md)|本地自定义实现 · LocalEntry.cs、LocalClassChange.cs|自定义首转试炼，后续见 R17Q 林纳斯|[原记录](../records/2026-12-28/27-first-job.md)|
|[spring95-g4.patch](../patches/server/spring95-g4.patch)|[r17n](../versions/spring95-r17n/README.md)|本服专项修订，外部参考待核实 · LocalEvildomChallengeCoordinator.cs|魔界大战挑战支路及异常配置拒绝|[原记录](../records/2026-12-28/26-g4.md)|
|[spring95-hope6170.patch](../patches/server/spring95-hope6170.patch)|[r17n](../versions/spring95-r17n/README.md)|本服专项修订，外部参考待核实 · LocalPartyDungeonCoordinator.cs|代号希望入场|[原记录](../records/2026-12-28/25-team-routes.md)|
|[spring95-naen.patch](../patches/server/spring95-naen.patch)|[r17n](../versions/spring95-r17n/README.md)|本服专项修订，外部参考待核实 · LocalCommerceExecutor.cs、Client110QuestsCommerceModule.cs|奈恩时空石双支付及限额|[原记录](../records/2026-12-28/23-naen-creator.md)|
|[spring95-pending-card.patch](../patches/server/spring95-pending-card.patch)|[r17n](../versions/spring95-r17n/README.md)|本服专项修订，外部参考待核实 · LocalPartyDungeonCoordinator.Guild.cs|八图组队回城与待开牌保护|[原记录](../records/2026-12-28/25-team-routes.md)|
|[spring95-r1.patch](../patches/server/spring95-r1.patch)|[r1](../versions/spring95-r1/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · festival_catalog_110.json、LocalAdventureChallenges.cs|95 成长、活动配置和入口限制|[原记录](../records/2026-12-27/21-spring95-r1.md)|
|[spring95-r17b.patch](../patches/server/spring95-r17b.patch)|[r17b](../versions/spring95-r17b/README.md)|本服差异，原始来源待核实 · AntonProgress.cs、LocalClient110RecipeEnchant.cs|基于 R16 累计修正团本重连、阶段及保底，后由 K 接替|[原记录](../records/2026-12-28/03-spring95-r17b.md)|
|[spring95-r17k.patch](../patches/server/spring95-r17k.patch)|[r17k](../versions/spring95-r17k/README.md)|本服差异，原始来源待核实 · LocalCommerceExecutor.cs、LocalDungeon.cs|累计修正漩涡、普雷进图结算与组队同步，不含撤回实验|[原记录](../records/2026-12-28/04-spring95-r17k.md)|
|[spring95-r17l.patch](../patches/server/spring95-r17l.patch)|[r17l](../versions/spring95-r17l/README.md)|本服专项修订，外部参考待核实 · LocalEntry.cs、LocalEntryModule.cs|安徒恩名望不足时回城|[原记录](../records/2026-12-28/07-spring95-r17l.md)|
|[spring95-r2.patch](../patches/server/spring95-r2.patch)|[r2](../versions/spring95-r2/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · LocalDungeon.cs、LocalQuests.cs|任务与地下城清理，承接 R1|[原记录](../records/2026-12-27/22-spring95-r2.md)|
|[spring95-r3.patch](../patches/server/spring95-r3.patch)|[r3](../versions/spring95-r3/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · Client110FestivalItemsModule.cs、Client110GrowthSupportModule.cs|四路活动刷新收口，沿用 R2 客户端|[原记录](../records/2026-12-27/23-spring95-r3.md)|
|[spring95-r4.patch](../patches/server/spring95-r4.patch)|[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · LocalSpecialChannelRules.cs、Spring95.cs|魔界大战及 65 分支升级|[原记录](../records/2026-12-27/27-spring95-r4.md)|
|[spring95-r5.patch](../patches/server/spring95-r5.patch)|[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · LocalTeleport.cs、Spring95.cs|旧档传送落点、四架货品与战令通知|[原记录](../records/2026-12-27/29-spring95-r5.md)|
|[spring95-r6.patch](../patches/server/spring95-r6.patch)|[r6](../versions/spring95-r6/README.md)|本服差异，原始来源待核实 · Spring95.cs、LocalCommerceCatalog.RaidShops.cs|攻坚货架与两类传送入口|[原记录](../records/2026-12-27/30-spring95-r6.md)|
|[spring95-region15-90-99.patch](../patches/server/spring95-region15-90-99.patch)|[r17m](../versions/spring95-r17m/README.md)|本服专项修订，外部参考待核实 · LocalChannelCatalog.cs、ServerOptions.cs|恢复地区 15，保留既有频道分配|[原记录](../records/2026-12-28/13-spring95-r17m.md)|
|[spring95-seria-crystals.patch](../patches/server/spring95-seria-crystals.patch)|衣柜版上候选|本服差异，原始来源待核实 · Spring95.cs、LocalCommerceCatalog.Towns.cs|赛丽亚六晶块金币购买，候选未证合入|[原记录](../records/2026-12-28/19-seria-crystals.md)|
|[spring95-simulation.patch](../patches/server/spring95-simulation.patch)|[r3](../versions/spring95-r3/README.md)、[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本地自定义实现 · Program.cs、Run.csproj|隔离库与路由模拟，仅测试|[原记录](../records/2026-12-27/26-spring95-simulation.md)|
|[spring95-talisman90-v2-check.patch](../patches/server/spring95-talisman90-v2-check.patch)|衣柜版上候选|本地自定义实现 · Program.cs、Check.csproj|护石二版回归，仅测试|[原记录](../records/2026-12-28/18-talisman90-v2.md)|
|[spring95-talisman90-v2.patch](../patches/server/spring95-talisman90-v2.patch)|衣柜版上候选|本服差异，原始来源待核实 · Client110ReturnMissionProof.cs、LocalAccountPremium.cs|90 级护石符文及旧装备兼容，取代暂缓首版，未证部署|[原记录](../records/2026-12-28/18-talisman90-v2.md)|
|[spring95-test-r4.patch](../patches/server/spring95-test-r4.patch)|[r4](../versions/spring95-r4/README.md)、[r5](../versions/spring95-r5/README.md)、[r6](../versions/spring95-r6/README.md)|本地自定义实现 · Program.cs、Probe.csproj|65 分支成长验证，仅测试|[原记录](../records/2026-12-27/27-spring95-r4.md)|
|[spring95-test.patch](../patches/server/spring95-test.patch)|[r3](../versions/spring95-r3/README.md)|本地自定义实现 · Program.cs、Probe.csproj|95 离线验证，仅测试|[原记录](../records/2026-12-27/23-spring95-r3.md)|
|[spring95-wardrobe-check.patch](../patches/server/spring95-wardrobe-check.patch)|衣柜版上候选|本地自定义实现 · Check.csproj、Program.cs|衣柜模拟回归，仅测试|[原记录](../records/2026-12-28/15-r17m-wardrobe.md)|
|[spring95-wardrobe.patch](../patches/server/spring95-wardrobe.patch)|[r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)|本服专项修订，外部参考待核实 · LocalCommerceExecutor.cs|衣柜礼包外盒，随独立批次上线|[原记录](../records/2026-12-28/15-r17m-wardrobe.md)|
|[levels.patch](../patches/server/v3/levels.patch)|[raid-v3](../versions/raid-v3/README.md)、[raid-v3-r1](../versions/raid-v3-r1/README.md)|本服 V3 线改动，见上方基线 · LocalSpecialChannelRules.cs|特殊频道等级，回退仍保留|[原记录](../records/2026-12-26/05-entry-v3.md)|
|[entry-regression.patch](../patches/server/v3-r1/entry-regression.patch)|[raid-v3-r1](../versions/raid-v3-r1/README.md)|本服 V3 线改动，见上方基线 · Client110HostM7Tests.cs|入城回归，仅测试|[原记录](../records/2026-12-27/02-restore.md)|

## 无独立补丁文件的快照

|版本|来源与范围|验证与回退|
|---|---|---|
|[anton-index](../versions/anton-index/README.md)|安徒恩索引修复，原始来源待核实|[historical](../records/2026-12-26/01-anton.md)|
|[entry-v1](../versions/entry-v1/README.md)|卢克单入口试验，原始来源待核实|[historical](../records/2026-12-26/03-entry-v1.md)|
|[entry-v2](../versions/entry-v2/README.md)|双入口初版，原始来源待核实|[historical](../records/2026-12-26/04-entry-v2.md)|
|[experiment-seven](../versions/experiment-seven/README.md)|七卡布局失败，原始来源待核实|[withdrawn](../records/2026-12-26/06-seven.md)|
|[pvf-base](../versions/pvf-base/README.md)|综合修复基线，原始来源待核实|[historical](../records/2026-12-26/02-base.md)|
|[spring95-anton85](../versions/spring95-anton85/README.md)|沿用右门版，19/1 与 19/2 调至 85，19/0 保留 100，更新源已发布|[candidate](../records/2026-12-28/21-anton85.md)|
|[spring95-anton85-gate](../versions/spring95-anton85-gate/README.md)|本服右门等级调整，未发布，由全流程版接替|[historical](../records/2026-12-28/20-anton85-gate.md)|
|[spring95-base](../versions/spring95-base/README.md)|95改动前的安徒恩5300实装基线，原始来源待核实|[historical](../records/2026-12-27/20-spring95-base.md)|
|[spring95-k17](../versions/spring95-k17/README.md)|R16 本地适配原路径与图标帧，使用 [KoishiEx](https://github.com/Lucky-Koishi/KoishiEx) 封包，工具版本及移植素材上游待核实|[candidate](../records/2026-12-28/01-spring95-k17.md)|

[护石首版暂缓](../records/2026-12-28/17-talisman90-review.md)，勿与二版叠加。R17N 六项应按 [集成回归](../records/2026-12-28/28-integration.md) 和 [部署复核](../records/2026-12-28/29-r17n-deploy.md) 判断状态，早期单项记录的“待部署”指当时。

## R17k 累计补丁内可定位的阶段

依据 [分阶段实测及构建指纹](../records/2026-12-28/05-r17-field.md) 和 [双人模拟](../records/2026-12-28/06-r17-pair.md)。下表为本服故障对应的修订，外部参考待核实。仅按 [R17k 累计差异](../patches/server/spring95-r17k.patch) 核对，勿逐行重复打补丁。

|历史标识|改动与结果|替代或撤回|
|---|---|---|
|R17e|漩涡等待区校验 NPC 625、队伍和模式，单人引导炮塔路线通过|修复 B 卡门|
|R17f|12829 恢复接取并实交，卢克缺前置仍黑屏|黑屏转 G|
|R17g|卢克缺前置提示后回城，实机可移动|安徒恩频道分类试验无效，已撤回|
|R17h|普雷 NPC 20479 放行，登船可用，重连对照 0/12|安徒恩展示等级改 85 未解决点击，普雷转 I|
|R17i|登船重连补发，单人引导通关，双通知仅到账一次，对照 4/12|时序转 J|
|R17j|仅离线验证时钟与登船时序，12/12|不单独列为已部署|
|R17k|重连 12/12，回城保留已发结算状态|取代前述中间构建，撤回实验除外|
