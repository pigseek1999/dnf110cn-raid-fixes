# PVF 拆解、条目回读与重打包验证

2026-12-27 · [版本 raid-v3-r1](../../versions/raid-v3-r1/README.md) · [清单](../../versions/raid-v3-r1/manifest.json) · [操作手册](../../docs/pvf.md) · [文件速查](../../docs/pvf-files.md)

本次只做离线实验。现用客户端保持 472,811,322 字节的 V3，服务端未改动。测试生成的包没有安装，也没有登记为新游戏版本。

## 从当前客户端读取

`Pvf110.Cli` 对应源码快照 `6dd4a42`。现用 V3 格式为 Pvf110，3,812,361 个条目、51,018 个组。`roundtrip` 在没有条目改动的情况下返回逐字节一致。`list ui/channel/channelchange` 返回 10 项。下表是用 `extract` 读取的原始字节摘要，不是预览或转码文本的摘要。

|包内路径|字节|SHA256|
|---|---:|---|
|`etc/enterablespecialchannel.cos`|7,036|`419349686eb04d45b13819c8765cf860b0439eba3a354393e1f9fb60f884d1f9`|
|`etc/enterablespecialchannel.etc`|170|`f3dae1a2dd90a8bfd44ed3dd714d0ab5afc265151595dcd4c6b183ba35a689bb`|
|`ui/channel/channelchange10.xui`|184,972|`3eea6d7163a48f7aa78fde7cbef3073700cd469d33b8d1f20ef4e6f38ad2564f`|
|`string/ui.chn.str`|1,930,316|`efeb313288dff1ee361ecc233014f92ef1ea99685c46721c82693404114e7eaf`|

另读了 `channelchange5.xui` 和两份频道配置，并批量导出地下城、地图、城镇索引及黑色火山定义，四项成功。`219 → blackvolcano.dgn → (0,1) → 19206 → Map/219_blackvolcano/19206(6,0)s.map` 引用关系成立。未据此确认实际进图。

## 从 pvf-base 重建并重新打开

1. [综合修复基线](../../versions/pvf-base/manifest.json) 原始 `.cos` 共 6,618 字节，SHA256 为 `f7741ee90817098ace47cef10f600944a07b70395eeafc10403bc0a31c5d271c`。用仓库片段插入两块后增加 418 字节，与现用 V3 的 `.cos` 完全一致。
2. 使用 `batch-write` 的 `raw` 模式只替换这一项。按手册的 PowerShell 代码从头复跑，输出为 472,810,862 字节，SHA256 为 `35583b10056908873f76a9be16f493908a4bba048665779469843d36a171db26`。配套文件未变，工具回读已改项成功，抽查 500 个未改项，差异为 0。另行打开新包并重新导出上表四项，四项均与现用 V3 逐字节一致。
3. 对照组从同一基线将原样导出的 `.etc` 用 `text` 重新写入，回读该条目逐字节相同，整包摘要变为 `6dfbde7383320f11d0475b250ea206b54623fe7aadeb8fbc7e8bcbd08832bfb6`。此项只用于说明重编译后的条目检查方法。
4. 将同名 `.etc` 和 `.cos` 一起交给 `batch-decompile-script` 时，成功 1 项，非脚本跳过 1 项。单独导出三份 `.etc` 均成功。
5. [离线工具](../../tools/pvf_inspect.py) 用真实七卡和 V4 窗口样本分别触发槽位数及页签数错误。重复应用、覆盖已有输出和模拟把活动号 2449 改为 2448 均被拒绝。

本次未逐条核对整个包，没有验证大肥鱼的保存行为。演练输出不能冒充 `e2d406d3…` 逐字节基线。另发现超时空客户端 95 级、服务端最低 90 级，保留原值待验证。下一步见[联调顺序](../../docs/handoff.md)。
