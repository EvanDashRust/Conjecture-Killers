"""Restore the reviewed checkpoint and overlay the later research files.

Run from this script's directory after cloning or downloading the research folder.
Only the specified output directory is written; it must be new or empty.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    dest = args.destination.resolve()
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        parser.error('Choose a new or empty output directory.')
    src = Path(__file__).resolve().parent
    specs = json.loads((src/'CHECKSUMS.json').read_text(encoding='utf8'))
    with TemporaryDirectory() as tmp:
        paths = []
        for spec in specs:
            out = Path(tmp)/spec['path']
            full = hashlib.sha256()
            with out.open('xb') as combined:
                for part in spec['parts']:
                    data = (src/'archives'/part['path']).read_bytes()
                    if len(data) != part['bytes'] or hashlib.sha256(data).hexdigest() != part['sha256']:
                        raise ValueError('Part verification failed: '+part['path'])
                    combined.write(data)
                    full.update(data)
            if out.stat().st_size != spec['bytes'] or full.hexdigest() != spec['sha256']:
                raise ValueError('Archive verification failed: '+spec['path'])
            with ZipFile(out) as z:
                for info in z.infolist():
                    p = PurePosixPath(info.filename)
                    if p.is_absolute() or '..' in p.parts or ':' in info.filename or '\\\\' in info.filename:
                        raise ValueError('Unsafe archive path: '+info.filename)
                bad = z.testzip()
                if bad: raise ValueError('Archive CRC failed: '+bad)
            paths.append(out)
        dest.mkdir(exist_ok=True,parents=True)
        for out in paths:
            with ZipFile(out) as z:
                z.extractall(dest)
    print('Verified and restored',dest)


if __name__ == '__main__':
    main()

