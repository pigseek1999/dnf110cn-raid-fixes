# 项目二：宠物装备精粹淬炼（C874 宠物装备目标 + 48 件新装备 + 5 个精粹）

2026-12-30 · 本地服务端与数据补丁（未上服、未实机） · [服务端补丁](../../patches/server/spring95-petforge.patch) · [数据补丁](../../patches/data/spring95-petforge-data.patch)

> 按用户 12-30 下午“更换目标，启动项目二”的要求制作。肥龙近期主攻外传 `29001–29096`、首转、团本与掉落；宠物系统未立项（[Issue #4](https://github.com/pigseek1999/dnf110cn-raid-fixes/issues/4) 仍 0 回复）。本包避开外传/每日任务、008-B 掉落表和现有 670 件宠物装备，只在既有 C874 物品变换上扩展宠物装备目标与“融合/精粹淬炼”机制。**本地编译和自动测试通过，可更新测试；尚未上服、未实机；客户端 C874 能否选中宠物装备这一 UI 入口仍需实机确认。**

## 一、已经做到哪一步

### 1. 服务端（C# 补丁）

- 复用既有 C874 物品变换（9B→5B 旧路径与 10B→6B 新路径都走同一份 Plan）。
- 在现有装备转换器分支增加 `Argument0 == 7` 的宠物装备分支：目标在宠物装备包 `list7 slot 160–215`，从 `LocalSpecialAssets` 读取并移除旧件，在原槽位生成新实例；源道具与目标走既有 prepared 事务，失败回滚，重放返回 Replay。
- 目标校验：必须为 `PetArtifact`、未锁定、未到期、无 `DisjointRestricted`/`Amalgamation`、模板在来源的 `[transformation input]` 中；穿戴中 `list3` 不支持，需先卸下。
- 同色输出：按目标 `WornSlot`（红 27 / 蓝 28 / 绿 29）过滤候选；排除当前模板，避免“淬炼后还是同一组合”。
- 累计次数存入 `LocalPetArtifactDetail.Refinements`（默认 0，`JsonIgnore` 默认值，旧存档兼容）；服务端按 0–99 / 100–999 / ≥1000 校验精粹品阶，并持久化。
- 淬炼成功后在 ACK 后发服务器公告，显示累计次数和解锁档位；融合重置计数，不发这条公告。
- 改动文件：`LocalPetEvolution.cs`、`LocalPetEvolutionCatalog.cs`、`LocalSpecialAssets.cs`、`LocalItemTransformationModule.cs`、`Client110FestivalItemsModule.ItemActions.cs`、新增 `LocalPetArtifactForgeRules.cs`，以及测试 `PetArtifactForgeTests.cs`。

### 2. 新宠物装备（48 件）

| ID 段 | 数量 | 用途 |
|---|---:|---|
| `990009111–113` | 3 | 本系统稀有（红/蓝/绿） |
| `990009121–123` | 3 | 碎裂残片（同色；失败产物，不能继续融合/淬炼） |
| `990009201–214` | 14 | 赤红高阶：1 词条 4 + 2 词条 6 + 3 词条 4 |
| `990009221–234` | 14 | 湛蓝高阶：1 词条 4 + 2 词条 6 + 3 词条 4 |
| `990009241–254` | 14 | 翠绿高阶：1 词条 4 + 2 词条 6 + 3 词条 4 |

- 路径：`equipment/creature/petforge/<id>.equ`；模板 rarity 最高为 3。
- 词条只使用现有宠物装备有现行样例的原生字段：赤红 `creature physical attack`（30）/`physical critical hit`（1）/`attack speed`（1）/`equipment damage rate`（1）；湛蓝 `creature magical attack`（30）/`magical critical hit`（1）/`cast speed`（1）/`move speed`（1）；翠绿 `physical attack`（5）/`magical attack`（5）/`attack speed`（1）/`all elemental attack`（3）。
- 1/2/3 词条组合各一个模板，共 14/色；名称直接带组合，`[explain]` 写明当前词条数值和档位使用说明。
- **没有**使用 `final damage`/`skill attack`/`critical damage`/`strength`，因为现有 670 件宠物装备中 0 样例，不能保证客户端显示/生效。

### 3. 精粹与融合规则（5 个来源道具）

路径 `stackable/petforge/<id>.stk`：

| ID | 名称 | 目标输入 | 结果 |
|---|---|---|---|
| `990009401` | 融合精粹·初阶 | 现有在表 rarity 1（59 件） | 50% 同色本系统稀有；50% 同色碎裂残片 |
| `990009402` | 融合精粹·高阶 | 现有在表 rarity 2（104 件）+ 本系统稀有（3 件） | 25% 同色高阶 1 词条；75% 同色碎裂残片 |
| `990009403` | 淬炼精粹·一阶 | 42 件高阶 | 累计 0–99 时用；重铸 1 条；计数 +1 |
| `990009404` | 淬炼精粹·二阶 | 42 件高阶 | 累计 100–999 时用；重铸 2 条；计数 +1 |
| `990009405` | 淬炼精粹·三阶 | 42 件高阶 | 累计 ≥1000 时用；重铸 3 条；计数 +1 |

- 来源道具都是 `[stackable type] [etc] 0` + `[action type] [item change]` + `[transformation input]`/`[transformation output]`，结构与现有金秋券/宠物进化石一致。每个组至少 2 个输入 ID（服务端要求，否则会误判为宠物进化）。
- 同色过滤后，401 每色 1 成功 + 1 碎裂（50%）；402 每色 4 个 1 词条权重 1 + 碎裂权重 12（25%）。
- 融合/淬炼都消耗 1 个来源 + 1 件目标；融合失败也消耗目标，给同色碎裂残片。

### 4. 获取入口

- 只扩体现有 **宠物装备领主掉落袖珍罐 `10343728`** 的 `[etc]` 池：追加 5 个精粹，每个权重 100,000；原池 57 项总权重 10,000,000，改后 62 项总权重 10,500,000。
- 出任意精粹概率约 **4.76%**（单个约 0.95%）。
- **没有改** `itemdropinfo*` 掉落表、`29001–29096` 任务、`29101–29163` 首转、85–90 每日包、现有 670 件宠物装备定义；只改了 `10343728.stk` 的 `[etc]` 池。
- 数据补丁包含：48 个 `.equ`、5 个 `.stk`、修改后的 `10343001/10343728.stk`、`list/equipment.lst` 与 `list/stackable.lst` 的二进制追加。补丁可应用到 V4-Pots 提取树，不需要手工改两只单行列表。

## 二、验证结果（本地）

- Release 构建：`Serve100.Next.slnx` 0 warning / 0 error。
- 新增 `PetArtifactForgeTests`：7/7（含环境门控的数据包/真实 PVF 测试）：
  - 精炼消耗来源、计数 +1、原位替换、真实 SQLite 提交与读回；
  - 99/100/999/1000 边界与错误品阶拒绝；
  - 融合保持同色、重置计数；
  - 锁定/错误目标/错误模板/错误容器拒绝；
  - 48 个生成装备 + 5 个来源 + 修改罐解析；
  - 163 个现有融合目标在 **V4-Pots 实际 PVF** 下逐件通过 `GetPetArtifactTemplate`。
- 现有宠物/宠物装备回归：`PetArtifactForgeTests` + `PetEvolutionPersistenceTests` + `SpecialAssetsTests` + `DungeonCommerceTests` + `PetBag/Hatch/Care/Rename/Consumable/Growth`：**63/63 通过**。
- 服务端补丁：`git apply --check` 通过，工作树 Release 构建通过。
- 数据补丁：在干净 V4-Pots 提取树子集上 `git apply --check` / `git apply` 通过；结果与生成树逐字节一致（列表、原罐哈希一致）。
- **没有实机**：没有启动客户端，也没有在游戏内打开包装备、开罐或观察 C874 结果。

## 三、未解决 / 需要优化或另辟蹊径的问题

1. **C874 能否把宠物装备当目标（最关键，未证实）**
   - 现有 C874 真实抓包只有普通背包 list0 和宠物 list7 slot0；没有 `list7 slot160–215` 的实例。
   - 静态分析未见 list7 排除宠物装备的硬编码，客户端 C26 分解/拖拽已能选中宠物装备，可行性中高；但必须在真实客户端把一件未穿戴宠物装备放入物品转换目标槽，观察是否发出 `list=7, slot=160..215`，以及 ACK 后宠物栏刷新和 tooltip。
   - 若 C874 不可行：最稳的 fallback 是 **C26 宠物装备分解**（已验证 UI）；届时需要改为“分解旧装备→精粹→新装备”，会消耗旧装备实例，词条/次数/锁定语义要重新设计。当前没有做这条 fallback。
2. **当前 C874 路由/字节长度需确认**
   - 当前 110CN 客户端应为 10B 请求 / 6B ACK（`Client110FestivalItemsModule.PetEvolution874Handler`）；旧 `Client100GameplayRoutes` 为 9B/5B。两条路径都已共享本 Plan，但实机测试前需确认服务器实际启用哪条，避免协议长度错误掩盖 UI 结论。
3. **“史诗”品阶无法用现有宠物装备原生表示**
   - 670 件现有宠物装备最高 rarity 3（品阶键名旁证为 unique），没有 rarity 4 样例。
   - 本方案最高档使用 rarity 3，产品名用“高阶”，没有硬叫“史诗”。若必须显示史诗，需要改 rarity 4（无客户端先例，需先验证）或改客户端品阶配置；请确认接受“高阶（rarity 3）”还是另做 rarity 4 试验。
4. **最终伤害/技能攻击力/暴击伤害/力量没有原生字段**
   - 现有 670 件宠物装备中 `[final damage]`、`[skill attack]`、`[critical damage]`、`[strength]` 均为 0 样例；强行写无法保证显示/生效。
   - 当前只用 `equipment damage rate`、`attack speed`、`all elemental attack`、`creature physical/magical attack` 等有样例字段。若产品坚持这些词条，需要另走 buff/appendage/自定义战斗结算，或客户端/服务端新规则；这超出纯 PVF 宠物装备模板。
5. **累计次数/逐实例词条无法在原生 tooltip 动态显示**
   - `[explain]`/`[basic explain]` 是模板级静态文本；本方案为每种词条组合建独立模板，所以能显示当前组合，但累计次数只通过服务器公告和精粹说明显示。
   - 若要求在宠物装备 tooltip 内直接显示精确累计次数/已解锁条数，需要客户端补丁/额外 UI；或改设计为每个次数档独立模板（组合爆炸）。
6. **资源索引/物品词典未更新**
   - 未改 `list/equipment_indexhash.etc`、`list/stackable_indexhash.etc`、`itemdictionary/(r)stackabledictionary.etc`。V4-Pots 新增 9 个外传罐时也没有更新 `stackable_indexhash.etc`，需确认客户端是否仍能正常显示/检索自定义宠物装备与精粹；若出现缺失，需要补索引/词典或由维护方确认正确做法。
7. **开罐获取未实机验证 / 权重需确认**
   - `10343728` 的 `[etc]` 池追加 stackable 后的实际开罐结果未实测；4.76% 的任意精粹概率与 100k/个权重只是初版，可按手感调整。
   - 若直接追加 stackable 到 `[etc]` 在客户端显示异常，可另做“新精粹礼盒”或其它自定义获取入口，而不动任务/掉落表。
8. **自定义名称/说明的显示**
   - 新 `.equ` 使用直接中文 `[name]`/`[explain]`（现有 `.stk` 有直接中文样例，但 `.equ` 宠物装备没有同样先例）；需实机确认客户端显示。若需字符串表 key，可将名称/说明改为 key 并补 `equipment.chn.str`，逻辑不受影响。

## 四、边界与未做

- 未改任何任务（`29001–29096`、`29101–29163` 等）、任务索引、每日任务、`itemdropinfo*`、008-A/008-B。
- 未改现有 670 件宠物装备、宠物蛋、宠物附魔/进化/孵化、春节 V4/V5 宝珠/收集箱。
- 未做 Issue #4 的“闲置宠物产出”“每日任务保底”“锁定词条”“摧毁史诗取词条”；当前只做宠物装备融合/淬炼线。
- 未提交原始 PVF、客户端资源、账号、服务器地址或原始日志；数据补丁只含小型文本资源和两只单行列表的二进制 diff。
- 未上服、未合并 docs 分支；本记录放在独立分支，便于与当前 V4-Pots 及外传改动并行测试。

## 五、建议的测试顺序

1. 以 V4-Pots EFD133E0 提取树为基线应用数据补丁：
   ```bash
   git apply --check spring95-petforge-data.patch
   git apply spring95-petforge-data.patch
   ```
   重新生成客户端/服务端 PVF；确认两端一致，重启服务端。
2. 在服务端基线（`work-008a` 对应 `8bb0023`）应用服务端补丁并 Release 构建；新增测试分组 `PetArtifactForgeTests` 先跑。
3. 用测试号确认 `10343728` 能开出精粹；把一件现有 rarity1 红/蓝/绿宠物装备放入宠物装备包，用初阶精粹走 C874；观察是否可选中、是否给同色稀有/碎裂。
4. 再测高阶融合→1 词条→连续淬炼 100/1000 档位、错用低阶拒绝、重登后计数保留、进度公告。
5. 最后测锁定/穿戴中/到期/错误槽拒绝，以及 C110 10B/旧 9B 路径互不回归。

## 六、请肥龙/维护方帮确认

- 当前客户端是否允许 C874 目标槽选择 `list7 160–215`；若不允许，是否接受改走 C26 分解 fallback。
- rarity 3 显示为 unique/神器是否可接受，还是要试 rarity 4/客户端品阶。
- 词条是否接受当前有原生样例的字段；最终伤害/技能攻击力需要另做，是否排进后续。
- `stackable_indexhash.etc`/词典未更新是否是问题；开罐权重是否合适。
- 若以上测试通过，再由维护方决定是否把本记录/补丁合并入 docs 或整理成版本；本记录不是发布版本。
