# 95 级联调服离线回归

[版本](../../versions/spring95-r3/README.md) · [清单](../../versions/spring95-r3/manifest.json) · [独立测试工程补丁](../../patches/server/spring95-test.patch)

2026 年 12 月 27 日，R3 服务端程序不变。原 4138 项检查增加逐级经验、满级经验值和技能分支可达性，共 5754 项断言通过。已从空目录应用本补丁复跑。

- 17 个职业逐次补足升级所需经验，从 1 到 95 共 1598 次，每次只升一级。另测大额经验、满级再获取和保留旧 110 角色。该测试不模拟实际任务给出的经验总量。
- 覆盖 134 个调整过的职业技能。每项都至少存在一个二觉过渡或三觉完成后的合法职业分支，同时通过等级上限和觉醒阶段检查。未模拟所有配点、实际 NPC 对话、组队副本或存档写入。
- 双超时空前置、频道发布及事件刷新、后期任务与副本隔离、基础活动配置沿用 R3 首轮检查。断言数包含循环中的各次比较。

## 复核方式

在独立空目录中执行 git apply 加测试补丁路径。工程默认引用同级 spring95 目录下的 Release 输出，替代路径可传 MSBuild 属性 Lib。运行目录保持为解包目录。要求 .NET 10 SDK、同一套源码构建的服务端程序集与依赖、原始服务端 PVF 和配套文件、配置目录。Client110Profile.json 同目录需要有 channel_info.etc。所有输入使用私有副本，不连接现用服。

```powershell
dotnet run -c Release -p:Lib="$release" -- "$serverPvf" "$profile" "$catalogDir"
```

三个位置参数依次为原始服务端资源、Client110Profile.json 和 R3 版 Data/110CN 目录。可选第四参数传旧盘点 PVF，只输出索引差别，不参与断言。以末行 PASS chain 5754 access=134 为准。
