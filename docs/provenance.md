# 补丁来源台账

> **Spring95 V4 来源**　[独立版 V4](../versions/spring95-linus-hell-party-v4/README.md) · [来源与部署核验](../records/2026-12-30/10-linus-hell-party-v4.md) · [清单](../versions/spring95-linus-hell-party-v4/manifest.json)。2026-12-30 11:15:54 已上线，自动关注度按发电站前主线进度启用，游戏内实测待验证。 008-A 在本地修订，010 和 008-B 沿用前版。

[版本对照](spring95.md) · [新增规范](../CONTRIBUTING.md) · [历史补丁明细](provenance-history.md) · [历史来源复核](../records/2026-12-29/14-provenance.md)

以下为本次发布链。点击每个版本的记录查看测试范围、替代关系与回退边界。没有单独说明的补丁随该版整组回退，禁止单文件混降。每项实机验收待核实。PR 对应 lingzhang-web/110cn 的固定提交。日服参考为 [dance-z/95jp-server 固定快照](https://github.com/dance-z/95jp-server/tree/af5561ecd45a1eb92e6dfd5d883862006203e709) 的行为与文档，不分发其实现。

本地实现以交接差异、编写脚本或回放为据，仅说明本项目改动，未证明全部底层代码原创。

## side96

[spring95-side96](../versions/spring95-side96/README.md) · [清单](../versions/spring95-side96/manifest.json) · [测试及回退](../records/2026-12-29/18-side96.md)

依据 Growth95 基线、最终构建输入比对、普通迷宫逐项核验和发布清单。本服自研范围为外传编排、条件与兼容改动。原生主线、普通迷宫、房间、怪物及物品定义只作匹配依据。沿用本服既有奖励和联动逻辑。没有据此归属外部 PR。下表代码以 Serve100 对应模块为起点，资源为包内标识。各项实机待验，异常时按记录整组回退。

|改动|位置|依据与差异|离线核验|回退触发|
|---|---|---|---|---|
|主线后开放和旧进度|Game/LocalQuests.cs|完成对应主线后才可新接。兼容旧接取，沿用有条件的联接联交|门槛、批量提交及重放|重复入账或丢进度|
|补接至95级|Game/Region85.cs|取消交付主线后关闭和原 85 级截断，沿用原经验池|等级边界|提前失效|
|高等级外传经验|Game/SpringRoutePace.cs|85 级以上的例外只限这 96 项，普通主线规则不扩展|结算回放|经验异常|
|任务身份兼容|Infrastructure/Resources/LocalQuestCatalog.Region85.cs|校验来源、前置和上限，采用兼容的旧目标标识|旧标识核对|旧任务被重置|
|服务端目标与材料|Infrastructure/Resources/Region85/quests.json、29001–29096.qst|按普通迷宫重选目标与材料来源，保留任务编号及奖励|96 项定义对照|不可达或掉落异常|
|客户端目标与说明|n_quest/region85/region85_29001–29096.qst、string/quest.chn.str|同步等级、前置、目标和中文说明|97 项回读|提示或前置不符|
|服务端配套构建|Serve100.Game.dll、Serve100.Infrastructure.dll、Serve100.Host.dll|配套替换三件，Host 仅按构建件登记，未见独立玩法改动|构建和摘要核对|加载异常|
|更新差分轮换|更新清单及八条直达差分|沿用登录器机制，增加 Growth95 基线，移出 R17Q|八件大小与摘要比对|更新失败|

## launcher-deltas

[Growth95](../versions/spring95-growth95/README.md) · [独立登录器、差分指纹与验收边界](../records/2026-12-29/17-launcher-deltas.md)

旧登录器构建标识为 `1.2.2+437e40a506e8c90b30f3ec54d43a1a4b7af3a8f1`。下表依据旧构建记录、本服工作副本、下载核心交接、八版验证表及发布演练记录。构建标识用于定位基线，不推断外部 PR。

|项目|原有能力与本服改动|核验与撤回|
|---|---|---|
|独立界面|沿用原启动流程。本服制作磨砂界面和光带动画，独立打包为 `1.2.2+dnf95.1`，与旧版并存|单文件与压缩包内程序一致，异常改用旧版|
|注册|复用已有注册服务。本服调整独立表单、输入校验、防重复提交与成功回填|模拟交互通过，真实注册未测|
|客户端检查|仅检查所需文件和兼容性，无 ACE 文件管理功能|遇到不兼容提示停止，保留原文件|
|下载核心|沿用串行下载、原生差分、校验和安装事务。本服增加容量、速率、模式显示所需数据，复用基线计算结果并加入条件续传|核对交接摘要及离线异常用例，保留旧版入口|
|补丁生成|使用旧版原生创建、应用及清单校验逻辑。本服增加滚动选取、批量构建、落盘复验与报告|逐个基线重建，任一失败停止发布|
|同目标分发|本服为原整包追加八条直接差分，保留整包和原清单|八条已启用，前版基线新旧核心公网验证通过，异常恢复同目标整包清单|

## r17o

[R17O 时装 21 项](../versions/spring95-r17o/README.md) · [测试与回退](../records/2026-12-28/30-r17o.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|时装销售|本地实现 · mall21 交接差异 R17N-wardrobe21|LocalCashCart、LocalCommerceCatalog、LocalCommerceExecutor|21 项报价、购物车与独立停卖，延续衣柜外盒。|隔离库 24 组写失败零扣款，停卖 63 个报价关闭。|
|Shop19|本地实现 · mall19 客户端核验稿|商城客户端目录|单独更新 Shop19，勿将 19 与服务端 21 项等同。|文件大小与更新清单一致。|

## r17p

[R17P Trial14 商城扩展](../versions/spring95-r17p/README.md) · [测试与回退](../records/2026-12-28/31-r17p.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|商城扩展|本地实现 · Trial14 独审及冻结差异|商城报价、礼包与购买处理|相对 O 为全量 71 文件差异，保留时装 21 项及弓箭手入口。扩展销售与时装分别停卖。|独立构建三件逐字节相同，隔离库复测。勿取 Probe 构建。|
|Event95|本地实现 · Shop19 活动礼包核验稿|客户端活动礼包目录|在 Shop19 上追加活动礼包。|更新清单与 Q 切换前摘要一致。|

## r17q

[R17Q 林纳斯首次转职](../versions/spring95-r17q/README.md) · [测试与回退](../records/2026-12-29/03-r17q.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|首次转职|本地实现 · native 交接与 linus-audit|SpringFirstJob、任务入口与回交|林纳斯 63 分支，保留 5152 并补四入口。覆盖 N 首转流程的后续调整，不重复应用旧差异。|启动和三件映射已核，待测 15 级、3155、7143 目标与放弃重选。|

## r17r

[R17R 区域挑战 32 项](../versions/spring95-r17r/README.md) · [测试与回退](../records/2026-12-29/04-r17r.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|区域挑战|本地实现 · story85 交接|Region85 任务目录和客户端任务清单|29001 至 29032，避开转职分支。|33 项资源摘要核对，待测接交与重登。|

## r17s

[R17S 挑战奖励与经验](../versions/spring95-r17s/README.md) · [测试与回退](../records/2026-12-29/05-r17s.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|经验及补给|本地实现 · story85/pace 交接|LocalQuests、区域奖励计算|85 级及以下追加无色晶块等补给，沿用 R 客户端，旧面板可能仍显示旧值。|Game 映射和就绪通过，待核到账。|

## r17t

[R17T 区域挑战 64 项 v2](../versions/spring95-r17t/README.md) · [测试与回退](../records/2026-12-29/06-r17t.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|扩容|本地实现 · region64/handoff2|Region85、LocalQuests|29033 至 29064 配对拆分原经验池，旧奖励不追扣。仅 v2 有本次切换证据。|核对旧 32 脚本与新任务清单。|
|普通怪经验|本地实现 · region64/handoff2|OrdinaryClearBasis、击杀回执|5 至 85 级普通合格怪契约后减半，正值保底 1。U 恢复全额。|交接稿记录公式，待实测历史进度。|

## r17u

[R17U 成长节奏](../versions/spring95-r17u/README.md) · [测试与回退](../records/2026-12-29/07-r17u.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|节奏重算|本地实现 · R17U 成长测试与构建|SpringRoutePace、Spring95.Pace.tsv|恢复普通击杀全额，按任务分配经验，替代 T 减半。|95 与 110 检查 23790、8937 项通过，64 任务 35898 项通过。|

## r17v

[R17V 区域挑战 96 项](../versions/spring95-r17v/README.md) · [测试与回退](../records/2026-12-29/08-r17v.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|材料挑战|本地实现 · R17V 增量与双端核验|Region85、Spring95.Pace.tsv、任务清单|在 64 项上增 32 项材料任务。QA 双人目录仅为测试。|96 任务检查 37674 项通过。|

## r17w

[R17W 黑雾双人过门等待](../versions/spring95-r17w/README.md) · [测试与回退](../records/2026-12-29/09-r17w.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|黑雾等待|本地实现 · R17W 初版|LocalRaidSharedModule.FollowerCrossedAsync|黑雾 210 首房双人跟随者空 C42 等待 200 ms 再检查。X 已移除，禁止叠加。|双人回放 3635 断言零失败，仍需更换加载方案。|

## r17x

[R17X 双人加载与战舰标志](../versions/spring95-r17x/README.md) · [测试与回退](../records/2026-12-29/10-r17x.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|双人加载|本地实现 · R17X 对照本服普通组队|LocalRaidSharedFrames、LocalRaidSharedModule|安徒恩与卢克多人首载先登记全队，区分本人和队友投影，替换 W 等待。|双人回放 5121 断言零失败。|
|战舰标志|本地实现 · R17X 客户端资源差异|battleship_anton 地图及隐藏图|移除 WarRoom_Sign01 对应条目。回退客户端要与 Host 配套。|后续 Z 切换前清单确认 X 文件。|

## r17y

[R17Y 原编队成员同步](../versions/spring95-r17y/README.md) · [测试与回退](../records/2026-12-29/11-r17y.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|成员绑定|本地实现 · R17Y 参考本服普雷同步|LocalRaidP2pModule、LocalRaidRecruitDelivery.NativePeer、LocalRaidSharedModule|在 X 上补进图前成员复核和同步，只绑定原编队在线成员，不压缩或重排槽。|双人回放 5820 断言零失败。|

## r17z

[R17Z 四团挑战与每日必金](../versions/spring95-r17z/README.md) · [测试与回退](../records/2026-12-29/12-r17z.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|无限挑战|本地实现 · R17Z 本地规则|LocalRaidSourceRewardCatalog|Spring95 四团均允许反复挑战，奖励保底单独计数。|六模式配置回归。|
|独立必金|本地实现 · R17Z 本地规则|LocalRaidRewards.SpringRaidDaily、MySqlStateStore.RaidRewards|按角色、团种、上海时间 06:00 换日。安徒恩和卢克各 1，漩涡和普雷各 2，用尽后走原概率。|隔离库检查 105 次、锁、重放与无效记录。|
|冒险团四团页|本地实现 · R17Z 本地界面适配|Client110WeeklyDungeonModule、Client110AccountFlagModule|联动 N706、N708、C782、C783 显示名单与剩余额度。|后续集成复测空白、跨日和名单通过。|

## native30raid

[Native30Raid 原生技能书、四项修复与安徒恩卢克联调](../versions/spring95-native30raid/README.md) · [测试与回退](../records/2026-12-29/13-native30raid.md)

|修复|来源|实际修改处|适配与替代|验证|
|---|---|---|---|---|
|原生技能书|[#144](https://github.com/lingzhang-web/110cn/pull/144) · [07fd376c47](https://github.com/lingzhang-web/110cn/commit/07fd376c47cf5a652f6038d52fb769b96bafc58b)|LocalExperienceItemModule、LocalExperienceBookResources、Client110CommercePackets|上游 8 文件提供 C30 与 ACK30。本地适配模板缓存、消耗品栏优先、金库限制和任务进度。本行仅含使用功能。原 C44 候选未上线，已替代。|四书等级边界与隔离库回滚、重登通过。未用同一数据库角色跑完 96 项。|
|挑战任务技能书奖励|本地自研 · Native30 任务配置|Region85/29001.qst 至 29096.qst、quests.json、LocalQuestCatalog.Region85|原奖励外追加 96 本 1031 与 32 本 1204，手动用完合计 480 SP、32 TP。非 #144 的上游发放规则。|[逐项核验与回退](../records/2026-12-29/13-native30raid.md#quest95)|
|材料挑战掉率下调|本地自研 · Native30 相对 R17Z|Region85/29065.qst 至 29096.qst 与 quests.json 的 drops|收集量仍为 2，基础乘 0.9 取整，成长契约再乘 1.2。|[32 项新旧值、测算与回退](../records/2026-12-29/13-native30raid.md#quest95)|
|探索丛林|[#150](https://github.com/lingzhang-web/110cn/pull/150) · [17b36f45b3](https://github.com/lingzhang-web/110cn/commit/17b36f45b31d8ba88ff1b37a9a82b95b84524e3f)|LocalDungeonCombat.Executor、Rules|上游修领主先死后剧情演员阻塞。本服取两文件接入既有战斗逻辑，限定核验 3199、22、迷宫 1、房间 53371。|独立库 120 断言，最终 PVF 和库专项退出码 0。|
|分解机|[#149](https://github.com/lingzhang-web/110cn/pull/149) · [d248e4d7b8](https://github.com/lingzhang-web/110cn/commit/d248e4d7b8c3a00ba5aa2a207cdb73e155d36a8b)|LocalExpertJobShopModule.EndAsync|上游放宽分解师自动落位。本服只合一处业务文件，适配双模式验证，走离目标仍关摊。|95 与 110 的 C623、C35、N526 通过。|
|限次物品|[#151](https://github.com/lingzhang-web/110cn/pull/151) · [922c4a6e8b](https://github.com/lingzhang-web/110cn/commit/922c4a6e8b4ff92082abec5402cd940210ff154b)|LocalItemUsageCounts、Client110FestivalItemsModule、Client110ItemUsagePackets 等 11 文件|上游同步 N528 日、周、累计。本地处理节日模块冲突，接入 CashPackage510Handler 的 commerce 参数和既有进城顺序。|两模式专项及进城顺序通过，未跑上游全套。|
|成就|[#146](https://github.com/lingzhang-web/110cn/pull/146) · [8af005d6d9](https://github.com/lingzhang-web/110cn/commit/8af005d6d9194b97f970d3ff6bb9d0584d2f30fe)|Client110AchievementModule、Client110GameplayRoutes、TownAndMechanics、LocalGuildDungeonModule|上游补 C39、C46 后成就推送。本服调整路由和 ProgressChanged，共四文件，保留公会副本处理。|27 断言及最终专项通过，覆盖重复、满级与会话隔离。|
|原副本重返|[95JP 安徒恩机制](https://github.com/dance-z/95jp-server/tree/af5561ecd45a1eb92e6dfd5d883862006203e709/Server/DfoServer/Game/Raids) · AntonRaidBattle.Rejoin、LukeRejoin、AntonRewardWait|LocalRaidRecruiting.SpringRunReturn、LocalRaidSharedFrames、两个 DungeonPackets 等 7 文件|参考行为后独立实现，未移植协议。仅原队友仍在、原编队及阶段和槽位匹配才恢复原房及已杀状态。保留每日必金和冻结权益，超时允许补领。|安徒恩 6085 断言零失败，卢克旧用例失败及重测见记录。|
|卢克机制|[95JP 卢克机制](https://github.com/dance-z/95jp-server/tree/af5561ecd45a1eb92e6dfd5d883862006203e709/Server/DfoServer/Game/Raids) · LukeRaidPacingPolicy、LukeEnergy、LukeFacilities|LocalRaidMechanics.Luke、SpringLukeStages|独立适配。诞生首次实清解锁，控制室 225/450/600 秒，储藏室 600 秒满能、压制 300 秒。保留原编队、光暗保护与 2100/2400 秒阶段，不移植每日地图或逐设施跨成员去重。|卢克 1926 项通过，联合回放见记录。|
|卢克补领|[95JP 结算参考](https://github.com/dance-z/95jp-server/tree/af5561ecd45a1eb92e6dfd5d883862006203e709/Server/DfoServer/Game/Raids) · LukeRewardRecovery、LukeAutomaticRewards|SpringLukeClaimService、MySqlStateStore.SpringLuke、LocalRaidRewardClaims|与机制共 11 文件，按本服事务独立实现。冻结后满 185 秒进入扫描，沿用回执与每日必金，不重抽。满包转邮件，邮箱满保留。|隔离库在线发奖、容量不足、并发离线补领与重放通过。|

## party-dictionary

[PartyDictionary 原队转攻坚与 95 武器图鉴](../versions/spring95-party-dictionary/README.md) · [逐文件摘要](../versions/spring95-party-dictionary/manifest.json) · [测试与回退](../records/2026-12-29/15-party-dictionary.md)

|改动|来源与依据|修改位置|本服处理|验证与回退条件|
|---|---|---|---|---|
|原队转攻坚|Gitee likingsdee/dnf95-server R19 [卢克团队模式 · dc54cc2d1c8e](https://gitee.com/likingsdee/dnf95-server/blob/dc54cc2d1c8ef64b58f0c5dd4fd8e3b10c3a12f2/Docs/模块/卢克团队模式.md)，仅参考普通队长建团、全员入一队、开战逐人验票的行为|Serve100.Game 和 Serve100.Host [九个文件](../records/2026-12-29/15-party-dictionary.md#files)|本服独立实现转换事务、并发保护、路由和通知，沿用本服协议，未移植上游源码或协议。普雷仅入名册，保留编队登船。|专项 210 项通过，双端待验。丢队、重复建团或扣票异常时暂停转换并评估回退。|
|95 武器图鉴|本服自研。按 Native30Raid 辞典等级、类别和装备索引交叉核对，原隐藏表与主表 ID 无交集。|客户端 `etc/itemdictionary/(r)itemdictionary.etc`|仅筛武器显示行，保留原字节、顺序及名称索引。艾尔文泪湖之雾按后期内容处理。|回读 21538 行，实机待验。误隐藏、收藏或检索异常时恢复原表。|

## growth95

[Growth95](../versions/spring95-growth95/README.md) · [逐项路径与摘要](../versions/spring95-growth95/manifest.json) · [测试与回退](../records/2026-12-29/16-growth95.md)

原生资源来自 PartyDictionary 双端 PVF。下表路径相对 `contents/2022/110levelextensionsystem/`。本服自研部分为离线筛选、编排和校验规则，未替换服务端解析代码。四项实机均待验。

|改动|原生资源与依据|实际路径|本服规则或同步方式|验证与回退触发条件|
|---|---|---|---|---|
|地下城推荐卡|原生希望、魔界大战、漩涡、普雷四卡及副本名称、图标、城镇、任务和名望表|客户端 `contentsguide/cos/dungeonlistguideinfo.cos`|按开放等级、路线和名望分档编排五栏，复用符文/护石入口。推荐区间不改变入场条件。|回读 28 卡。空页、错图或越级推荐时核对双端列表。|
|升级推荐分派|原生两张升级表及分派关系|客户端 `recommendguide/cos/recommendguidelist.cos`|95 仅挂接首表，第二表保留原字节。|核对分派与第二表摘要。误挂高等级表时恢复前版分派。|
|哈林升级路线|原生首表前 50 段及第 51 段哈林路线|客户端 `recommendguide/cos/recommendguidelist/recommendguide1.cos`|保留前 50 段，哈林从 86–93 延至 95，移除根特皇宫和艾尔文泪湖附加推荐。|覆盖 1–95。断档或错误引导时连同分派回退。|
|服务端指南移动校验|前版 TownRouteCatalog 与 SeriaWarpCatalog 原有解析和校验|服务端 `contentsguide/cos/dungeonlistguideinfo.cos`|同步客户端同一份列表，沿用原有等级、任务和位置检查。独立落点代码仅作离线对照，未上线。|实际 DLL 验证 19 个落点及反例。误传或越权时停止使用并评估双端回退。|

## rolev3

[RoleV3](../versions/spring95-rolev3/README.md) · [清单](../versions/spring95-rolev3/manifest.json) · [验证与回退](../records/2026-12-29/20-rolev3.md)

本服基于 RoleV2 和外传离线合版补索引，服务端整合接取、结算和双人挑战。索引计算参考 [dof-dev/pvfine 固定修订](https://github.com/dof-dev/pvfine/blob/429a8f7f42c4b0188cfb2cd945b7fc03efaa500e/internal/pvf/indexhash.go)。独立复核组另引 [同项目的另一修订](https://github.com/dof-dev/pvfine/blob/5b45c7f806357787e15d907d2ea480279f4ede19/internal/pvf/indexhash.go#L31-L40)，按任务 ID 复算 4,249/4,249 项一致。

## rolev2

[RoleV2](../versions/spring95-rolev2/README.md) · [版本清单](../versions/spring95-rolev2/manifest.json) · [验证与回退](../records/2026-12-29/19-rolev2.md)

|改动|原生参考|本服自主适配|验证与回退条件|
|---|---|---|---|
|转职任务分栏|Side96 客户端 PVF 的 questlistfilter.etc，以及 674 辅助装备、675 魔法石、2635 耳环、2670 特性点任务。四例均可同时使用 side 与 character。|仅修改客户端 63 条转职脚本的分类和相关字段。保留职业、奖励与服务端资格判定。原生样本不能证明界面筛选优先级。|全量比对只变 63 项。公网差分通过，实机待验。误显、缺栏或奖励异常时核对加载版本并评估恢复 Side96 客户端。|

## native-job

[已部署，实机待验](../versions/spring95-native-job/README.md) · [清单](../versions/spring95-native-job/manifest.json) · [复现和测试](../records/2026-12-29/21-native-job.md)

|来源|既有行为与本次增量|证据边界|
|---|---|---|
|原生入口|客户端 K 键经 C1880 传递 Grow，沿用 LocalClassChangeCommand。|总调报告线上两次 Grow=3 被旧规则拒绝。客户端未修改。|
|本服旧方案|SpringFirstJob、林纳斯 63 分支、试炼与 C31/C34 接交沿用。RoleV3 已补索引。|旧接交 63 条本地回归通过。|
|本服新增路由|本服自研，`src/Serve100.Host/Client110QuestsCommerceModule.cs` 将待首转确认接入既有任务事务，增加非模态引导。|C1880 本地 63 条通过，试炼阶段空白框待实测。|
|本服提示调整|本服自研，`src/Serve100.Host/LocalEntryModule.cs` 删除进城时待首转角色的林纳斯公告。|仅该提示，未改其他公告或一觉。实机待验。|

两处改动同属首转版 Host。2026-12-29 21:46:31 独立核验通过。若出现流程阻断或转职错误，按本版清单仅恢复 RoleV3 Host。全任务互斥修复不在本版范围内。

## linus-trial

[RoleV4 林纳斯两段首转](../versions/spring95-linus-trial/README.md) · [清单](../versions/spring95-linus-trial/manifest.json) · [逐项来源、前后对照及回退](../records/2026-12-29/22-linus-trial.md)

本服 v31 基于 native-job（8b9b71b）整合。2026-12-29 22:23:53 已切换清单。22:24:54 独立复核通过，原启动器公网差分升级及二次检查通过。F1、真实对话与历史进度补认待验。

|项目|依据与修改处|验证边界|
|---|---|---|
|林纳斯会面与试炼|实机无法选择 7143。客户端新增会面 63 项、试炼改写 63 项、文案 441 条。LocalQuestCatalog.cs、SpringFirstJob.Linus.cs、SpringFirstJob.cs、Client110QuestsCommerceModule.cs 接入两段任务。|双端映射 63/63。真实 F1 和 NPC 对话待验。|
|1000 结算与返回|Client110DungeonModule.Flow.cs、Client110DungeonModule.TownAndMechanics.cs。通关后由林纳斯授职，未合入 7143 双人补丁。|单人与双人离线通过。|
|迁移、互斥与错线|LocalEntryModule.cs、LocalQuests.cs、LocalQuestAwards.cs、SpringQuestConflicts.cs、SpringStoryBranch.cs。先迁移再清理，异常目标保留。|迁移 126 次、异常保留 252 次、冲突 210 组。|
|觉醒与季节限制|LocalQuestCatalog.cs 修正 21102、21139 冒险档。LocalQuests.cs 限制 7012、7013 新接，旧进度保留。|离线任务读回通过。|
|大会材料|LocalDungeonCombat.Executor.cs、LocalDungeonTournament.cs、LocalQuestDrops.cs、LocalTournamentQuestDrops.cs 限定 4099 与 4100。|大会 4697 项断言。|

回退前核查新增任务及在途大会记录，按清单配套恢复前版三件及 RoleV3 客户端。历史记录与任务进度需另核。

## role-v5

[RoleV5](../versions/spring95-role-v5/README.md) · [清单](../versions/spring95-role-v5/manifest.json) · [核验与回退](../records/2026-12-29/23-role-v5.md)

|对象|来源与变化|核验和限制|
|---|---|---|
|Infrastructure|本服 RoleV4 增量，`src/Serve100.Infrastructure/Resources/LocalQuestCatalog.cs` 更换 v6 键，在地区合并前后校验 63 对首转任务。源码与增量摘要见清单 offline。|正式进程 3681 条，落盘 3585 条。K 选职和林纳斯交付待验。|
|客户端|基于 RoleV4 两段任务，将 126 条转职资源归入觉醒同类角色组。|本地完整包与八份差分摘要已核，公网差分 8/8，升级复查 2/2。F1 显示待验。|

## side96-manual

[版本页](../versions/spring95-side96-manual/README.md) · [清单](../versions/spring95-side96-manual/manifest.json) · [候选记录](../records/2026-12-29/24-side96-manual.md) · [部署核验](../records/2026-12-30/01-side96-manual-deployment.md)

以 RoleV5 为前版，归档基线 `4a982f26a73a48e516594619b5c999cf0474bc5b`。本地比对四件服务组件、正式更新清单、完整客户端和八份差分的 SHA-256。首次编译旧件仅在隔离预检使用。部署、存档一致性、备份、隔离更新、联合回归、公网下载核验及正式登录器升级结果由部署方回传。公网核验通过，游戏内验收中。
