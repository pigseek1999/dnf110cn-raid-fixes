'''Usage: python jan01_feedback_pack.py source_dir overlay_dir profile_json new_dir
Requires project patch_pvf on PYTHONPATH. Only the three audited inputs are supported.
'''
from pathlib import Path
import sys, re, hashlib, base64, struct
import patch_pvf as pv
if not __debug__:
    raise RuntimeError('validation must remain enabled')
stack = sys.argv[-1] == '--cat-stack'
root, overlay, profile, out = map(Path,sys.argv[1:-1] if stack else sys.argv[1:])
source=root/'Script.pvf'
side=root/'sk.dat'
digest=hashlib.sha256(source.read_bytes()).hexdigest()
assert digest in {
 '3171a69f5b0d583bd44870eba3d2fe5ea05378e20851aef67ddc915c8ea095e8',
 '4f2e970ac9ec94c48af0dbbeebe9609fd18d4765a4104040967c31fd8c6a5d94',
 '421e120dc21c33aa4182b30ade34b52074a5b5ffd3358ee8d16054ce743e4a85'}
out.mkdir()
buf=source.read_bytes()
a=pv.Archive(buf,pv.Client100Envelope(side.read_bytes(),profile))
paths={p.relative_to(overlay).as_posix().lower():p for p in overlay.rglob('*') if p.is_file()}
paths.update({f'string/{k}.chn.str':f'string/{k}.chn.str' for k in ['quest','stackable']})
idx=a.find_targets(paths)
cache={}
for p,i in idx.items():
 raw=a.raw(i)
 cache[p]=(raw,[] if p.endswith('.str') else [(t,a.string(n) if t in (3,6,8) else n) for t,n in struct.iter_unpack('<Bi',raw)])
del a,buf
manifest=dict(format=pv.FORMAT,sourceSha256=digest,replacements=[])
def sha(x):return hashlib.sha256(x).hexdigest()
for path,(raw,t) in cache.items():
 rec=dict(path=path,expectedRawSha256=sha(raw))
 manifest['replacements'].append(rec)
 if path.endswith('.str'):
  s=raw.decode('utf-16le')
  if 'stackable' in path:
   if stack:
    import cat_stack
    s=cat_stack.description(s)
   for i in range(990008101,990008107):
    pattern=r'(?m)^(explain_'+str(i)+r'>[^\r\n]*?)蓝色40%、紫色45%、传承12%、粉色3%'
    s,n=re.subn(pattern,r'\1紫色70%、传承25%、粉色5%',s)
    assert n==1,(path,i)
  else:
   s,n=re.subn(r'(?m)^(jan01_(?:condition|depend)_2970[37]>[^\r\n]*?)百万金币储钱罐',r'\1猫饼',s)
   assert n==4,n
  rec['rawBase64']=base64.b64encode(s.encode('utf-16le')).decode()
  continue
 edits=rec['tokenSplices']=[]
 def edit(at,n,*values):edits.append(dict(at=at,deleteCount=n,insert=[{'type':0,'int':x} if isinstance(x,int) else {'type':6,'string':x} if isinstance(x,str) else x for x in values]))
 if path.endswith('.qst'):
  edit(t.index((0,2680513)),1,990009123)
 elif path.endswith('rareset.equ'):
  edit(t.index((3,'[room list move speed rate]'))+1,1,dict(rawHex=struct.pack('<Bf',2,1.2).hex()))
 else:
  new=paths[path].read_text(encoding='utf8')
  if '[upgradable legacy]' in new and '紫色70%' in new:
   start=t.index((3,'[int data]'))+1
   end=t.index((3,'[/int data]'))
   edit(start,end-start,*map(int,new.split('[int data]')[1].split('[/int data]')[0].split()))
  else:
   m=re.search(r'\[icon\]\s*`([^`]+)` (\d+)',new)
   edit(t.index((3,'[icon]'))+1,2,m[1],int(m[2]))
   if (3,'[icon marks]') in t:
    start=t.index((3,'[icon marks]'));edit(start,t.index((3,'[/icon marks]'))-start+1)
 if stack and path.endswith('/990009123.stk'):
  import cat_stack
  cat_stack.update(t,edit)
  edits.sort(key=lambda e:e['at'])
assert len(manifest['replacements'])==37
pv.patch_archive(source,side,profile,manifest,out/'Script.pvf',out/'receipt.json')
print(root,hashlib.file_digest((out/'Script.pvf').open('rb'),'sha256').hexdigest())
