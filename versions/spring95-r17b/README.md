# spring95-r17b · R17b 团本基础修复与重连校验

[清单](manifest.json) · [过程与回退](../../records/2026-12-28/03-spring95-r17b.md) · [服务端增量补丁](../../patches/server/spring95-r17b.patch)

归档 R16 到 R17b 的基础补丁。重连离线校验通过，漩涡等待区实机仍受阻。

服务端基线 spring95-r16-archer-colors-items01。在包含 src 目录的源码根先做 git apply --check，按 R17b、R17k、R17L 顺序只应用尚缺的增量。使用与基线一致的换行格式。各版保留已部署 Protocol。构建输出与实际部署文件的差异以清单为准。

客户端沿用 K17.1，记录的 SHA256 为 388d2cc4fd5454eed4bd1ca5a2a73777d9ddd33bfa9b551541c978bee515e747。
