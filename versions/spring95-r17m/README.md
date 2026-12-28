# spring95-r17m · R17M 恢复德洛斯帝国频道 15

[清单](manifest.json) · [部署验证与回退](../../records/2026-12-28/13-spring95-r17m.md) · [服务端增量补丁](../../patches/server/spring95-region15-90-99.patch) · [前版 R17L](../spring95-r17l/README.md)

2026-12-28 已部署 spring95-r17-dispatch09。服务端目录新增德洛斯帝国，推荐等级 90～99，角色上限仍为 95。外部目录和 TCP 检查通过。客户端选区、卢克入场和通关待验收，保留 candidate 状态。

从 R17L 源码根核对并应用一次[二版候选](../../records/2026-12-28/11-r17l-luke-region15-v2.md)对应的增量。首版未采用。仅替换 Host 和版本标记，其他组件沿用前版。不要整目录覆盖。

清单的客户端字段只标识沿用的 K17.1 参考基线，SHA256 为 388d2cc4fd5454eed4bd1ca5a2a73777d9ddd33bfa9b551541c978bee515e747。本次没有发布或核验客户端。[安徒恩本机单项修订](../../records/2026-12-28/12-r17l-anton-client.md)单独记录。
- [R17M 任务条件回归与上线后观察](../../records/2026-12-28/14-r17m-quest-gates.md)
- [衣柜外盒发布前验证（历史）](../../records/2026-12-28/15-r17m-wardrobe.md)
- [后续更新：衣柜外盒已单独发布](../spring95-r17m-wardrobe/README.md)
