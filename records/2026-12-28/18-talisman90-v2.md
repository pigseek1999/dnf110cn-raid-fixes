# 护石与符文90级二版（待合并）

[版本说明](../../versions/spring95-r17m-wardrobe/README.md) · [清单](../../versions/spring95-r17m-wardrobe/manifest.json)

**离线候选，未部署。** 从衣柜版干净源码一次应用[二版完整增量](../../patches/server/spring95-talisman90-v2.patch)，不叠加[首版](17-talisman90-review.md)。补丁 SHA256 为 74a5b1d9c0936a3cc3b3c0e478c4307bf07ec1a514db39a4114942238e24f24b。核对九个文件的前后摘要，地区 15 和衣柜外盒修复保留。

## 复测

在带原构建配置、资源目录和依赖缓存的 .NET 10 源码副本根目录操作。$repo 指向协作仓库绝对路径。仅在空闲的 Check 目录位置应用[合成测试补丁](../../patches/server/spring95-talisman90-v2-check.patch)，不发布测试工程。

~~~powershell
$env:DOTNET_PROCESSOR_COUNT='1'
foreach($name in 'spring95-talisman90-v2','spring95-talisman90-v2-check'){
    $p="$repo/patches/server/$name.patch"
    git -c core.autocrlf=false apply --check $p
    if($LASTEXITCODE){throw 'check'}
    git -c core.autocrlf=false apply $p
    if($LASTEXITCODE){throw 'apply'}
}
foreach($project in 'src/Serve100.Host','Check'){
    dotnet build $project -c Release -m:1 -p:UseSharedCompilation=false -p:NuGetAudit=false
    if($LASTEXITCODE){throw 'build'}
}
foreach($mode in '95','110'){
    dotnet artifacts/bin/Check/release/Check.dll $mode
    if($LASTEXITCODE){throw 'tests'}
}
~~~

独立单核 Release 构建通过，Spring95 576 项、110 对照 334 项，共 910 项断言通过。未启动 Host。原模板等级 95、100 均保留，Spring95 从 90 级允许符合职业和转职的护石穿戴、符文镶嵌。110 保留原等级及名望计算。

- 89 级旧装可通过读取校验、原位保存检查及卸下。拒绝新增、换位和换孔。背包空间不足时原状态不变。验证使用 JSON 往返和实际规则函数，未执行数据库读写。
- 89 级三件旧护石与空装相比，回退估值及模拟资源名望增量均为零，无多余明细，穿戴任务不计数。90 级匹配职业时两种增量分别为 261 和 555，仅为测试输入。符文没有独立名望。错误职业或转职不生效，回归任务还核对每孔资格。显式名望覆盖值未修改。
- 服务端仍发送旧装备槽位。未验证客户端面板、拖放、等级提示、技能形态、伤害或冷却。实机需比较 89 和 90 级空装、旧装、卸下及升级后的表现，不能凭名望验证推断战斗无加成。

## 流程建议与发布条件

沿用[首版流程设想](17-talisman90-review.md)，尚未实施。90 级首次回城提示，老角色登录补提示，每角色可补领一件护石和三枚匹配符文。普通单刷每日前两次各给 10 碎片，建议 60 换护石、20 换符文，12 天补齐余下两件六枚。95 级魔界大战可选加速，须先核实入口和实际结算。

候选涉及 Game、Host、Infrastructure。原构建依赖与部署清单存在二进制差异，尤其 Infrastructure 尚未证明与现网等价。合并前核对组件来源及兼容性，保留衣柜修复，不整包覆盖。回退前先评估低于原模板等级的已穿戴装备能否重新读档，备份并验证安全卸下方案，不直接降版或删除物品。
