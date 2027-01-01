"""Build a separate UTF-8 PVF text overlay. Input must include list/equipment.lst and pot equipment."""
import re, sys
from pathlib import Path
from collections import defaultdict
PATHS = {'29701.qst': 'n_quest/spring95daily/29701_power_proof.qst',
 '29702.qst': 'n_quest/spring95daily/29702_collect_magnium.qst',
 '29703.qst': 'n_quest/spring95daily/29703_exchange_magnium.qst',
 '29704.qst': 'n_quest/spring95daily/29704_explore_silent.qst',
 '29705.qst': 'n_quest/spring95daily/29705_collect_datachip.qst',
 '29706.qst': 'n_quest/spring95daily/29706_metro_center.qst',
 '29707.qst': 'n_quest/spring95daily/29707_exchange_timestone.qst',
 '29711.qst': 'n_quest/spring95daily/29711_anton_blacksmoke.qst',
 '29712.qst': 'n_quest/spring95daily/29712_anton_tremor.qst',
 '29713.qst': 'n_quest/spring95daily/29713_anton_pillar.qst',
 '29714.qst': 'n_quest/spring95daily/29714_anton_energycut.qst',
 '29715.qst': 'n_quest/spring95daily/29715_anton_heart.qst',
 '29716.qst': 'n_quest/spring95daily/29716_anton_volcano.qst',
 '29717.qst': 'n_quest/spring95daily/29717_anton_raid.qst',
 '29721.qst': 'n_quest/spring95daily/29721_luke_birth.qst',
 '29722.qst': 'n_quest/spring95daily/29722_luke_extinction.qst',
 '29723.qst': 'n_quest/spring95daily/29723_luke_spread.qst',
 '29724.qst': 'n_quest/spring95daily/29724_luke_light.qst',
 '29725.qst': 'n_quest/spring95daily/29725_luke_dark.qst',
 '29726.qst': 'n_quest/spring95daily/29726_luke_solium.qst',
 '29727.qst': 'n_quest/spring95daily/29727_luke_raid.qst',
 '29731.qst': 'n_quest/spring95daily/29731_fiendwar_raid.qst',
 '3.set': 'equipment/character/partset/rareset.equ',
 '990008101.stk': 'stackable/region85/region85_990008101.stk',
 '990008102.stk': 'stackable/region85/region85_990008102.stk',
 '990008103.stk': 'stackable/region85/region85_990008103.stk',
 '990008104.stk': 'stackable/region85/region85_990008104.stk',
 '990008105.stk': 'stackable/region85/region85_990008105.stk',
 '990008106.stk': 'stackable/region85/region85_990008106.stk',
 '990008111.stk': 'stackable/region85/region85_990008111.stk',
 '990008112.stk': 'stackable/region85/region85_990008112.stk',
 '990008113.stk': 'stackable/region85/region85_990008113.stk',
 '990008301.stk': 'stackable/region85/region85_990008301.stk',
 '990008311.stk': 'stackable/region85/region85_990008311.stk',
 '990008312.stk': 'stackable/region85/region85_990008312.stk',
 '990008313.stk': 'stackable/region85/region85_990008313.stk',
 '990008314.stk': 'stackable/region85/region85_990008314.stk',
 '990008401.stk': 'stackable/region85/region85_990008401.stk',
 '990009123.stk': 'stackable/spring95/990009123.stk'}
def require(ok, reason):
    if not ok:
        raise ValueError(reason)
def field(t, tag):
    return re.search(r'(?m)^\['+tag+r'\]\s*([^\n]+)',t)[1].strip()
def adjust(t, equipment, read):
    m=re.search(r'(?s)\[int data\](.*?)\[/int data\]',t)
    data=list(map(int,m[1].split()))
    require(len(data)%3==0, 'malformed pot')
    pools=defaultdict(list)
    for i,w,n in zip(*[iter(data)]*3):
        item=read(equipment[i])
        rarity=int(field(item,'rarity'))
        group='legacy' if rarity==2 and '传承' in field(item,'name') else str(rarity)
        pools[group].append((i,w,n))
    pct={'1':40,'2':45,'legacy':12,'3':3}
    total=sum(data[1::3])
    require(set(pools)==set(pct) and all(sum(w for _,w,_ in pools[g])*100==total*pct[g] for g in pct),'pool drift')
    weights={}
    for group,share in [('2',70),('legacy',25),('3',5)]:
        entries=pools[group]
        scale=sum(w for _,w,_ in entries)
        running=prior=0
        for i,w,n in entries:
            running+=w
            upto=running*share*100000//scale
            require(i not in weights and upto>prior and n==1,'invalid weight')
            weights[i]=upto-prior
            prior=upto
        require(sum(weights[i] for i,_,_ in entries)==share*100000,'pool sum')
    raw=' '.join(f'{i} {weights[i]} {n}' for i,w,n in zip(*[iter(data)]*3) if i in weights)
    old='蓝色40%、紫色45%、传承12%、粉色3%'
    require(t.count(old)==1,'description drift')
    return (t[:m.start(1)]+'\n'+raw+'\n'+t[m.end(1):]).replace(old,'紫色70%、传承25%、粉色5%')
def main(src,out):
    require(not out.exists() and src not in out.parents,'fresh external output required')
    def read(p):
        require((src/p).resolve().is_relative_to(src),'invalid path')
        return (src/p).read_text(encoding='utf-8-sig')
    eq={int(i):p for i,p in re.findall(r'(\d+)\s*`([^`]+)`',read('list/equipment.lst'))}
    result={}
    icons={990008301:'`Item/stackable/cash_cn.img` 869',990008401:'`item/creature/creature_egg.img` 2',990009123:'`Item/stackable/consumption.img` 24'}
    icons.update({i:'`Item/stackable/consumption.img` 928' for i in range(990008311,990008315)})
    icons.update({i:'`Item/stackable/consumption.img` 1466' for i in range(990008111,990008114)})
    tasks={29701:10,29702:10,29703:10,29704:10,29705:10,29706:20,29707:10,29731:20}
    tasks.update({i:2 for i in [*range(29711,29716),*range(29721,29726)]})
    for key,path in PATHS.items():
        i=int(key.split('.')[0])
        if i not in tasks and i not in icons and i!=3 and not 990008101<=i<=990008106:continue
        t=read(path)
        if i in tasks:
            tag='int data' if i in (29703,29707) else 'reward int data'
            m=re.search(r'(?s)\['+tag+r'\](.*?)\[/'+tag+r'\]',t)
            require(m and re.search(r'\b2680513\s+'+str(tasks[i])+r'\b',m[1]) and t.count('2680513')==1,path)
            t=t.replace('2680513','990009123').replace('百万金币储钱罐','猫饼')
        elif i==3:
            m=re.search(r'(?s)\[piece set ability\]\s*8\s.*?\[/piece set ability\]',t)
            require(m and field(m[0],'room list move speed rate')=='0.7' and t.count('[room list move speed rate]')==1,path)
            t=re.sub(r'(\[room list move speed rate\]\s*)0\.7\b',r'\g<1>1.2',t)
        elif i in icons:
            expected='`Item/stackable/consumption_cn.img` 127' if i==990009123 else '`Item/stackable/consumption.img` 1221'
            require(field(t,'icon')==expected,path)
            t=t.replace(expected,icons[i],1)
            t=re.sub(r'(?s)\[icon marks\]\s*`Item/IconMark.img` 59\s*\[/icon marks\]\s*','',t)
        else:
            t=adjust(t,eq,read)
        require(t!=read(path),path)
        result[path]=t
    require(len(result)==35,'incomplete overlay')
    for p,t in result.items():
        f=out/p
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_bytes(t.encode())
    print('35 files: 18 quests, 10 icons, 6 pots, 1 set')
if __name__=='__main__':
    main(*(Path(x).resolve() for x in sys.argv[1:]))
