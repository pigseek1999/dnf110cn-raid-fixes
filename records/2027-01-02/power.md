# 能源中心经典深渊史诗 75、80、85 级

2027-01-02，替代 #14 的仅调查结论。待肥龙合并到测试服新底板，正式服未部署。

[服务端源码差异](../../patches/server/power-station-epic.patch) · 离线检查代码附后

在 GoldFixed 的 resource 工程根目录上一级应用补丁。新版请按 LocalDungeonDropCatalog 的 WithSecondary 和 PickSecondaryItem 合并。经典深渊 MonsterHell 使用共享等级表，普通 70 级极寒水晶棍的 grade 为 76。直接改变该表会影响其他地图，改副本基准还会改变普通怪物。因此只在 Spring95、101–104、经典深渊、装备通道 2、已判定史诗 4 时改用专属池。保留原始次数、品质判定和单件生成权重，按穿戴等级筛选可生成模板，过滤禁掉、零权重和宠物装备。各档非等概率。未改进图条件、票耗或普通怪物。没有新增插件。

GoldFixed resource Release 编译通过。用 .NET 10 控制台项目引用合并后的 Infrastructure 与 Game，将下方代码用作 Program.cs。首个参数为含 Script.pvf 和 sk.dat 的服务主包目录，第二个参数传 Client110Profile.json。517BBE97 主包 896 组条件检查通过，候选 75 级 201 件（总权重 12770）、80 级 264 件（22660）、85 级 140 件（17500），排除 106020019。新底板允许数量变化，若任意档为空请暂停发布。离线结果不等于实机掉落。

测试服逐图检查经典深渊末波、各难度、进入条件与装备穿戴等级，非史诗及其他区域做对照。旧主包只有格兰迪明确写入 24 张票，前三图需单独确认新底板能触发经典深渊。若新底板有另一条结算流程，先核对调用路径。回退时撤销该差异并用同版源码重编，禁止旧程序集整套覆盖。

```csharp
using Serve100.Game;
using Serve100.Infrastructure.Resources.NativePvf100;
using Serve100.Infrastructure.Resources;
using System.Collections.Immutable;
AppContext.SetSwitch("Serve100.Spring95",true);
System.Text.Encoding.RegisterProvider(System.Text.CodePagesEncodingProvider.Instance);
using var provider=new PvfResourceProvider(args[0]+"/Script.pvf",args[1],budgetPolicy:ResourceBudgetPolicy.Client110);
var type=typeof(LocalDungeonDropCatalog);
var flags=System.Reflection.BindingFlags.NonPublic|System.Reflection.BindingFlags.Static;
var test=type.GetMethod("PowerStationEpic",flags)!;
foreach(uint id in new uint[]{100,101,102,103,104,105,530})
foreach(bool classic in new[]{false,true})
foreach(bool hell in new[]{false,true})
foreach(int channel in new[]{1,2,3,4})
foreach(int rarity in Enumerable.Range(0,8))
if((bool)test.Invoke(null,[classic,id,hell,channel,rarity])! != (id>=101&&id<=104&&classic&&hell&&channel==2&&rarity==4))throw new Exception("scope");
Console.WriteLine("scope 896 OK");
var read=type.GetMethod("ReadEquipmentCandidateUncached",flags)!.CreateDelegate<Func<PvfResourceProvider,uint,string,LocalDungeonDropCandidate>>();
var all=new System.Collections.Concurrent.ConcurrentBag<LocalDungeonDropCandidate>();
Parallel.ForEach(provider.ReadIndex("equipment",1048576).Entries,new ParallelOptions{MaxDegreeOfParallelism=5},pair=>{
if(pair.Key<=2)return;
try{var item=read(provider,(uint)pair.Key,pair.Value);if(item.Rarity==4)all.Add(item);}catch(InvalidDataException){}
});
var pool=(ImmutableArray<LocalDungeonDropCandidate>)type.GetMethod("PowerStationPool",flags)!.Invoke(null,[all.ToImmutableArray()])!;
foreach(var g in pool.GroupBy(x=>x.MinimumLevel).OrderBy(x=>x.Key))Console.WriteLine($"{g.Key}: {g.Count()} weight={g.Sum(x=>(long)x.CreationWeight)}");
if(!pool.Select(x=>x.MinimumLevel).Distinct().Order().SequenceEqual(new int[]{75,80,85})||pool.Any(x=>x.Id==106020019||x.Template==null||x.CreationWeight==0))throw new Exception("pool");
Console.WriteLine("PASS");
```
