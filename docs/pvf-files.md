# 110CN 文件速查与团本入口排查

[拆解操作手册](pvf.md) · [当前版本](../versions/raid-v3-r1/README.md) · [验证记录](../records/2026-12-27/03-pvf-inspection.md)

## 从画面找文件

以「攻坚战 → 超时空漩涡」为例。先在 `string/ui.chn.str` 搜中文，再用找到的 `raid_channel_23` 搜 `ui/channel/` 下的窗口。检查同一窗口的其他四个标题、页签位置和右侧列表，才能缩小到和截图对应的布局。这个例子里有四套不同的编号。

|看到的值|所在位置|含义|
|---|---|---|
|`raid_channel_23`|`string/ui.chn.str`|显示文字「超时空漩涡」的键。后缀 23 不能拿去填频道类型|
|`slot00`、`channel_5`|`ui/channel/channelchange10.xui`|第五张卡的容器和图像控件。控件名不能推导服务器频道号|
|`[type] 45`|`etc/enterablespecialchannel.cos`|超时空漩涡的准入条件。这里的 `[type] 23` 属于安徒恩|
|`1045`|实机右侧频道列表|当时显示的频道编号。另一次卢克显示 `1032`。不要用两个样本推断所有频道的编号规则|

另有任务号 `8672`、活动号 `2449`、服务端城镇号 `57`。记录问题时把字段名一起写下来，避免只报一个数字。工具提示的 `type=3` 是存储类型，与脚本里的 `[type] 45` 也无关。

## 准入文件逐项读

|包内路径|本次实测类型 / 原始字节|用途与核对方法|
|---|---|---|
|`etc/enterablespecialchannel.cos`|3 / 7,036|按频道类型组织的 22 个条件块。V3 仅在此处插入 23 和 32|
|`etc/enterablespecialchannel.etc`|1 / 170|按团本名查任务编号。原来就有 `[anton]`、`[luke]`、`[fiendwar]`|
|`etc/clientchannelinfo.etc`|1 / 1,120|按 `[channel type]` 看 `isRaid`、`isLegion`、`isTeleportable`、城镇与区域等标志。本包只有 81、84、88、91、85、86、87、90 八条，不能据此认定其他频道不存在|
|`etc/channel_info.etc`|1 / 26,155|查看本地 `[dungeon]`、`[server]` 等分组与字符串引用。实机目录还要看服务端返回|
|`ui/channel/channelchange10.xui`|3 / 184,972|与当前四页五卡界面对应的布局，检查控件层级、裁剪、位置与标题引用|
|`ui/channel/channelchange5.xui`|3 / 115,776|另一套包含赛季页的布局，可对照旧控件。保留在包里不能证明运行时加载了它|
|`string/ui.chn.str`|3 / 1,930,316|按行找 `键>中文`，用标题、按钮、提示文字反查控件|

`.cos` 的外层标签是 `[entarable quest by channel]`，按文件原拼写查找。每个 `[channel]` 到 `[/channel]` 是一个独立块。`[type]` 定位频道，`[quest index]` 关联前置任务，`[limit level]` 是客户端配置等级，`[open event]` 引用活动。`[is follow channel enable]` 在这三块中都是独立标记，保持原样。不要把 45 的活动限制复制给其他两个团本。

|目标|类型|任务|客户端等级|活动|服务端最低等级|服务端城镇 / 大厅区域|
|---|---:|---:|---:|---|---:|---|
|安徒恩（安图恩）|23|12829|86|无此字段|86|19 / 1|
|卢克|32|2903|90|无此字段|90|32 / 3|
|超时空漩涡|45|8672|95|2449|90|57 / 1|

**待核实的差异**　服务端源码 `b993564` 的 `LocalSpecialChannelRules.cs` 中，超时空最低等级为 90，PVF 条件为 95。[已有等级补丁](../patches/server/v3/levels.patch) 仅改了安徒恩与卢克。需要用任务状态相同的 90–94 级和 95 级角色分开测选中、切频道和建团。尚无证据把这个差异与进图黑屏关联起来。

## 窗口怎么逐层查

`channelchange10.xui` 的原始文本为 UTF-16LE，即使开头的 XML 声明写着 UTF-8，也要以实际字节为准。读取时先按实际编码转成字符串，解析用的副本可去掉末尾空字符。原件含 `CR CR LF` 换行，重排 XML 或让编辑器自动统一换行会扩大差异。`.cos` 末尾有一个空字符，`.str` 样本末尾有两个。

1. **页签**。在父控件 `3000` 下查 `CNTab` 的 `ButtonPos`。按 X 从左到右为 `tab01` 频道 0、`tab04` 军团 60、`tab02` 攻坚战 120、`tab03` 决斗场 180。按编号顺序画会错位。
2. **裁剪与滚轮**。查 `List_Pannel_Clip` 和 `List_Pannel`，两者位置均为 `(3,3)`，大小 `201 × 440`。旁边的 `CNVScroll` 名为 `Scroll`，位置 `(205,3)`，大小 `20 × 441`，文件初始值 `scrollMax=1`。运行时的滚动范围、滚轮命中对象和槽位复用需要实测，不能只按静态高度计算。
3. **左卡**。在每个槽内找 `txt_title_slot` 和 `txt_lv_slot`，再查 `imgQuest`、`imgDay`、`txtCountDaily`、`txtCountWeekly`、`imgOver`、`imgDown`、`imgStroke`。同名子控件在多张卡上重复，修改时必须带上父槽位。
4. **中栏与右栏**。中栏 `CenterPannel` 里的 `txt_title`、`txt_lv`、`PlayNum` 和 `PlayNumWeekly` 可用来观察选择是否联动。`RightList` 在这里是图像控件，只凭名字无法确认它提供频道数据。还要记录右侧实际行、选中状态和切换结果。

|从上往下|槽位 / 图像|X, Y|标题键|显示文字|
|---|---|---|---|---|
|1|`slot04` / `channel_1`|1, 1|`raid_channel_19`|机械崛起|
|2|`slot03` / `channel_2`|1, 104|`raid_channel_20`|混沌之奥兹玛攻坚战|
|3|`slot02` / `channel_3`|1, 191|`raid_channel_21`|无形之希洛克攻坚战|
|4|`slot01` / `channel_4`|1, 278|`raid_channel_22`|普雷·伊希斯攻坚战|
|5|`slot00` / `channel_5`|1, 365|`raid_channel_23`|超时空漩涡|

[七卡实验](../records/2026-12-26/06-seven.md) 中，直接追加的两张卡画到窗口外，不能点击，也没有跟随滚轮。[V4 实验](../records/2026-12-27/01-season-v4.md) 参考 `channelchange5.xui` 的 `tab05`、`imgSeasonRaidBg`、`seasonslot00` 至 `seasonslot02`。第五页可见，单击无响应，连点后黑屏。两次结果都没有证明客户端已绑定新增选择事件。

## 从一个地下城编号查到实际房间

下面四项已在 V3 用 `batch-decompile-script` 回读。可以将这四个路径逐行放进[手册第五节](pvf.md)的清单，输出到新目录。在 `.lst` 内按独立整行数字定位，再看紧跟的路径，避免 `219` 同时命中 `1219` 或文件名。

|步骤|查哪个文件|查到的值|下一步|
|---|---|---|---|
|1|`list/dungeon.lst`|地下城 `219` 指向 `Dungeon/Anton/Phase2/blackvolcano.dgn`|打开被引用的地下城定义|
|2|`dungeon/anton/phase2/blackvolcano.dgn`|`[map specification]` 中有 `0 1 19206`|房间坐标 `(0,1)` 引用地图 `19206`|
|3|`list/map.lst`|`19206` 指向 `Map/219_blackvolcano/19206(6,0)s.map`|按索引找实际地图。文件名里的 `(6,0)` 与上一步房间坐标分开看|
|4|`list/town.lst`|另一个例子，城镇 `124` 指向 `town/chn_theevildomwar_challenge.twn`|城镇有独立索引，不能拿地下城列表里的同号项代替|

实测仅确认索引与引用关系。地图条目是否完整、服务端是否允许进入下一房间、战斗能否结算仍需单独验证。见[安徒恩索引修复](../records/2026-12-26/01-anton.md)。

## 其他常用条目

|类别|本项目的定位例子|排查范围|
|---|---|---|
|`.cmt` 过场脚本|`Contents/2022/110LevelScenario/SanctusBellum/Cinematic/Q12900_13021.cmt`|剧情 12900 的过场引用和播放顺序|
|`.act` 动作脚本|`contents/2022/bakalraid/monster/bakal_2phase/action/etc_incoming_1.act`|巴卡尔二阶段开场动作及下游资源引用|
|`.stk` 可堆叠物品|`stackable/ect/chn_random/chn_amplify_protect_10007370.stk`|增幅保护道具的描述。文字修改不能证明道具效果已改|
|`.ani` 与图像资源|从动作内的动画路径或 XUI 的 `ImagePack`、`imageIndex` 出发|先查资源引用，再核对匹配的客户端资源包。缺图与没有点击响应分开查|

前面三个文件和城镇 124 的历史改动见[综合修复清单](../versions/pvf-base/manifest.json)。路径保留原拼写，尤其注意 `stackable/ect/`。

## 什么时候继续查服务端

|实测停在哪一步|下一处查什么|要留下的证据|
|---|---|---|
|卡片消失、越界、滚轮不动|客户端页签、裁剪、父槽位、滚动范围|窗口版本、滚动前后首末项、鼠标位置|
|卡片可见但单击不联动|对照原生卡片的选中框、中栏标题、右侧行|只单击一次，记录三处是否同步变化|
|中栏正确但右侧为空|`Server/src/Serve100.Host/LocalEntryModule.cs` 和 `LocalChannelCatalog.cs`，再看 `Server/src/Serve100.Protocol/Client110ChannelDirectoryPackets.cs`|分别记录频道脚本请求与回复 `9 → 10`、目录请求与回复 `17 → 18`，以及目标行是否实际下发|
|能切换但无法建团|`Server/src/Serve100.Game/LocalSpecialChannelRules.cs`、任务、活动、角色绑定和次数校验|当前角色的等级与任务状态、提示原文、拒绝发生在哪一步。公开记录去掉角色名和账号|
|已经进图才黑屏|当前场景、服务器允许的区域和目标地图引用|超时空曾在场景 `5350` 向区域 `36` 移动时连续被拒绝，独立于第五页点击问题|
|入城弹出活动或上报错误|对照回退前后的首次登录和活动列表|分别记录「云上长安」弹窗与 `C217` 指向 `N1785` 的时间，原因尚待确认|

提交调查时在 [records](../records/README.md) 新建一条记录，链接所用版本并写明停在哪一步。只有生成新构建或改变部署组合时才需要新建[版本清单](../versions/README.md)。
