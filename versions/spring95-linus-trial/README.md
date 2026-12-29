# RoleV4 林纳斯两段首转与任务修复

2026-12-29 22:23:53 已切换 RoleV4 分发清单。服务端 v31 三件已部署，22:24:54 独立复核及公网启动器验证通过，后续实机发现 F1 转职归入外传、K 面板显示 Missing。已由 [RoleV5](../spring95-role-v5/README.md) 接替。

[清单](manifest.json) · [切换、测试与回退](../../records/2026-12-29/22-linus-trial.md) · [来源](../../docs/provenance.md#linus-trial) · [前版](../spring95-native-job/README.md) · [版本表](../../docs/spring95.md)

- 客户端 `Spring95-Linus63-Region96-Side96-RoleV4-Linus126-76F2911C5489`，共 473,388,085 字节，SHA-256 为 `76f2911c5489742620396bf6c8841f175ee2c8a471f862c30e3f65dff76c28c1`。
- 更新 Game、Host 和 Infrastructure。Protocol 及服务端 PVF 保持原版。离线联合回归 14/14、客户端隔离测试 20/20 通过。
- 保留 K 右上角选职入口，先与林纳斯会面，通关暗黑雷鸣废墟（1000），回林纳斯对话授职。NPC 直接打开原生 K 页尚未证实。
- 回退目标为前版服务端三件与 RoleV3 客户端。先核查在途任务和大会记录兼容性，客户端隔离回退已验证。
