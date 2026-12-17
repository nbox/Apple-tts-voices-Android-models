#!/usr/bin/env python3
"""Upload the staged model ZIPs to an existing GitHub Release.

Requires GH_TOKEN (a token with Contents: write) or GITHUB_TOKEN. The script
checks each local file against manifest size and SHA-256 before uploading.
"""
from __future__ import annotations
import hashlib, json, os, subprocess, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'manifest.json'
STAGING=ROOT/'release-assets'

def sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def main() -> int:
    token=os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not token:
        raise SystemExit('Set GH_TOKEN or GITHUB_TOKEN with Contents: write')
    m=json.loads(MANIFEST.read_text())
    repo='nbox/Apple-tts-voices-Android-models'
    tag=m.get('release_tag','technical-prerelease-0.1')
    rows=m['packages']+m['shared_packages']
    files=[]
    for row in rows:
        name=Path(row['archive_url'].split('/')[-1])
        p=STAGING/name
        if not p.is_file(): raise SystemExit(f'missing asset: {p}')
        if p.stat().st_size != row['archive_bytes']: raise SystemExit(f'size mismatch: {name}')
        if sha(p) != row['archive_sha256']: raise SystemExit(f'SHA-256 mismatch: {name}')
        files.append(p)
    env={**os.environ,'GH_TOKEN':token}
    subprocess.run(['gh','release','view',tag,'--repo',repo],env=env,check=True)
    for p in files:
        print(f'uploading {p.name} ({p.stat().st_size} bytes)')
        subprocess.run(['gh','release','upload',tag,str(p),'--repo',repo,'--clobber'],env=env,check=True)
    print(f'uploaded {len(files)} assets to {repo}@{tag}')
    return 0
if __name__=='__main__': raise SystemExit(main())
