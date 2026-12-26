# raid-v3-r1 · 恢复四页并撤回赛季协议

2026-12-27 · **回退候选** · [对应记录](../../records/2026-12-27/02-restore.md) · [机器可读清单](manifest.json) · [版本目录](../README.md)

[下载预发布补丁包](https://github.com/pigseek1999/dnf110cn-raid-fixes/releases/tag/raid-v3-r1) · [附件核验记录](../../records/2026-12-27/04-release.md)

上一步为 [experiment-v4](../experiment-v4/README.md)。

客户端 `Script.pvf` 共 472,811,322 字节，SHA256 为 `e2d406d3c1d6000b24cb3aa86850c3d8f3fddadf5ada9548c6417f51a6435c0f`。

服务端源码基线 `efa7101`，本次源码提交 `b993564`。编号属于服务端工程。

## 对应文件

- [客户端条件片段](../../patches/client/v3/enterablespecialchannel.cos.txt)
- [服务端等级](../../patches/server/v3/levels.patch)
- [服务端入城回归测试](../../patches/server/v3-r1/entry-regression.patch)
- [仅适用于已装第 10 组实验的撤回补丁](../../patches/recovery/season-g10-to-v3-r1.patch)

客户端与 V3 相同。干净基线使用等级和入城测试两个补丁，已装完整实验时只使用撤回补丁。两条路径互斥，见[操作步骤](../../docs/server.md)。新增入口仍未打通。

## 客户端验证

[拆解步骤](../../docs/pvf.md) · [文件对照](../../docs/pvf-files.md) · [离线回读记录](../../records/2026-12-27/03-pvf-inspection.md) · [联调清单](../../docs/handoff.md)

## 回退

当前就是回退版本。再次恢复时从自己的 V3 备份和已验证的服务端备份开始，避免重复打补丁或重新部署 V4。
