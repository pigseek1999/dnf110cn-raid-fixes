# 预发布附件回下载核验

2026-12-27 · [版本 raid-v3-r1](../../versions/raid-v3-r1/README.md) · [版本清单](../../versions/raid-v3-r1/manifest.json) · [GitHub Pre-release](https://github.com/pigseek1999/dnf110cn-raid-fixes/releases/tag/raid-v3-r1)

标签固定在 `6bbdb4b17da9e52185e598efbf526ca80351deca`。命名附件 `raid-v3-r1.zip` 共 32,329 字节，SHA256 为 `14334aad9a55fd8656a76a66fcf4e5be23dc67cfe49c112866838ee5734ec928`。如需重建此附件，请在该标签对应的干净源码副本打包，后续主分支可能已增加记录。

- 已核对 GitHub 附件摘要和回下载文件，均与上传前一致。16 项包含 `SHA256SUMS` 和 15 个受校验文件，清单内四项补丁均匹配。未包含历史实验补丁、PVF 整包或配套文件。
- 从下载附件解压运行 `check`，四个现用 V3 条目通过。运行 `prepare` 得到 7,036 字节的目标条目，与[拆解记录](03-pvf-inspection.md)一致。
- 本记录写于发布之后，未变更标签和游戏文件。首次登录、活动提示、频道切换与进图仍按[联调清单](../../docs/handoff.md)分别验收。
