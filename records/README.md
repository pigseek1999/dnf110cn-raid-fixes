# 过程记录

> **Spring95 当前归档**　[独立版 V4](../versions/spring95-linus-hell-party-v4/README.md) · [来源与部署核验](../records/2026-12-30/10-linus-hell-party-v4.md) · [清单](../versions/spring95-linus-hell-party-v4/manifest.json)。2026-12-30 11:15:54 已上线，自动关注度按发电站前主线进度启用，游戏内实测待验证。

> **Spring95 历史归档**　[挑战手动接交与解锁提醒](../versions/spring95-side96-manual/README.md) 12 月 30 日已部署，公网核验通过，游戏内验收中。[版本表](../docs/spring95.md) · [来源](../docs/provenance.md#side96-manual) · [部署核验](../records/2026-12-30/01-side96-manual-deployment.md)。

[Growth95 配套更新 · 独立登录器 1.2.2+dnf95.1 与当时差分](../records/2026-12-29/17-launcher-deltas.md)。本轮见 [手动接交版八份差分](../versions/spring95-side96-manual/manifest.json)。

## 待处理反馈

- 2026-12-30 [首转完成后点击“完成”不应要求贴近林纳斯（010，待服务端修改）](2026-12-30/02-linus-remote-handin.md)
- 2026-12-30 [008-A 深渊派对关注度（服务端代码补丁，待移植/未实测）](2026-12-30/03-hell-party-attention.md)
- 2026-12-30 [008-B 掉落/翻牌紫粉概率调整（两处表值，待写入服务端 PVF）](2026-12-30/04-drop-rate-008b.md)
- 2026-12-30 [007 外传/区域挑战任务奖励方案（自定义道具 + 96 项分配，待制作 PVF）](2026-12-30/05-sidequest-rewards-007.md)

## 方案五：新的启程（数据 + 服务端补丁，未导入/未上服）

- 2027-01-01 [方案五“新的启程”（修订 2）：两档启程礼包、85 圣物装备盒、80 粉神器武器自选与 84 级任务清理卷卡](2027-01-01/01-plan5-start.md) · [数据补丁](../patches/data/spring95-plan5-start.patch) · [服务端补丁](../patches/server/spring95-plan5-start.patch) · [通知 Issue #11](https://github.com/pigseek1999/dnf110cn-raid-fixes/issues/11)（25 个新道具 + 任务 29750；超能雷米/猫饼/新角色默认扩容/清理卡/启程胶囊/自动拾取同档；旧通知 #9 作废；待移植 GoldFixed 与实机）

## 85–90 循环研究（台服95参考PVF）

- 2026-12-30 [台服95 → 当前端：85–90 每日循环与入场等级移植包（数据补丁，未上服）](2026-12-30/08-95-85-90-dailies.md) · [每日/等级补丁](../patches/data/spring95-85-90-dailies.patch)（18 个 `.qst` + 8 张 `.dgn` 入场等级）
- 2026-12-30 [台服95参考PVF：85→90 循环差异与移植建议（研究，未上服）](2026-12-30/06-95-pvf-85-90-loop.md)
- 2026-12-30 [台服95参考PVF：85–90 数据对照与材料映射](2026-12-30/07-95-85-90-data.md) · [90级材料补丁草稿](../patches/data/spring95-90-blueprints-tw95.patch)（60 个 `.stk` 文本，**暂不采用**，留作后续调整）

## Spring95 补档

- 2026-12-30 [spring95-side96-manual](../versions/spring95-side96-manual/README.md) · [联合部署与核验](../records/2026-12-30/01-side96-manual-deployment.md) · [12 月 29 日候选与故障追溯](../records/2026-12-29/24-side96-manual.md)
- 2026-12-29 [spring95-role-v5](../versions/spring95-role-v5/README.md) · [RoleV5 首转缓存与角色归类，已部署，公网复核通过，实机待验](../records/2026-12-29/23-role-v5.md)
- 2026-12-29 [spring95-linus-trial](../versions/spring95-linus-trial/README.md) · [RoleV4 林纳斯两段首转与任务修复](../records/2026-12-29/22-linus-trial.md)
- 2026-12-29 [spring95-native-job](../versions/spring95-native-job/README.md) · [原生 K 键首转，后续已替换](../records/2026-12-29/21-native-job.md)
- 2026-12-29 [spring95-rolev3](../versions/spring95-rolev3/README.md) · [RoleV3 转职与外传索引、同接、BOSS 结算及双人挑战](../records/2026-12-29/20-rolev3.md)
- 2026-12-29 [spring95-rolev2](../versions/spring95-rolev2/README.md) · [RoleV2 转职任务角色分栏显示验证](../records/2026-12-29/19-rolev2.md)
- 2026-12-29 [spring95-side96](../versions/spring95-side96/README.md) · [Side96 区域外传挑战](../records/2026-12-29/18-side96.md)

- 2026-12-29 [spring95-growth95](../versions/spring95-growth95/README.md) · [Growth95 成长与装备指南双端同步](../records/2026-12-29/16-growth95.md)
- 2026-12-29 [spring95-party-dictionary](../versions/spring95-party-dictionary/README.md) · [PartyDictionary 原队转攻坚与 95 武器图鉴](../records/2026-12-29/15-party-dictionary.md)
- 2026-12-29 [历史来源复核及赛季 B 重放限制](2026-12-29/14-provenance.md)

- 2026-12-29 [spring95-native30raid](../versions/spring95-native30raid/README.md) · [Native30Raid 原生技能书、四项修复与安徒恩卢克联调](../records/2026-12-29/13-native30raid.md)
- 2026-12-29 [spring95-r17z](../versions/spring95-r17z/README.md) · [R17Z 四团挑战与每日必金](../records/2026-12-29/12-r17z.md)
- 2026-12-29 [spring95-r17y](../versions/spring95-r17y/README.md) · [R17Y 原编队成员同步](../records/2026-12-29/11-r17y.md)
- 2026-12-29 [spring95-r17x](../versions/spring95-r17x/README.md) · [R17X 双人加载与战舰标志](../records/2026-12-29/10-r17x.md)
- 2026-12-29 [spring95-r17w](../versions/spring95-r17w/README.md) · [R17W 黑雾双人过门等待](../records/2026-12-29/09-r17w.md)
- 2026-12-29 [spring95-r17v](../versions/spring95-r17v/README.md) · [R17V 区域挑战 96 项](../records/2026-12-29/08-r17v.md)
- 2026-12-29 [spring95-r17u](../versions/spring95-r17u/README.md) · [R17U 成长节奏](../records/2026-12-29/07-r17u.md)
- 2026-12-29 [spring95-r17t](../versions/spring95-r17t/README.md) · [R17T 区域挑战 64 项 v2](../records/2026-12-29/06-r17t.md)
- 2026-12-29 [spring95-r17s](../versions/spring95-r17s/README.md) · [R17S 挑战奖励与经验](../records/2026-12-29/05-r17s.md)
- 2026-12-29 [spring95-r17r](../versions/spring95-r17r/README.md) · [R17R 区域挑战 32 项](../records/2026-12-29/04-r17r.md)
- 2026-12-29 [spring95-r17q](../versions/spring95-r17q/README.md) · [R17Q 林纳斯首次转职](../records/2026-12-29/03-r17q.md)
- 2026-12-28 [spring95-r17p](../versions/spring95-r17p/README.md) · [R17P Trial14 商城扩展](../records/2026-12-28/31-r17p.md)
- 2026-12-28 [spring95-r17o](../versions/spring95-r17o/README.md) · [R17O 时装 21 项](../records/2026-12-28/30-r17o.md)

## 既有记录

[实测汇总](playtests.md) · [版本目录](../versions/README.md)

- 2026-12-27 [单人模式诊断 D](2026-12-27/10-solo-d.md)
- 2026-12-27 [追忆·攻坚页签](2026-12-27/09-tabs.md)
- 2026-12-27 [双卡频道分流 C](2026-12-27/08-season-c.md)
- 2026-12-27 [赛季双卡 B 联调](2026-12-27/07-season-b.md)
- 2026-12-27 [安徒恩和卢克频道入口 A 联调](2026-12-27/06-anton-luke.md)
- 2026-12-27 [漩涡自动进图候选与四团本奖励核查](2026-12-27/05-fiendwar.md)
- 2026-12-27 [预发布附件回下载核验](2026-12-27/04-release.md) · [版本 raid-v3-r1](../versions/raid-v3-r1/README.md)
- 2026-12-27 [PVF 拆解、回读与重打包验证](2026-12-27/03-pvf-inspection.md) · [版本 raid-v3-r1](../versions/raid-v3-r1/README.md)
- 2026-12-27 [恢复四页并撤回赛季协议](2026-12-27/02-restore.md) · [版本 raid-v3-r1](../versions/raid-v3-r1/README.md)
- 2026-12-27 [第五页点击黑屏](2026-12-27/01-season-v4.md) · [版本 experiment-v4](../versions/experiment-v4/README.md)
- 2026-12-26 [第 10 频道组实验](2026-12-26/07-group10.md) · [版本 experiment-g10](../versions/experiment-g10/README.md)
- 2026-12-26 [七卡布局失败](2026-12-26/06-seven.md) · [版本 experiment-seven](../versions/experiment-seven/README.md)
- 2026-12-26 [双入口条件修正](2026-12-26/05-entry-v3.md) · [版本 raid-v3](../versions/raid-v3/README.md)
- 2026-12-26 [双入口初版](2026-12-26/04-entry-v2.md) · [版本 entry-v2](../versions/entry-v2/README.md)
- 2026-12-26 [卢克单入口试验](2026-12-26/03-entry-v1.md) · [版本 entry-v1](../versions/entry-v1/README.md)
- 2026-12-26 [综合修复基线](2026-12-26/02-base.md) · [版本 pvf-base](../versions/pvf-base/README.md)
- 2026-12-26 [安徒恩索引修复](2026-12-26/01-anton.md) · [版本 anton-index](../versions/anton-index/README.md)
- 2026-12-27 [卢克 G 引导建队测试](2026-12-27/11-luke-g.md)
- 2026-12-27 [95 级倒推计划讨论稿](2026-12-27/12-95-plan.md)
- 2026-12-27 [95 第一阶段离线盘点](2026-12-27/13-95-audit.md)
- 2026-12-27 [春节养成提案 V1](2026-12-27/14-95-spring.md)
- 2026-12-27 [春节养成提案 V2](2026-12-27/15-95-spring-v2.md)
- 2026-12-27 [春节养成 V3 与实现边界](2026-12-27/16-95-spring-v3.md)
- 2026-12-27 [春节养成 V4、商城和年套核查](2026-12-27/17-95-spring-v4.md)
- 2026-12-27 [春节 V5 历年时装商城和选关奖励预览](2026-12-27/18-95-spring-v5.md)
- 2026-12-27 [95 道具审查 01、城镇入口与技能门槛](2026-12-27/19-95-source-audit.md)
- 2026-12-27 [95改动前的安徒恩5300实装基线](2026-12-27/20-spring95-base.md) · [spring95-base](../versions/spring95-base/README.md)
- 2026-12-27 [95级成长与入口限制第一批](2026-12-27/21-spring95-r1.md) · [spring95-r1](../versions/spring95-r1/README.md)
- 2026-12-27 [95双端清理与五步客户端补丁](2026-12-27/22-spring95-r2.md) · [spring95-r2](../versions/spring95-r2/README.md)
- 2026-12-27 [95版活动刷新修正与R2全包核验](2026-12-27/23-spring95-r3.md) · [spring95-r3](../versions/spring95-r3/README.md)
- 2026-12-27 [95 级联调服 R3 切换记录](2026-12-27/24-spring95-r3-switch.md) · [spring95-r3](../versions/spring95-r3/README.md)
- 2026-12-27 [95 联调服离线回归](2026-12-27/25-spring95-r3-checks.md) · [spring95-r3](../versions/spring95-r3/README.md)
- 2026-12-27 [1～95 升级与三觉事务](2026-12-27/26-spring95-simulation.md) · [spring95-r3](../versions/spring95-r3/README.md)
- 2026-12-27 [魔界大战收尾与 65 分支升级验证](2026-12-27/27-spring95-r4.md) · [spring95-r4](../versions/spring95-r4/README.md)
- 2026-12-27 [95 联调 R4 切换与回退](2026-12-27/28-spring95-r4-switch.md) · [spring95-r4](../versions/spring95-r4/README.md)
- 2026-12-27 [旧角色传送落点、四座攻坚货架与战令通知](2026-12-27/29-spring95-r5.md) · [spring95-r5](../versions/spring95-r5/README.md)
- 2026-12-27 [攻坚商店、频道与两种传送入口实机修订](2026-12-27/30-spring95-r6.md) · [spring95-r6](../versions/spring95-r6/README.md)
- 2026-12-27 [R6 现服实测与装备三槽修复](2026-12-27/31-spring95-r6-switch.md) · [spring95-r6](../versions/spring95-r6/README.md)

- 2026-12-28 [弓箭手 128 款分色礼包与原路径贴图修复](2026-12-28/01-spring95-k17.md) · [spring95-k17](../versions/spring95-k17/README.md)

- 2026-12-28 [恢复商城道具页并移除两个 Esc 入口](2026-12-28/02-spring95-k17.1.md) · [spring95-k17.1](../versions/spring95-k17.1/README.md)

- 2026-12-28 [R17b 团本基础修复与重连校验](2026-12-28/03-spring95-r17b.md) · [spring95-r17b](../versions/spring95-r17b/README.md)

- 2026-12-28 [R17k 漩涡、普雷进图与结算修复](2026-12-28/04-spring95-r17k.md) · [spring95-r17k](../versions/spring95-r17k/README.md)
- 2026-12-28 [R17 分阶段实机、失败与撤回记录](2026-12-28/05-r17-field.md) · [spring95-r17k](../versions/spring95-r17k/README.md)
- 2026-12-28 [四团本双人隔离模拟与翻牌对照](2026-12-28/06-r17-pair.md) · [spring95-r17k](../versions/spring95-r17k/README.md)

- 2026-12-28 [R17L 安徒恩名望不足时回城](2026-12-28/07-spring95-r17l.md) · [spring95-r17l](../versions/spring95-r17l/README.md)
- 2026-12-28 [安徒恩频道选择无反应的排查边界](2026-12-28/08-r17l-channel.md) · [spring95-r17l](../versions/spring95-r17l/README.md)
- 2026-12-28 [安徒恩第23类任务索引离线复核](2026-12-28/09-r17l-anton.md) · [spring95-r17l](../versions/spring95-r17l/README.md)
- 2026-12-28 [卢克地区15候选离线审查（暂缓补丁）](2026-12-28/10-r17l-luke-region15.md) · [spring95-r17l](../versions/spring95-r17l/README.md)
- 2026-12-28 [卢克地区15二版推荐90～99（未部署）](2026-12-28/11-r17l-luke-region15-v2.md) · [spring95-r17l](../versions/spring95-r17l/README.md)
- 2026-12-28 [安徒恩第23类恢复12829（本机已安装，待实测）](2026-12-28/12-r17l-anton-client.md) · [spring95-r17l](../versions/spring95-r17l/README.md)
- 2026-12-28 [R17M 恢复德洛斯帝国频道 15 · 部署与验证](2026-12-28/13-spring95-r17m.md) · [spring95-r17m](../versions/spring95-r17m/README.md)
- 2026-12-28 [R17M 任务条件回归与上线后观察](2026-12-28/14-r17m-quest-gates.md) · [spring95-r17m](../versions/spring95-r17m/README.md)
- 2026-12-28 [衣柜外盒发布前验证（历史）](2026-12-28/15-r17m-wardrobe.md) · [spring95-r17m](../versions/spring95-r17m/README.md)
- 2026-12-28 [R17M 衣柜外盒已单独发布，待实机验收](2026-12-28/16-r17m-wardrobe-deploy.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [护石与符文90级首版审查（旧装名望待修）](2026-12-28/17-talisman90-review.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [护石与符文90级二版（待合并）](2026-12-28/18-talisman90-v2.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [赛丽亚六种小晶块金币直购（待合并）](2026-12-28/19-seria-crystals.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [安徒恩右门85级（未发布的中间版）](2026-12-28/20-anton85-gate.md) · [spring95-anton85-gate](../versions/spring95-anton85-gate/README.md)
- 2026-12-28 [安徒恩全流程85级（更新源已发布，待双人实测）](2026-12-28/21-anton85.md) · [spring95-anton85](../versions/spring95-anton85/README.md)
- 2026-12-28 [缔造者技能栏单拖与换排回归（待部署）](2026-12-28/22-creator28.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [奈恩时空石双支付与缔造者合并回归（待部署）](2026-12-28/23-naen-creator.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [Spring95 组队全流程待验收](2026-12-28/24-party-acceptance.md)
- 2026-12-28 [八图回城保护与代号希望前置（集成候选）](2026-12-28/25-team-routes.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [魔界大战挑战支路与守卫反例（集成候选）](2026-12-28/26-g4.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [新建普通角色首次转职试炼（集成候选）](2026-12-28/27-first-job.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [Spring95 组队、奈恩、缔造者、首次转职集成与回退（未部署）](2026-12-28/28-integration.md) · [spring95-r17m-wardrobe](../versions/spring95-r17m-wardrobe/README.md)
- 2026-12-28 [R17N 六项集成已部署，待实机验收](2026-12-28/29-r17n-deploy.md) · [spring95-r17n](../versions/spring95-r17n/README.md)
