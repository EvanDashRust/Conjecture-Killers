"""Look up a few LTS declarations. Cache complete responses outside the research tree."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import urlencode

def query(terms):
    cache = Path(tempfile.gettempdir()) / 'erdos64-lemma-cache'
    cache.mkdir(exist_ok=True)
    path = cache / (hashlib.sha256(terms.encode()).hexdigest() + '.json')
    if not path.exists():
        url = 'https://wiki.lefttosolve.com/api/search?' + urlencode({'q':terms,'limit':12})
        data = subprocess.check_output(['curl.exe' if sys.platform=='win32' else 'curl','-fsSL','--max-time','12',url])
        json.loads(data)
        path.write_bytes(data)
    tokens = set(re.findall(r'[a-z0-9]+',terms.lower()))
    def rank(v):
        sig=v.get('signature') or ''
        return (v.get('name','').lower()==terms.lower(),v.get('status')=='proved',
                sum((2 if k in sig.split('→')[-1].lower() else 1) for k in tokens if k in sig.lower()))
    for v in sorted(json.loads(path.read_bytes())['hits'],key=rank,reverse=True)[:3]:
        print(v['name'],v['status'],v['file'],(v.get('signature') or '')[:250])

if __name__=='__main__':
    for terms in sys.argv[1:]:
        print(terms)
        query(terms)
