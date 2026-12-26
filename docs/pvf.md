# 110CN PVF 拆解与回写手册

适用范围为本仓库 [raid-v3-r1](../versions/raid-v3-r1/README.md) 的客户端。目标是复核安徒恩、卢克和超时空的准入条件，并确认窗口仍为四页五卡。这里的流程不会新增可点击的团本入口。

|手头的材料|从哪里开始|
|---|---|
|朋友用大肥鱼打开了同版包|先读下方第一、二节，用[文件与字段对照](pvf-files.md)逐个定位|
|要判断手里的 PVF 是哪一版|查[版本目录](../versions/README.md)和整包指纹，再按第四节比对四个条目|
|要复现 V3 的两条改动|从 `pvf-base` 副本开始，按第三至六节操作|
|要接着查入口、黑屏或活动弹窗|看[从 UI 追到服务端](pvf-files.md)和[实机记录](../records/playtests.md)|
|要看命令实际跑出的结果|看[拆解与重打包验证记录](../records/2026-12-27/03-pvf-inspection.md)|

## 一、先分清手里的三种文件

- **整包** `Script.pvf`。先核对字节数、SHA256 和来源。相同摘要可以确认拿到同一份文件。不同工具重新打包后，即使改动条目完全一样，整包摘要也可能变化。
- **原始条目**。例如从包里按路径导出的 `etc/enterablespecialchannel.cos`。原始字节保留编码、换行、末尾空字符等细节。下文 `raw` 目录只放这种文件。
- **可读脚本或预览**。编译条目要转成可编辑脚本，文本条目可按实际编码查看。预览有时带标题、截断提示或多出换行。请把预览、脚本和原始条目分目录保存。

先在游戏目录和 Git 仓库以外建立工作区。备份自己的 `Script.pvf` 与配套 `sk.dat`，只对副本操作，保留同版客户端。不要把这些文件、工具输出的完整 `info`、账号或整包导出内容提交到 GitHub。

|本项目的对照点|整包 SHA256|用途|
|---|---|---|
|[原始输入](../versions/anton-index/manifest.json)|`e988ae05f854962153607ce203a126f6c52fcc65e5dc3ca92e5d89ee9771ebd6`|历史起点，尚无前两轮修复|
|[pvf-base](../versions/pvf-base/manifest.json)|`79b71bb350fa0d185858eccbd338ee0a1420ffbe715b663610e4e8c23d4bc7a0`|已含安徒恩索引及综合修复，本次演练的输入|
|[raid-v3-r1](../versions/raid-v3-r1/manifest.json)|`e2d406d3c1d6000b24cb3aa86850c3d8f3fddadf5ada9548c6417f51a6435c0f`|当前回退候选，和 raid-v3 的客户端完全相同|

已有 V3 时只检查，不重复插入。原始包即使补齐两条条件，也仍缺少历史修复。自改包先和自己的备份对比，别用另一份整包覆盖。

## 二、大肥鱼桌面端怎么对照

下面按操作目的说明。大肥鱼的菜单名、导出格式和打包结果尚未实机验证。只有确认它能读取本版 110CN 的目录、中文和完整字段后再继续。

1. 打开副本。在虚拟目录里找 `etc/enterablespecialchannel.cos`，再打开同名 `.etc`。核对完整路径、扩展名和条目类型。搜不到时只搜文件名，再看命中结果的父目录。
2. 在 `.cos` 内搜原拼写 `[entarable quest by channel]`。从 `[type] 45` 向上找到最近的 `[channel]`，向下找到 `[/channel]`。确认同一块内有任务 `8672`、等级 `95`、活动 `2449` 和跟随标志。
3. 先在此段内检查类型 `23` 和 `32` 各有几条。都没有且结构吻合时，把 [V3 片段](../patches/client/v3/enterablespecialchannel.cos.txt) 中两个完整块放在 45 的开始标签之前，与 45 平级。只有一条缺失时仅补缺项。已有重复或条件冲突先逐块比较，别直接追加。片段只含增量，不能覆盖整份文件。
4. 同名 `.etc` 里核对 `[anton]`、`[luke]`、`[fiendwar]`。它们分别对应任务 12829、2903、8672。本版无需改它。再打开 `ui/channel/channelchange10.xui` 检查四个页签和五个槽位，保留原生布局。
5. 另存到新的本地目录。关闭编辑器里的原工程，明确打开新输出的 `Script.pvf`，重新查同一组字段。若可导出原始字节，保留完整子目录，按第四节检查。若只能导出可读文本，就逐项核对[字段表](pvf-files.md)，在记录中注明仅比对了文本。
6. 交接时写明工具版本、输入和输出摘要、包内路径、字段前后值、回读结果及未验证项。公开提交只保留必要差异。工具不能保留原始格式时，停在只读对照步骤。

## 三、命令行准备与只读定位

本次使用 `KamishiroRei/pvfUtility` 源码快照 `6dd4a42` 下的 `cli/Pvf110.Cli`，运行环境为 .NET 10，检查脚本需要 Python 3.10+。以下各段在协作仓库或解压后的补丁包根目录、同一个 PowerShell 会话内运行。前三个路径按自己的副本与工具位置替换。示例会为每次操作建立独立目录。

```powershell
$src = (Resolve-Path 'D:\PVF-Lab\input').Path
$cli = (Resolve-Path 'D:\Tools\pvfUtility\cli\Pvf110.Cli\bin\Release\net10.0\Pvf110.Cli.dll').Path
$env:PVF_CLIENT_EXE = (Resolve-Path 'D:\Games\DNF110CN\DNF.exe').Path
$env:PVF_PATH = (Resolve-Path "$src\Script.pvf").Path
$env:PVF_SKDAT = (Resolve-Path "$src\sk.dat").Path
$env:PVF_TEXT_ENCODING = 'utf-16'
$env:PVF_TEXT_CHARS = '0'
$lab = Join-Path $env:TEMP ('pvf-review-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $lab | Out-Null
$inputHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $env:PVF_PATH).Hash
$inputHash
$lab
function Invoke-PvfReview {
    & dotnet $cli @args
    if ($LASTEXITCODE -ne 0) { throw 'PVF 命令失败，停止后续操作' }
}
Invoke-PvfReview info | Select-String '^(format|entries)='
Invoke-PvfReview list ui/channel/channelchange
Invoke-PvfReview decompile etc/enterablespecialchannel.etc
Invoke-PvfReview decompile etc/enterablespecialchannel.cos
```

`info` 在本机 V3 返回 3,812,361 个条目、51,018 个组。`list` 按路径前缀查找，这个前缀命中 10 个窗口文件。文件名相似时要结合画面和字符串来辨认。只看类型和长度可以运行 `Invoke-PvfReview file etc/enterablespecialchannel.cos | Select-Object -First 1`。

**别把预览重定向成待写回文件。** 此版 `decompile` 第一行 `=== ... ===` 是工具标题。非 type 1 默认只预览 300 个字符，设置 `PVF_TEXT_CHARS=0` 后才显示全文，末尾还有控制台输出的换行。PowerShell 重定向也可能转换编码。下面改用专用导出命令。

## 四、拆出四个关联条目并核对

`extract` 的顺序是输出目录、路径前缀。省略前缀会尝试导出整个包。只对可信的本地副本操作，先确认前缀只匹配预期路径。下列函数保留包内层级，每次写入新目录。

```powershell
$cos = 'etc/enterablespecialchannel.cos'
$etc = 'etc/enterablespecialchannel.etc'
$targets = @($cos, $etc, 'ui/channel/channelchange10.xui', 'string/ui.chn.str')
function Export-RaidEntries([string]$destination) {
    if (Test-Path -LiteralPath $destination) { throw '导出目录已存在' }
    foreach ($entry in $targets) {
        $hits = @(Invoke-PvfReview list $entry)
        if ($hits.Count -ne 1 -or $hits[0] -ne $entry) { throw "路径不唯一或不存在 $entry" }
        Invoke-PvfReview extract $destination $entry
        if (!(Test-Path -LiteralPath "$destination/$entry" -PathType Leaf)) { throw "未导出 $entry" }
    }
}
Export-RaidEntries "$lab/raw"
Get-FileHash -Algorithm SHA256 -LiteralPath "$lab/raw/$cos"
```

如果输入已经是 V3，执行下面的检查后跳到第七节。输入为 `pvf-base` 时还缺两条条件，请直接继续第五节。

```powershell
python -X utf8 tools/pvf_inspect.py check "$lab/raw"
if ($LASTEXITCODE -ne 0) { throw '与 V3 不一致，逐项查看差异' }
```

[检查器](../tools/pvf_inspect.py) 先读 22 个条件块、三组任务和等级、四页五卡及五个中文标题，再核对四个条目的原始 SHA256。自定义改动也会引起差异。通过只说明这四个条目和本项目 V3 相同，不能代替其余文件核验或登录实测。

## 五、分清 type 1 脚本与 type 3 文本

|条目类型|读取或编辑|写回方式及注意点|
|---|---|---|
|type 1，例如这里的 `.etc`|`batch-decompile-script` 输出无控制台标题的 UTF-8 脚本，保留 `#PVF_File`、标记、引用和数值次序|`batch-write` 的 `text` 模式编译脚本。不要把 UTF-8 文本以 `raw` 模式塞回编译条目|
|type 3，例如这里的 `.cos`、`.xui`、`.str`|用 `extract` 取出原始条目，按实际编码读取。此处三个样本均为 UTF-16LE|用 `raw` 写入完整目标字节。原有 BOM 状态、换行、尾零均需保留。不要把这一结论套到所有文本文件|

只想读编译脚本时可以批量输出。路径清单一行一项，以下命令不会打包。

```powershell
$utf8 = [Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllLines("$lab/paths.txt", [string[]]@($etc, 'etc/clientchannelinfo.etc', 'etc/channel_info.etc'), $utf8)
Invoke-PvfReview batch-decompile-script "$lab/paths.txt" "$lab/script"
Get-Content -LiteralPath "$lab/script/$etc" -Encoding UTF8
```

检查 `ok`、`fail` 和 `skippedNonScript` 三个计数。该命令跳过非脚本条目时仍可能返回成功。这里预期 `ok=3`，另两项均为 0。需要练习 `text` 回写时，在独立实验目录用第六节相同的制表符清单格式，三列分别填 `.etc` 包内路径、完整脚本路径和 `text`，回读后再与原始 `.etc` 比较。无需在本次 V3 修改中加入它。

## 六、从指定基线复现两条准入条件

此节只接受 `pvf-base`。`prepare` 校验原始 `.cos` 的 SHA256，在唯一的 45 块之前插入两个同级块，核对输出字节后才新建文件。它不会动源文件，也不接受已有的输出文件。

```powershell
if ($inputHash -ne '79b71bb350fa0d185858eccbd338ee0a1420ffbe715b663610e4e8c23d4bc7a0') { throw '需要 pvf-base 副本' }
python -X utf8 tools/pvf_inspect.py prepare "$lab/raw/$cos" "$lab/edited.cos"
if ($LASTEXITCODE -ne 0) { throw '生成失败，不要打包' }
$build = Join-Path $lab 'build'
if (Test-Path -LiteralPath $build) { throw '请换一个空工作区' }
$row = @($cos, "$lab/edited.cos", 'raw') -join "`t"
[IO.File]::WriteAllText("$lab/change.tsv", $row, [Text.UTF8Encoding]::new($false))
Invoke-PvfReview batch-write "$lab/change.tsv" $build
if ((Get-FileHash -LiteralPath $env:PVF_PATH).Hash -ne $inputHash) { throw '输入包发生变化' }
if ((Get-FileHash -LiteralPath $env:PVF_SKDAT).Hash -ne (Get-FileHash -LiteralPath "$build/sk.dat").Hash) { throw '配套文件不同，暂停合并' }
Get-FileHash -LiteralPath "$build/Script.pvf"
```

清单每行三列，用真正的 Tab 分隔。第二列指向完整文件，路径带空格也不用在清单里额外加引号。输出目录里会有新 `Script.pvf` 和配套文件。先看 `verify ok` 与抽查结果，再明确切到新包重读，避免误查输入目录。

```powershell
$env:PVF_PATH = "$build/Script.pvf"
$env:PVF_SKDAT = "$build/sk.dat"
Export-RaidEntries "$lab/readback"
python -X utf8 tools/pvf_inspect.py check "$lab/readback"
if ($LASTEXITCODE -ne 0) { throw '回读不一致，保留现场，不安装' }
```

本次 CLI 重打包结果和历史 V3 整包摘要不同，四个条目可逐字节对照。详情见[实测记录](../records/2026-12-27/03-pvf-inspection.md)。换输入前重新设置两个环境变量，或关闭这个 PowerShell 会话。

## 七、验收与回退

1. 离线记录输入、输出字节数和摘要、四个条目的对照结果，另存自己的原始包与配套文件。只做演练可到此为止，无需替换客户端或重启服务器。
2. 准备联调时核对[服务端基线和回退路径](server.md)。只调整 UI 时先检查客户端。涉及准入、频道目录或地图落点时分别核对两端配置，勿把本地测试输出直接覆盖服务器。
3. 实机按登录、四页、滚轮、单击选中、右侧频道、切换、建团、进图、退出逐项记录。单击无响应立即停止连点，记录时间、当前页和右侧频道。不要将黑屏和入城弹窗自动归为同一个问题。
4. 失败时关闭客户端，恢复本次操作前的配套备份，核对恢复后摘要。若还有其他人的修改，先在副本里单独还原相关条目并重新检查。提交[过程记录](../records/README.md)，写明已恢复到哪个版本和哪些项目仍未复测。
