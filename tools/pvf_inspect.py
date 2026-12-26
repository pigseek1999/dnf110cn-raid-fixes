"""Offline helpers for exported 110CN entries. Does not open or install a PVF."""
import argparse
import hashlib
from pathlib import Path
import re
import xml.etree.ElementTree as ET

COS = 'etc/enterablespecialchannel.cos'
ETC = 'etc/enterablespecialchannel.etc'
UI = 'ui/channel/channelchange10.xui'
STR = 'string/ui.chn.str'
BASE = 'f7741ee90817098ace47cef10f600944a07b70395eeafc10403bc0a31c5d271c'
V3 = {
    COS: '419349686eb04d45b13819c8765cf860b0439eba3a354393e1f9fb60f884d1f9',
    ETC: 'f3dae1a2dd90a8bfd44ed3dd714d0ab5afc265151595dcd4c6b183ba35a689bb',
    UI: '3eea6d7163a48f7aa78fde7cbef3073700cd469d33b8d1f20ef4e6f38ad2564f',
    STR: 'efeb313288dff1ee361ecc233014f92ef1ea99685c46721c82693404114e7eaf',
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def conditions(raw):
    text = raw.decode('utf-16-le')
    require(text.startswith('[entarable quest by channel]') and
            text.endswith('[/entarable quest by channel]\n\0'), 'COS header, encoding or terminator')
    blocks = re.findall(r'\[channel\](.*?)\[/channel\]', text, re.S)
    require(len(blocks) == text.count('[channel]') == text.count('[/channel]') == 22, 'Expected 22 COS blocks')
    keys = [re.findall(r'\[type\]\s+(\d+)', b) for b in blocks]
    require(all(len(k) == 1 for k in keys), 'Missing or duplicate type field')
    ids = [int(k[0]) for k in keys]
    require(len(set(ids)) == len(ids), 'Duplicate channel type')
    require([23, 32, 45] in [ids[i:i+3] for i in range(len(ids))], 'Expected 23, 32, 45 in order')
    for kind, quest, level, events in [(23, 12829, 86, []), (32, 2903, 90, []), (45, 8672, 95, ['2449'])]:
        b = blocks[ids.index(kind)]
        for field, expected in [('quest index', [str(quest)]), ('limit level', [str(level)]), ('open event', events)]:
            require(re.findall(r'\[' + field + r'\]\s+(\S+)', b) == expected, f'{kind}: {field}')
        require(b.count('[is follow channel enable]') == 1, f'{kind}: follow flag')
        print(f'type={kind} quest={quest} level={level} event={events}')


def window(raw, strings):
    root = ET.fromstring(raw.decode('utf-16-le').rstrip('\0'))
    tabs = [e.get('ID') for e in root.iter() if re.fullmatch('STR:tab[0-9]+', e.get('ID', ''))]
    require(tabs == ['STR:tab0'+str(i) for i in range(1, 5)], f'Unexpected tabs: {tabs}')
    slots = [e for e in root.iter() if re.fullmatch('STR:slot[0-9]+', e.get('ID',''))]
    require([e.get('ID') for e in slots] == [f'STR:slot0{i}' for i in range(4,-1,-1)], 'Expected five V3 slots')
    labels = strings.decode('utf-16-le').splitlines()
    for i, el in enumerate(slots):
        key = f'raid_channel_{19+i}'
        titles = [e.get('string') for e in el.iter() if e.get('ID') == 'STR:txt_title_slot']
        require(titles == [f'STR:<20::{key}>'], f'Title mismatch: {key}')
        names = [s.partition('>')[2] for s in labels if s.startswith(key+'>')]
        require(len(names) == 1 and names[0], f'Missing or ambiguous string: {key}')
        print(el.get('ID'), el.get('Pos'), key, names[0])


def check(folder):
    raw = {n:(folder/n).read_bytes() for n in V3}
    conditions(raw[COS])
    window(raw[UI], raw[STR])
    different = [n for n, data in raw.items() if sha(data) != V3[n]]
    require(not different, 'Raw bytes differ from V3, inspect locally: '+', '.join(different))
    print('OK: four raw entries match V3. Other entries and runtime behavior remain untested.')


def prepare(source, dest):
    raw = source.read_bytes()
    require(sha(raw) == BASE, 'Expected the pvf-base raw COS. Do not reapply or overwrite custom edits.')
    snippet = Path(__file__).resolve().parents[1]/'patches/client/v3/enterablespecialchannel.cos.txt'
    text = raw.decode('utf-16-le')
    match = list(re.finditer(r'\[channel\]\s+\[type\] 45\s+\[quest index\] 8672\s+\[limit level\] 95\s+\[open event\] 2449\b', text))
    require(len(match) == 1, 'Missing or ambiguous anchor')
    start = match[0].start()
    edited = (text[:start] + snippet.read_text(encoding='utf-8') + ' ' + text[start:]).encode('utf-16-le')
    conditions(edited)
    require(sha(edited) == V3[COS], 'Unexpected patch or line endings')
    with dest.open('xb') as f:
        f.write(edited)
    print('OK: saved V3 COS only', len(edited), sha(edited))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('check').add_argument('folder', type=Path)
    prep = commands.add_parser('prepare')
    prep.add_argument('source', type=Path)
    prep.add_argument('dest', type=Path)
    args = parser.parse_args()
    try:
        if args.command == 'check':
            check(args.folder)
        else:
            prepare(args.source, args.dest)
    except (OSError, ValueError, ET.ParseError) as exc:
        parser.exit(1, f'STOP: {exc}\n')
