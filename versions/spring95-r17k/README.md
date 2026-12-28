# spring95-r17k · R17k 漩涡、普雷进图与结算修复

[清单](manifest.json) · [过程与回退](../../records/2026-12-28/04-spring95-r17k.md) · [服务端增量补丁](../../patches/server/spring95-r17k.patch)

归档 R17b 到 R17k 的有效变更，分开记录早期引导实机、失败复现和双人模拟。

服务端基线 spring95-r17b。在包含 src 目录的源码根先做 git apply --check，按 R17b、R17k、R17L 顺序只应用尚缺的增量。使用与基线一致的换行格式。各版保留已部署 Protocol。构建输出与实际部署文件的差异以清单为准。

客户端沿用 K17.1，记录的 SHA256 为 388d2cc4fd5454eed4bd1ca5a2a73777d9ddd33bfa9b551541c978bee515e747。

- [R17 分阶段实机、失败与撤回记录](../../records/2026-12-28/05-r17-field.md)
- [四团本双人隔离模拟与翻牌对照](../../records/2026-12-28/06-r17-pair.md)
