# Run with Python 3.10+ and upstream Tool/Festival2021. Never edits the input.
from pathlib import Path
import base64, struct, sys
if len(sys.argv)!=6:
    raise SystemExit("build.py TOOL_DIR SOURCE SK_DAT PROFILE_JSON EMPTY_OUTPUT_DIR")
tool,src,sk,profile,out=map(Path,sys.argv[1:])
sys.path.insert(0,str(tool.resolve()))
import patch_pvf as pv
C='3a4ee99a0cedd5de182ebc66958ac1420bf7c24d65bb5b8f786d642f235da6fa'
F='674e733b6169f19c66a9e24b883c2ef5501f8c5918ce3799f08363d0b9a24e7a'
G='cce779dab44caaaca3466ba383f8f8cd9cfc18f537f2a80f8f3226bfeb84a2dd'
if not __debug__ or pv.file_sha256(src) not in (C,F): raise SystemExit("wrong source or -O")
out.mkdir(exist_ok=True)
if any(out.iterdir()): raise SystemExit("output must be empty")
def load(f):return pv.Archive(f.read_bytes(),pv.Client100Envelope(sk.read_bytes(),profile))
def tok(n,i,count=1):return a.raw(n)[5*i:5*(i+count)]
def num(i):return struct.pack('<Bi',0,i)
def build(rows,dest,expected):
    manifest=dict(format=pv.FORMAT,sourceSha256=pv.file_sha256(src),replacements=[dict(path=a.string(a.row(n)[1])+'/'+a.string(a.row(n)[0]),expectedRawSha256=pv.sha256(a.raw(n)),rawBase64=base64.b64encode(raw).decode()) for n,raw in rows.items()])
    pv.patch_archive(src,sk,profile,manifest,dest,dest.with_suffix('.json'))
    if pv.file_sha256(dest)!=expected: raise SystemExit("hash mismatch, do not install")
    print(dest,expected)
if pv.file_sha256(src)==C:
    a=load(src)
    rows={}
    for n,level,fame in [(3314054,85,5300),(3314062,90,4412)]:
        prefix=tok(n,0,1279) if n==3314054 else a.raw(n)
        rows[n]=prefix+tok(3314054,1279)+b''.join(map(num,[level,4,0,11,11,fame]))
    build(rows,out/'F.pvf',F)
    del a
    src=out/'F.pvf'
a=load(src)
j=3314062;t=3311577;r=3314061
assert tok(j,1112)==num(90) and tok(j,29)==num(10159649)
idx=num(5062)
group=tok(t,1464)+num(13)+tok(t,1466)+idx+tok(t,1468,6)
solo=tok(r,3368)+tok(j,29,2)+tok(r,3371)+tok(r,3375)+idx
for l,h in [(86,378),(379,1110)]:
 solo+=tok(r,3377)+tok(j,l+1,h-l-1)+tok(r,3815)
rows={j:a.raw(j)+solo,t:tok(t,0,1582)+group+a.raw(t)[1582*5:]}
build(rows,out/'LukeG.pvf',G)
