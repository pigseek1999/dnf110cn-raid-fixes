# 弓箭手衣柜外盒修复（发布前记录）

[版本说明](../../versions/spring95-r17m/README.md) · [清单](../../versions/spring95-r17m/manifest.json)

> **后续状态**　[已单独发布](16-r17m-wardrobe-deploy.md)。以下为当时计划，不再作为待办。

## 原待发布清单

**未部署。下次有其他修改时合并发布，不单独重启。** [R17M 上线记录](13-spring95-r17m.md)仍为基线。本条只登记待办，不变更现网组件和发布清单中的补丁集合。

- [ ] 先核对维护时的实际基线和已有修复。仅合入[衣柜外盒补丁](../../patches/server/spring95-wardrobe.patch)，SHA256 为 881d4cd5636b72ed8044bcdd319c2d788a2c860c0dbe4f0a49d32d7b4aa29794。[独立测试补丁](../../patches/server/spring95-wardrobe-check.patch)仅用于离线验证。
- [ ] 从目标版本 Host 入口构建并复测整套依赖。**必须发布并核验实际加载的 Serve100.Game.dll，只换 Host 不生效。** R17M 只换 Host 和标记，保留旧 Game、Infrastructure、Protocol，后两者当时复编摘要有差异。逐项核对依赖兼容性、构建标识和资源摘要，不整目录覆盖。
- [ ] 合并维护时备份当时运行的组件、标记和进度，记录前后摘要。用授权测试角色核对既购外盒 490960000 减一、内盒 490960001 加一，再核对内盒减一、八件永久装扮各入栏一次。核对普通礼盒和重登结果。不要要求重购或重复补发。
- [ ] 异常时暂停开盒，核对已落账扣发，按维护前同批备份恢复变更组件和标记，复查加载摘要及服务就绪。程序回退不会撤销已提交的资产变化，勿覆盖玩家进度。另记实际部署和验收结果，再更新交接提示。

## 变更范围

保存模板标为商城包，固定礼盒定义标为礼盒，原版通用校验拒绝该差异。仅在 Spring95 弓箭手 C510 固定礼盒进入 Plan 前，核对商品 1048200～1048327、偶数外盒 490960000～490960254、相邻内盒、价格 100、数量和资源摘要。保存模板必须与商品模板相等，礼盒来源模板仅两项标志不同。只替换本次比较用的定义副本，保留原奖励和通用校验。未改存档、普通礼盒或其他系列。依赖当前商城可解析，未验证历史订单来源。

## 离线复现

使用 .NET 10、独立 R17M 源码副本及清单匹配的原 Game。LocalCommerceExecutor.cs 基线 SHA256 为 88768d3539b16299c4ca85ecec64fdfbdf7da661747de7a6adaa92474720f20c。以下在副本根目录执行，$repo 指向本仓库，$old 指向原 Game 文件，$scratch 指向源码树外空目录，均用绝对路径。每步失败即停止。

~~~powershell
$env:DOTNET_PROCESSOR_COUNT=1
$flags=@('-c','Release','-m:1','-p:UseSharedCompilation=false','-p:NuGetAudit=false',"-p:RestoreSources=$scratch")
$patch="$repo/patches/server/spring95-wardrobe.patch"
git -C $scratch -c core.autocrlf=false apply "$repo/patches/server/spring95-wardrobe-check.patch"
if($LASTEXITCODE){throw 'fixture'}
function Invoke-WardrobeCheck($dll,$mode){
    dotnet build "$scratch/Check" @flags -t:Rebuild "-p:GameDll=$dll" -o "$scratch/out-$mode"
    if($LASTEXITCODE){throw 'check build'}
    dotnet "$scratch/out-$mode/Check.dll" $mode
    if($LASTEXITCODE){throw 'check run'}
}
Invoke-WardrobeCheck $old old
git -c core.autocrlf=false apply --check $patch
if($LASTEXITCODE){throw 'preflight'}
git -c core.autocrlf=false apply $patch
if($LASTEXITCODE){throw 'apply'}
dotnet build src/Serve100.Game @flags
if($LASTEXITCODE){throw 'game build'}
Invoke-WardrobeCheck "$PWD/artifacts/bin/Serve100.Game/release/Serve100.Game.dll" new
~~~

## 结果与边界

单核 Game Release 构建零警告、零错误。原版与修复版直接交给通用规则的错配均被拒绝，普通匹配礼盒均通过。修复版经适配后，128 组模拟商品各扣一发一。非弓箭手、越界、未验证、错误价格、额外奖励、额外商城内容、附加使用策略和摘要不符均未获适配。锁定、无效槽位和消耗后原槽重试被拒绝。两种内盒路径分别验证八件永久装扮，实际只走一条。

测试使用模拟商城、模板接口、合成资源摘要、装扮编号和内存资产。反射调用适配方法，再执行正式礼盒和装扮规则。生产商城映射仅作源码核对。未跑完整命令分派、真实资源加载、数据库事务、并发重放、整套 Host 构建或客户端实测。
