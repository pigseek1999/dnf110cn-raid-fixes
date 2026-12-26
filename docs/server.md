# 服务端补丁与验证

**当前使用已撤回赛季实验的版本。** 保留安徒恩 86 级、卢克 90 级。线上已停止发送旧版赛季 `N1785` 和 `N1198` 中的活动 `4179`，撤回 `N108` 的赛季附加参数及第 10 频道组。原有 `2519` 活动标记仍在。未央频道没有关闭。

## 先辨认本地源码

基线为 [lingzhang-web/110cn 的 efa7101](https://github.com/lingzhang-web/110cn/commit/efa710132c07a945d976f78d89c060477db4cb92)。以下短编号指服务端源码历史，和协作仓库的提交号分开。即使没有本地实验提交，也可从该基线通过补丁还原本次改动。

|手头版本|操作|预期结果|
|---|---|---|
|上游 `efa7101`，未做本次修复|依次应用[等级补丁](../patches/server/v3/levels.patch)和[入城回归测试](../patches/server/v3-r1/entry-regression.patch)|与 `b993564` 的受控源码树一致|
|只改过等级|检查等级后仅补入城回归测试|避免重复应用等级补丁|
|已合入完整赛季实验 `bf9f69c`|只应用[撤回补丁](../patches/recovery/season-g10-to-v3-r1.patch)|撤回实验并保留等级，补上入城断言|
|已是 `b993564`|无需再打补丁|从客户端事件绑定继续排查|

[旧实验差异](../experiments/season-g10/failed.patch) 仅供复盘。它包含等级改动，不能和现行补丁叠加。两次入城均收到 `C217` 指向 `N1785`，第五页点击未能切换频道。

## 应用与验证

先在独立开发分支确认工作区干净。下面以干净基线为例，在服务端源码仓库根目录执行，将 `$fix` 指向协作仓库的实际位置。

```powershell
$fix = (Resolve-Path '../dnf110cn-raid-fixes').Path
$patches = @("$fix/patches/server/v3/levels.patch", "$fix/patches/server/v3-r1/entry-regression.patch")
git apply --check @patches
if ($LASTEXITCODE -ne 0) { throw '基线不匹配，先对照差异' }
git apply @patches
if ($LASTEXITCODE -ne 0) { throw '补丁未应用，停止构建' }
git diff --stat
```

已验证三条路径的完整 Git 目录树一致性，包括基线到当前版、基线到实验版、实验版到当前版。它们只覆盖本次修复，不含其他本地改动、数据库和环境配置。

在已完成项目依赖准备的 `Server` 目录运行下列回归测试。

```powershell
dotnet build tests/Serve100.Tests -c Release --no-restore
if ($LASTEXITCODE -ne 0) { throw '测试项目编译失败' }
$groups = 'Client110LegacyRaidAndSpecialMapsTests,Client110TransportTests,Client110HostM7Tests,Client110ActiveEventsFixTests,Client110BattlePassAndAttendanceTests,Client110AdvancedAndNoblesseTests,Client110RuntimeFixesTests'
dotnet artifacts/bin/Serve100.Tests/release/Serve100.Tests.dll --root "$PWD" --suite portable --group $groups
```

2026-12-27 回退时，以上 170 项测试通过，共 5,099 项断言。游戏服务已重启并完成预热。回退后的首次游戏登录、活动弹窗和团本入口仍待真人验收。
