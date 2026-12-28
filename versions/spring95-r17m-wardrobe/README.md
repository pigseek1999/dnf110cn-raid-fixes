# R17M 衣柜外盒已单独发布，待实机验收

[清单](manifest.json) · [部署与回退](../../records/2026-12-28/16-r17m-wardrobe-deploy.md) · [相对 R17M 的增量](../../patches/server/spring95-wardrobe.patch) · [前版](../spring95-r17m/README.md)

仓库用 spring95-r17m-wardrobe 区分此次更新。线上标记仍为 spring95-r17-dispatch09，核对时请看 Serve100.Game.dll 的 SHA256，当前为 ea0f763d4d6ca562a61441404a9d714b7c4769500668e2ba62a28340348a75de。

后续构建保留 LocalCommerceExecutor 的 WardrobeSource 及调用点，勿重复应用补丁或用旧 Game 覆盖。合入其他改动后重新验证并记录新摘要。服务端已恢复，客户端开盒待验收。

K17.1 仅作参考基线，SHA256 为 388d2cc4fd5454eed4bd1ca5a2a73777d9ddd33bfa9b551541c978bee515e747。本次未更新客户端。
- [护石与符文90级首版审查（旧装名望待修）](../../records/2026-12-28/17-talisman90-review.md)
- [护石与符文90级二版（待合并）](../../records/2026-12-28/18-talisman90-v2.md)
- [赛丽亚六种小晶块金币直购（待合并）](../../records/2026-12-28/19-seria-crystals.md)
- [缔造者技能栏单拖与换排回归（待部署）](../../records/2026-12-28/22-creator28.md)
- [奈恩时空石双支付与缔造者合并回归（待部署）](../../records/2026-12-28/23-naen-creator.md)
- [八图回城保护与代号希望前置（集成候选）](../../records/2026-12-28/25-team-routes.md)
- [魔界大战挑战支路与守卫反例（集成候选）](../../records/2026-12-28/26-g4.md)
- [新建普通角色首次转职试炼（集成候选）](../../records/2026-12-28/27-first-job.md)
- [Spring95 组队、奈恩、缔造者、首次转职集成与回退（未部署）](../../records/2026-12-28/28-integration.md)
