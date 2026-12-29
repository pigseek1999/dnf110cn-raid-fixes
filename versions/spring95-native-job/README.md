# 原生 K 键首转

2026-12-29，21:45:26 切入，21:46:02 就绪，21:46:31 独立核验通过。**历史部署。** 实机无法选择 7143，后续切换至[林纳斯两段首转](../spring95-linus-trial/README.md)。 前版为 [RoleV3](../spring95-rolev3/README.md)。

[增量清单](manifest.json) · [测试及回退](../../records/2026-12-29/21-native-job.md) · [来源台账](../../docs/provenance.md#native-job) · [版本对照](../../docs/spring95.md)

仅替换 Serve100.Host.dll，7,079,936 字节。下列为 SHA-256。

- 运行加载 `dffd3a923180b99b912524850fa1942b9fe04f707cfaf040807e9b9cdc0534f7`
- 回退 `58a09da34174aaba3bbc7e3cd6b36d3cc5262ed1ba5eb57ca745e6afe01f1253`

清单 server.files 表示已核验的配套组合，沿用前版 Game、Infrastructure、Protocol。两端 PVF、客户端、更新串及既有差分保持不变，没有新增客户端差分。清单仅留本地证据摘要，不包含构建产物、补丁正文或原始日志。

沿用客户端 PVF 共 473,378,181 字节，SHA-256 为 `02d729a9c6b9a24f6e163a48a941db28fb51c0c0dd0d71fa1a4424b2f577b201`。
