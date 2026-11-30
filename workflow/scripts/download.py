"""Fetch only public GEO files, with atomic writes and observed SHA-256 provenance."""
import argparse
import hashlib
import json
import os
import shutil
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE131nnn/GSE131907/suppl/'
FILES = ['GSE131907_Lung_Cancer_raw_UMI_matrix.rds.gz',
         'GSE131907_Lung_Cancer_cell_annotation.txt.gz',
         'GSE131907_Lung_Cancer_Feature_Summary.xlsx']

def main():
    p = argparse.ArgumentParser(); p.add_argument('--out', required=True)
    p.add_argument('--cache', default='', nargs='?', const='')
    args = p.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    cached = {}
    if args.cache:
        cached = {r['file']: r for r in json.loads((Path(args.cache)/'download_manifest.json').read_text())}
    records = []
    for name in FILES:
        dest = out / name
        if not dest.exists() and name in cached:
            old = Path(args.cache)/name
            record = cached[name]
            with old.open('rb') as stream:
                digest = hashlib.file_digest(stream, 'sha256').hexdigest()
            if old.stat().st_size != record['bytes'] or digest != record['sha256'] or record['url'] != BASE+name:
                raise ValueError(f'Cached source validation failed: {name}')
            shutil.copyfile(old, str(dest)+'.part')
            os.replace(str(dest)+'.part', dest)
        if not dest.exists():
            for attempt in range(4):
                try:
                    with urllib.request.urlopen(BASE + name, timeout=120) as src, open(str(dest)+'.part', 'wb') as dst:
                        while block := src.read(1024*1024): dst.write(block)
                    os.replace(str(dest)+'.part', dest)
                    break
                except Exception:
                    if attempt == 3: raise
                    time.sleep(2**attempt)
        h = hashlib.sha256()
        with dest.open('rb') as f:
            while block := f.read(8*1024*1024): h.update(block)
        records.append(dict(file=name, url=BASE+name, bytes=dest.stat().st_size,
                            sha256=h.hexdigest(), retrieved_utc=datetime.now(timezone.utc).isoformat(),
                            checksum_status='Computed after retrieval; no independent publisher SHA-256 supplied'))
        print(json.dumps(records[-1]), flush=True)
    (out/'download_manifest.json').write_text(json.dumps(records, indent=2))

if __name__ == '__main__': main()
