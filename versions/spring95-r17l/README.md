# spring95-r17l · R17L 安徒恩名望不足时回城

[清单](manifest.json) · [过程与回退](../../records/2026-12-28/07-spring95-r17l.md) · [服务端增量补丁](../../patches/server/spring95-r17l.patch)

低名望回城修复已部署，双人模拟通过。安徒恩卡片点击无响应仍未解决。

服务端基线 spring95-r17k。在包含 src 目录的源码根先做 git apply --check，按 R17b、R17k、R17L 顺序只应用尚缺的增量。使用与基线一致的换行格式。各版保留已部署 Protocol。构建输出与实际部署文件的差异以清单为准。

客户端沿用 K17.1，记录的 SHA256 为 388d2cc4fd5454eed4bd1ca5a2a73777d9ddd33bfa9b551541c978bee515e747。

- [安徒恩频道选择无反应的排查边界](../../records/2026-12-28/08-r17l-channel.md)
- [安徒恩第23类任务索引离线复核](../../records/2026-12-28/09-r17l-anton.md)
- [卢克地区15候选离线审查（暂缓补丁）](../../records/2026-12-28/10-r17l-luke-region15.md)
- [卢克地区15二版推荐90～99（未部署）](../../records/2026-12-28/11-r17l-luke-region15-v2.md)
- [安徒恩第23类恢复12829（本机已安装，待实测）](../../records/2026-12-28/12-r17l-anton-client.md)
