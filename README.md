# DNF 110CN 团本修复协作

> **Spring95 当前归档**　[独立版 V4](versions/spring95-linus-hell-party-v4/README.md) · [来源与部署核验](records/2026-12-30/10-linus-hell-party-v4.md) · [清单](versions/spring95-linus-hell-party-v4/manifest.json)。2026-12-30 11:15:54 已上线，自动关注度按发电站前主线进度启用，游戏内实测待验证。

> **Spring95 历史归档**　[挑战手动接交与解锁提醒](versions/spring95-side96-manual/README.md) 12 月 30 日已部署，公网核验通过，游戏内验收中。[版本表](docs/spring95.md) · [来源](docs/provenance.md#side96-manual) · [部署核验](records/2026-12-30/01-side96-manual-deployment.md)。

[Growth95 配套更新 · 独立登录器 1.2.2+dnf95.1 与当时差分](records/2026-12-29/17-launcher-deltas.md)。本轮见 [手动接交版八份差分](versions/spring95-side96-manual/manifest.json)。

> **95 级分支**　[R17M 更新前基线](versions/spring95-r17m/README.md) · [地区 15 部署验证](records/2026-12-28/13-spring95-r17m.md) · [实机记录](records/2026-12-28/05-r17-field.md) · [双人模拟](records/2026-12-28/06-r17-pair.md) · [安徒恩早期本机修订](records/2026-12-28/12-r17l-anton-client.md)。下文 V3 为早期 110CN 基线。

**110CN 早期接手起点为 V3 四页客户端和已回退的服务端。** 当时没有可用的安徒恩、卢克新增入口。不要部署七卡布局或 V4 赛季页，多次点击 V4 曾导致客户端黑屏。

|要做的事|入口|
|---|---|
|接手联调和辨认旧包|[完整摘要、复查顺序与反馈模板](docs/handoff.md)|
|拆解、编辑和验证 PVF|[操作手册](docs/pvf.md) · [文件与字段速查](docs/pvf-files.md) · [离线工具](tools/pvf_inspect.py) · [复现记录](records/2026-12-27/03-pvf-inspection.md)|
|确认要用哪一版|[预发布补丁包](https://github.com/pigseek1999/dnf110cn-raid-fixes/releases/tag/raid-v3-r1) · [早期回退版 raid-v3-r1](versions/raid-v3-r1/README.md) · [版本目录](versions/README.md)|
|查看每一步的结果|[过程记录](records/README.md) · [最近一次回退](records/2026-12-27/02-restore.md)|
|用大肥鱼对照客户端条件|[客户端合并说明](docs/client.md) · [V3 条件片段](patches/client/v3/enterablespecialchannel.cos.txt)|
|选择服务端补丁或撤回实验|[服务端接手与验证](docs/server.md)|
|查实际效果和失败现象|[游戏实测](records/playtests.md) · [V4 黑屏记录](records/2026-12-27/01-season-v4.md)|
|复盘已撤回的代码|[实验归档](experiments/season-g10/README.md)|

## 早期 110CN 验证步骤

1. 先用 V3 登录一次，核对是否还有入城报错或「云上长安」弹窗。记录标题、时间和触发操作。未央频道保持开启。
2. 在当前窗口 `ui/channel/channelchange10.xui` 中，以超时空漩涡为对照，逐项核对选择状态、右侧频道编号、切换请求和落点。先确认一次点击能选中目标，不响应时停止连点。
3. 单独追踪超时空场景 5350 的区域切换失败，不与 V4 点击黑屏混在一起。

公开仓库只保留最小差异、版本清单与脱敏记录。请自备匹配的客户端和服务端源码。

[版本变更](CHANGELOG.md) · [协作与发布规范](CONTRIBUTING.md) · [GitHub 发布页](https://github.com/pigseek1999/dnf110cn-raid-fixes/releases)
