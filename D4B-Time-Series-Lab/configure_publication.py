#!/usr/bin/env python3
"""One-time repository publisher configuration. Does not contact GitHub."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import quote, urlsplit

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('repository',help='GitHub owner/repository, e.g. myname/forecast-lab')
parser.add_argument('--branch',default='main')
parser.add_argument('--subdir',default='',help='Notebook folder within the repository, e.g. D4B-Time-Series-Lab')
group=parser.add_mutually_exclusive_group()
group.add_argument('--release-tag',help='Existing authorised GitHub Release tag containing checkpoint.pth')
group.add_argument('--checkpoint-url',help='Authorised public HTTPS URL serving the exact checkpoint')
group.add_argument('--zenodo-doi',help='Version-specific Zenodo DOI, e.g. 10.5281/zenodo.123456 (reserve before publication)')
a=parser.parse_args()
if a.zenodo_doi and not re.fullmatch(r'10\.5281/zenodo\.[0-9]+',a.zenodo_doi): parser.error('Enter the version-specific Zenodo DOI, without https://doi.org/.')
if a.subdir and not all(re.fullmatch(r'[A-Za-z0-9_.-]+',p) and p not in ('.','..') for p in a.subdir.split('/')): parser.error('Use a relative repository subdirectory, without leading/trailing slashes.')
if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',a.repository): parser.error('Use owner/repository (not a URL).')
if a.checkpoint_url and (urlsplit(a.checkpoint_url).scheme!='https' or not urlsplit(a.checkpoint_url).netloc): parser.error('Checkpoint URL must be HTTPS.')
url=a.checkpoint_url or (f'https://github.com/{a.repository}/releases/download/{quote(a.release_tag,safe="")}/checkpoint.pth' if a.release_tag else '')
if a.zenodo_doi:
    record_id=a.zenodo_doi.rsplit('.',1)[1]
    url=f'https://zenodo.org/records/{record_id}/files/checkpoint.pth?download=1'
folder=Path(__file__).resolve().parent
path=folder/'D4B_Linkoping_Teaching_Lab_v3_4.ipynb'
nb=json.loads(path.read_text(encoding='utf-8')); changed=0
for c in nb['cells']:
    if c['cell_type']!='code': continue
    source=''.join(c['source']) if isinstance(c['source'],list) else c['source']
    if '# PUBLIC_CHECKPOINT_URL' in source:
        source,n=re.subn(r'^CHECKPOINT_URL = .*?  # PUBLIC_CHECKPOINT_URL$',lambda m: f'CHECKPOINT_URL = {url!r}  # PUBLIC_CHECKPOINT_URL',source,flags=re.M)
        changed+=n; c['source']=source.splitlines(keepends=True)
if changed!=1: raise RuntimeError(f'Expected exactly one checkpoint configuration line; found {changed}.')
if a.zenodo_doi:
    for c in nb['cells']:
        if c['cell_type']=='markdown':
            s=''.join(c['source'])
            if '<!-- LAB_DOI -->' in s:
                s=re.sub(r'<!-- LAB_DOI -->.*?<!-- END_LAB_DOI -->',f'<!-- LAB_DOI -->\n**Archived version:** [https://doi.org/{a.zenodo_doi}](https://doi.org/{a.zenodo_doi})\n<!-- END_LAB_DOI -->',s,flags=re.S)
                c['source']=s.splitlines(keepends=True)
path.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
notebook_path='/'.join(filter(None,[a.subdir,path.name]))
colab=f'https://colab.research.google.com/github/{a.repository}/blob/{quote(a.branch,safe="/")}/{quote(notebook_path,safe="/")}'
readme=folder/'README.md'; text=readme.read_text(encoding='utf-8')
block=f'<!-- COLAB_LINK_START -->\n[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab})\n<!-- COLAB_LINK_END -->'
text,n=re.subn(r'<!-- COLAB_LINK_START -->.*?<!-- COLAB_LINK_END -->',lambda m:block,text,flags=re.S)
if n!=1: raise RuntimeError('README Colab marker not found exactly once.')
if a.zenodo_doi:
    text=re.sub(r'<!-- LAB_DOI -->.*?<!-- END_LAB_DOI -->',f'<!-- LAB_DOI -->\n[![DOI](https://zenodo.org/badge/DOI/{a.zenodo_doi}.svg)](https://doi.org/{a.zenodo_doi})\n<!-- END_LAB_DOI -->',text,flags=re.S)
readme.write_text(text,encoding='utf-8')
print('Colab:',colab)
print('Checkpoint:',url or 'No public checkpoint configured; Timer skipped unless local file exists.')
print('Configuration written locally. Commit and push, then test in a fresh Colab runtime.')
