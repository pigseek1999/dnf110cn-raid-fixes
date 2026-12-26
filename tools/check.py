"""Check handoff records and optionally build a release from tracked files at HEAD."""
import argparse
from datetime import date
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def read_tree(revision):
    if revision == 'HEAD':
        names = git('ls-tree', '-rz', '--name-only', 'HEAD')
    else:
        names = git('ls-files', '-z')
    result = {}
    for name in names.decode().strip('\0').split('\0'):
        if not name:
            continue
        raw = git('show', revision + ':' + name)
        require(len(raw) <= 1024 * 1024 and b'\0' not in raw, f'Binary or oversized file: {name}')
        require(name.endswith(('.md', '.py', '.patch', '.cos.txt', '/manifest.json')) or
                name in {'.gitignore', '.gitattributes'}, f'Unexpected file: {name}')
        result[name] = raw
    return result


def links(name, files):
    text = files[name].decode('utf-8')
    refs = set()
    for url in re.findall(r'\]\(([^)]+)\)', text):
        if url.startswith(('https://', '#')):
            continue
        path = posixpath.normpath(posixpath.join(posixpath.dirname(name), url.split('#')[0]))
        require(path in files, f'Broken link in {name}: {url}')
        refs.add(path)
    return refs


def verify(files):
    refs = {n: links(n, files) for n in files if n.endswith('.md')}
    versions = {}
    records = set()
    for name, raw in files.items():
        if not name.endswith('/manifest.json'):
            continue
        m = json.loads(raw)
        key, rec = m['id'], m['record']
        page = f'versions/{key}/README.md'
        require(m['schema'] == 1 and re.fullmatch('[a-z0-9][a-z0-9.-]*', key)
                and name == f'versions/{key}/manifest.json', f'Invalid version ID: {name}')
        require(m['status'] in {'historical', 'withdrawn', 'recovery', 'candidate', 'released'}, key)
        require(rec.startswith(f"records/{date.fromisoformat(m['date'])}/") and rec not in records,
                f'Missing or duplicate record: {key}')
        require({name,rec} <= refs[page] and {name,page} <= refs[rec], f'Missing backlink: {key}')
        for idx in ('versions/README.md', 'records/README.md'):
            require({page,rec} <= refs[idx], f'Missing index entry for {key} in {idx}')
        c = m['client']
        require(re.fullmatch('[a-f0-9]{64}', c['sha256']) and c['bytes'] > 0 and
                c['sha256'] in files[page].decode(), f'Bad client fingerprint: {key}')
        for path, expected in m['artifacts'].items():
            require(path in refs[page] and digest(files[path]) == expected, f'Artifact mismatch: {key} {path}')
            require(path.startswith('patches/') or (m['status']=='withdrawn' and path.startswith('experiments/')),
                    f'Non-release file: {path}')
        for extra in m.get('supplemental_records', []):
            require(extra.startswith('records/') and extra in refs[page] and {page, name} <= refs[extra],
                    f'Missing supplemental record link: {extra}')
            require(extra in refs['records/README.md'], f'Unlisted supplemental record: {extra}')
        for guide in m.get('guides', []):
            require(guide.startswith('docs/') and guide in refs[page], f'Missing guide: {guide}')
        for tool in m.get('tools', []):
            require(tool == 'tools/pvf_inspect.py' and tool in files, f'Unexpected release tool: {tool}')
        versions[key] = m
        records.add(rec)
    require(versions, 'No manifests')
    for key,m in versions.items():
        seen = set()
        cur = key
        while cur is not None:
            require(cur in versions and cur not in seen, f'Broken version chain: {key}')
            seen.add(cur)
            cur = versions[cur]['parent']
        source = m['client'].get('restored_from')
        if source:
            require(versions[source]['client']['sha256']==m['client']['sha256'], f'Bad restore: {key}')
    print(f'OK: {len(versions)} versions, {len(records)} linked records, {len(refs)} Markdown files')
    return versions


def package(files, version, dest):
    key = version['id']
    require(version.get('tag') == key and version['status'] in {'recovery', 'candidate', 'released'},
            f'Not a release candidate: {key}')
    require(not git('status','--porcelain'), 'Commit the release before packaging')
    entries = {n:files[n] for n in version['artifacts']}
    require(all(n.startswith('patches/') and '..' not in PurePosixPath(n).parts for n in entries),
            'Only current patch files are allowed')
    entries[f'versions/{key}/manifest.json'] = files[f'versions/{key}/manifest.json']
    repo = 'https://github.com/pigseek1999/dnf110cn-raid-fixes/blob/' + git('rev-parse','HEAD').decode().strip() + '/'
    for name in version.get('tools', []):
        entries[name] = files[name]
    pages = [version['record'], f'versions/{key}/README.md', 'docs/server.md', 'docs/client.md',
             *version.get('guides', []), *version.get('supplemental_records', [])]
    for name in pages:
        def rewrite(match):
            url = match.group(1)
            if url.startswith('https://'):
                return match.group(0)
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name),url))
            if target in pages or target in entries:
                return match.group(0)
            return '](' + repo + target + ')'
        entries[name] = re.sub(r'\]\(([^)]+)\)', rewrite, files[name].decode()).encode()
    entries['README.md'] = (f'# {key} · {version["title"]}\n\n[版本与验证状态](versions/{key}/README.md) · '
        f'[对应记录]({version["record"]}) · [客户端](docs/client.md) · [服务端](docs/server.md)\n\n'
        '先核对基线，再选择对应补丁。恢复补丁与干净安装路径互斥，切勿批量应用全部补丁。\n').encode()
    if 'docs/pvf.md' in entries:
        entries['README.md'] += '\n[PVF 拆解手册](docs/pvf.md) · [版本辨认与联调](docs/handoff.md)\n'.encode()
    entries['SHA256SUMS'] = ''.join(f'{digest(data)}  {n}\n' for n,data in sorted(entries.items())).encode()
    dest.mkdir(parents=True, exist_ok=True)
    out = dest / (key + '.zip')
    with ZipFile(out,'x') as z:
        for path,data in sorted(entries.items()):
            z.writestr(ZipInfo(path),data,compress_type=ZIP_DEFLATED)
    with ZipFile(out) as z:
        require(z.testzip() is None and all(z.read(n)==b for n,b in entries.items()),'Archive mismatch')
    print(out, digest(out.read_bytes()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package', metavar='VERSION')
    parser.add_argument('--output', type=Path, default=ROOT/'dist')
    args = parser.parse_args()
    files = read_tree('HEAD' if args.package else '')
    versions = verify(files)
    if args.package:
        package(files,versions[args.package],args.output)
