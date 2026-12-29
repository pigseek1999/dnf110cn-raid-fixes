# 008-A 深渊派对关注度（代码补丁，待移植/未部署）

> 状态：补丁已在公开 12-25 基线与 12-28 快照上编译、自动测试通过；**未应用到当前 Spring95/RoleV5 服务端，未做游戏内实测**。当前 RoleV5 服务端源码不在本机，需维护组按接入点移植后再实测。
> 关联：008-B 掉率见 [04-drop-rate-008b.md](04-drop-rate-008b.md)；007 外传奖励方案见 [05-sidequest-rewards-007.md](05-sidequest-rewards-007.md)。本次不包含“深渊召唤”横幅/关注度 HUD 等客户端表面效果。

## 交付

- 最小服务端代码补丁（含测试）：[spring95-hell-party-attention.patch](../../patches/server/spring95-hell-party-attention.patch)
- 新增源码：`src/Serve100.Game/LocalHellParty.cs`
- 新增测试：`LocalDungeonSelectionReturnTests.HellParty.cs`、`HellPartySettlementTests.cs`、`DungeonDropResourceTests.HellParty.cs`、`LocalPartyDungeonCoordinatorTests.HellParty.cs`
- 补丁基于公开 12-25 基线；在 12-28 公开源码 + 对应旧测试上 `git apply` 无冲突、构建通过。**不是直接针对当前 RoleV5 源码的 diff**。

## 规则（按用户 02:01 定稿）

1. **角色个人关注度**：`LocalGameplayProfile.HellPartyInterest`，0–100；随角色存档 JSON 自动持久化，旧档缺失为 0；读时 >100 的异常值钳到 100；默认 0 不写入 JSON。
2. **累积**：普通白图成功结算 +20，上限 100，5 把满。只在首次 `LocalDungeonPlayResultCommand` 成功结算加；回放不重复加。组队时每名成员各自在自己的结算中加。
3. **触发与清零**：满 100 后下一次进入符合条件的普通白图，入场准备阶段触发并立刻清零（与入场同事务；入场失败回滚不扣；放弃/失败不返还）。
   - 普通白图判定：`UsesOrdinaryRewards`、`UsesOrdinaryMonsterDrops`、消耗疲劳，排除特殊/活动/公会/塔/剧情演出/材料入场/智慧/监视者/阿巴顿/竞技场/红玉/暴风航线/操作希望等模式（完整条件见 `LocalHellPartyRules.Eligible`；任务图仍可累积）。
   - **组队**：`LocalPartyDungeonCoordinator` 在正常进图前按队伍顺序选第一个满值成员，通过 `LocalDungeonPlanningIdentity.HellPartyTrigger/HellPartyConsumeCharacter` 给全队同一提示；全队进入同一个模式，只清被选中成员的关注度，其余满值保留。地图不满足普通白图条件时忽略提示、不扣。
4. **有可用经典深渊方案**：复用 `LocalClassicHellRules.PrepareForEntry/Activate` 强制进入真实经典深渊（房间/怪物/结算/深渊掉落不变），**不耗邀请函**（`ClassicHellFree=true`，`RunEntryCost=null`）；**不发普通通关奖励**（免费卡、付费卡、SpecialReward、CompletionReward、通关经验均不发）；深渊怪物自身掉落/击杀经验照常；普通疲劳按原图消耗。
5. **没有可用经典深渊方案**（1–58 全部、高等级非深渊白图，以及方案生成失败/带任务连接等不能替换的图）：`HellPartyMode=BossRareVisit`，不改房间、不改普通翻牌。首要 Boss 死亡时，在其掉落中额外加 **1 件稀有装备**：
   - 紫 rarity2 80%、粉 rarity3 20%；从该 Boss 等级的 channel2 装备池取；
   - 只接受完整可用装备模板；排除蓝装、史诗、宠物装备/神器/堆叠物；某档为空回退另一档，两档都空则不产生；不会退回蓝装；
   - 不消耗 luck、不重掷原主掉落/翻牌；额外掉落使用独立 SHA-256 随机域；
   - 只在**首要 Boss 偏移**触发一次（`TryPrimaryBossActorOffset`，按 `ActorFirst` 对齐）；
   - 原生 16 个地面物上限：原掉落已满 16 时，额外件替换最后一个普通掉落以保证必出（无法同时做到“必出 + 原样保留第 16 个”；未改上限）。
6. **免费真深渊 vs 来访的判定**：依据该地图能否生成经典深渊方案，不硬编码等级。59 级起有方案的图走免费真深渊；方案生成失败则回退来访。1–58 无方案图全部为来访。
7. 普通白图不按 V3 计划额外发 72 张邀请函，邀请函留给主动深渊；本次未加普通图邀请函。
8. 表面效果按用户“先不做表面功夫”的指示未做：无“深渊召唤”横幅、旧关注度 HUD、N488 提示或 N28/N29 图标。玩家暂时看不到进度，需 GM 查档或后续 UI。

## 自动测试

仓库自带控制台 runner，Release；补丁在 12-25 基线和 12-28 快照上构建均为 0 警告 0 错误。新增 8 项全部通过：

| 新测试 | 结果 |
|---|---|
| `HellPartySettlementTests` 3 项（普通/Visit +20、回放幂等、免费深渊清零与不加、规则/JSON/80-20） | 3/3 |
| `LocalDungeonSelectionReturnTests` 008-A 3 项（满值→免费真深渊、满值无方案→来访、80 点不触发） | 3/3 |
| `DungeonDropResourceTests` 008-A 1 项（来访首要 Boss 必出 1 件紫/粉、200 种子两类都出现、不重掷主掉落） | 1/1 |
| `LocalPartyDungeonCoordinatorTests` 008-A 1 项（3 人队、两名满值、只清第一个满值、全队同一模式） | 1/1 |

本机 12-25 基线相关回归：选图/经典深渊 20/20、掉落资源 52/52、`DungeonDropTests` 7/7、结算基础 15/15、档案相等 9/9、GameplayAssets 16/16、Architecture 2/2、DropIntegration 2/2、队伍协调 49/49，均通过。12-28 快照的干净副本上只复跑新增 8 项，8/8 通过。

关键覆盖：
- 满值入场一次 → 免费真深渊，不耗 24 张邀请函，关注度归 0；同请求重放不二次扣/不重触发；检查点恢复后 `ClassicHellFree=true`、模式保持。
- 满值入场无方案 → Visit；不耗票；关注度 0；重放与检查点保持 Visit。
- 80 点入场 → 普通入场，不扣。
- 普通/Visit 通关 80→100；结算回放不重复加；免费真深渊不加。
- 免费真深渊不发普通卡/付费卡/Special/Completion；合成掉落中普通模式与免费深渊模式不产生额外件。
- 组队：两名成员满值时全队 Visit，只清队序第一个满值，另一名满值保留。

**注意**：以上是服务端自动测试，不等于游戏实测；未验证当前客户端是否接受“普通入图后被服务端强制换成经典深渊房间”。需要维护组部署后实机确认。

## 已知缺口/风险（部署前请核对）

1. **当前 RoleV5 源码缺失**：本补丁基于 12-25/12-28 公开源码，不保证直接 `git apply` 到当前 Spring95 服务端。接入点见下文；若当前服务端已有自己的免费深渊/普通奖励入口，优先复用其能力，不要照搬行号。
2. **59 级「追击歼灭战」能否生成经典深渊方案未实测**：取决于服务端 PVF/世界地图的 `[hell dungeon]`、邀请函条件、`etc/hellparty.etc`、seal door 配置；`PrepareClassicHell` 会拒绝带 `QuestConnections` 的图。若 59 级图不能生成方案，会按设计回退为来访；真免费深渊可能实际从更高等级才开始。
3. **客户端接受度未实测**：常规入图请求里 `ClassicHellRequested=false`，服务端把它变成经典深渊；N29 房间数据会改成深渊房，但客户端是否会因未点深渊模式/未扣邀请函而表现异常，需实机确认。若客户端拒绝，需要改成在选图/进图时显式让客户端发深渊标记或补客户端显示。
4. **额外掉落等级**：按 Boss `monster.Level` 选池（与该 Boss 原掉落窗口一致），不是 `definition.BasisLevel`。低等级紫/粉池缺失时回退/跳过，由掉落表决定。
5. **16 个地面物上限**：满 16 时额外件替换最后一个普通掉落，是原生上限取舍；未改上限。
6. **组队额外件归属**：每名成员各自规划/拾取，可能出现每人各一件，也可能按当前 RoleV5 的共享掉落所有权不同；需实机确认是否改为“全队仅一件”。
7. **无查看/GM 命令**：没有新增关注度查询协议或 GM 指令；表面效果未做，玩家看不到进度。
8. **免费真深渊的“普通通关奖励”范围**：已屏蔽卡、Special、Completion、通关经验；若还包括冒险团经验、租借点等，请在 `SuppressOrdinaryClear` 接入处补充。

## 移植接入点

1. `Serve100.Game` 新增 `LocalHellParty.cs`（规则、`LocalHellPartyRunMode`、JSON 字段）。
2. `LocalGameplayProfile` 增加 `byte HellPartyInterest`（`WhenWritingDefault`）；无需 SQL schema 迁移。
3. `LocalDungeonDefinition` 增加 `ClassicHellFree`，`RunEntryCost` 在免费时返回 null；`LocalClassicHellRules.PrepareForEntry` 增加 `free` 形参，`Activate` 后设置 `ClassicHellFree`。
4. `LocalDungeonState` 增加 `HellPartyMode`；`LocalDungeonCheckpoint.Restore` 恢复 `ClassicHellFree`。
5. `LocalDungeonExecutor` 入场：`PrepareForEntry` 前计算触发；处理 `hellPartyMode`、清零关注度写入、`started.HellPartyMode`。组队通过 `LocalDungeonPlanningIdentity` 的提示共享触发/消费者。
6. `LocalDungeonSettlementExecutor`：免费真深渊抑制普通奖励；普通/Visit 成功结算 +20（仅非 replay）。
7. `LocalDungeonDropCatalog.RollCore`：追加首要 Boss 来访稀有掉落（`RollHellPartyVisitDrop`/`TryVisitPool`）。
8. `LocalPartyDungeonCoordinator`：创建共享 `fixedIdentity` 后，正常进图前按队序选第一个满值成员并设置提示；当前 RoleV5 队伍入口若已改，按同语义接入。

## 回退

- 代码补丁整体回退即可，无 SQL schema/存档破坏：旧档无 `HellPartyInterest` 时按 0；字段默认省略。已写入的关注度字段在回退后作为未知 JSON 根字段保留（不丢档）。
- 回退后经典深渊恢复按邀请函消耗、普通通关奖励恢复原逻辑；来访额外掉落不再产生。
