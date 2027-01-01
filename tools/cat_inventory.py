"""Offline review of exported template_json records, one template per line.
Does not connect to storage. Writes a separate file only after full validation.
"""
import json
import sys
from pathlib import Path

OLD = "D42ECD9ABFFE9198A352DD3E9D817CACDAAD16E36267F31AAAEB76A7D75EB49C"
NEW = "ED37C05F0DE5EE476EA828BA13BA021F6F8FAB4F72CD6ADDA2F566462DDD1EA5"


def convert(raw, reference):
    saved = json.loads(raw)
    expected = json.loads(reference)
    if (expected.get('TemplateId') != 990009123 or expected.get('ResourceHash') != NEW
            or saved.get('ResourceHash') != OLD or raw.count(OLD) != 1
            or dict(saved, ResourceHash=NEW) != expected):
        raise ValueError('Unsupported stored template or unexpected reference')
    updated = raw.replace(OLD, NEW)
    if json.loads(updated) != expected:
        raise ValueError('Unexpected output')
    return updated


if __name__ == '__main__':
    source, current, target = map(Path, sys.argv[1:])
    reference = current.read_text(encoding='utf-8')
    rows = [convert(line, reference) for line in source.read_text(encoding='utf-8').splitlines()]
    with target.open('x', encoding='utf-8', newline='\n') as out:
        for row in rows:
            print(row, file=out)
    print(len(rows))
