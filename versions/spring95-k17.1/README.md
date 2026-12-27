# spring95-k17.1 · 恢复商城道具页并移除两个 Esc 入口

[版本清单](manifest.json) · [过程记录](../../records/2026-12-28/02-spring95-k17.1.md) · [下载页](https://github.com/pigseek1999/dnf110cn-raid-fixes/releases/tag/spring95-k17.1)

客户端 Script.pvf SHA256 为 388d2cc4fd5454eed4bd1ca5a2a73777d9ddd33bfa9b551541c978bee515e747。

基于 K17 恢复原始道具配置 15 类、375 条及契约详情，保留原有 23 条隐藏记录。沿用原价与规格。Esc 菜单去掉 APC 与 ACCOUNT_FLAG，两项分别对应精锐角色和勋章。保留原有角色数据和其他入口。

全量比对 3,814,044 条记录，仅 etc/(r)cerashop.etc 与 clientonly/mainhudmenu_ver2.co 变化。道具引用全部存在，恢复的 15 类与 R16 服务端快照一致。礼包、装扮、推荐、隐藏名单和 11 个 NPK 未变。

已在游戏退出后备份并换入本地，客户端画面、分页与付款未测。打开商城道具页检查是否有分类、能否翻页，再检查 Esc 两入口是否已消失。先不购买。关闭客户端后可恢复同页 K17 包。服务端未切换。

[最小配置差异](../../patches/client/spring95/k17.1-menu.patch)
