"""Apply to Feedback96 only. Requires the project's patch_pvf module."""
import hashlib
import struct
import sys
from pathlib import Path
import patch_pvf as pv

src, profile, out = map(Path, sys.argv[1:])
source, side = src/'Script.pvf', src/'sk.dat'
buf = source.read_bytes()
digest = hashlib.sha256(buf).hexdigest()
if digest not in {
    'f6ee9d7a07c4e42ea78c091be0b89e2c1f6b0ad2eeda9e7de8663c155caa6ada',
    '7d79d435effd6d34a1f45227f6b25030b5fc0a5ac9e85836c68808b060e7ff01',
    '025118592c16e770b0f8757513b697bb581434f361e267fef221dd1a6314c0f6',
}:
    raise ValueError("unexpected baseline")
a = pv.Archive(buf, pv.Client100Envelope(side.read_bytes(), profile))
path = 'stackable/spring95/990009123.stk'
raw = a.raw(a.find_targets({path:path})[path])
tokens = [(k, a.string(n) if k in (3,6,8) else n) for k,n in struct.iter_unpack('<Bi',raw)]
edits = []
for tag, before, after in [('attach type',(6,'[trade]'),{'type':6,'string':'[free]'}),
                            ('value',(0,1000000),{'type':0,'int':5000000})]:
    pos = tokens.index((3,'['+tag+']')) + 1
    if tokens[pos] != before:
        raise ValueError(tag)
    edits.append(dict(at=pos,deleteCount=1,insert=[after]))
del a, buf
out.mkdir()
spec = dict(path=path,expectedRawSha256=hashlib.sha256(raw).hexdigest(),tokenSplices=edits)
manifest = dict(format=pv.FORMAT,sourceSha256=digest,replacements=[spec])
pv.patch_archive(source,side,profile,manifest,out/'Script.pvf',out/'receipt.json')
print(hashlib.sha256((out/'Script.pvf').read_bytes()).hexdigest())
