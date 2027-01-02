#!/usr/bin/env python3
"""Check all local links, anchors, image alt text, and build references."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
REFERENCE_URLS={
 'https://www.atac.roma.it/media/news-e-iniziative/2025/01/16/atac-ottaviano-presentata-la-nuova-stazione-completamente-rinnovata',
 'https://www.comune.roma.it/web/it/notizia/via-ottaviano-restituita-ai-cittadini.page',
 'https://www.comune.roma.it/web/it/notizia/ecco-la-nuova-piazza-pia-dicembre-2024.page',
 'https://turismoroma.it/it/luoghi/il-passetto-di-borgo',
 'https://www.metmuseum.org/art/collection/search/410335',
 'https://www.metmuseum.org/art/collection/search/341738',
}
root=(Path(__file__).resolve().parents[1]/'docs').resolve()
class Parser(HTMLParser):
    def __init__(self): super().__init__();self.links=[];self.ids=set();self.images=[];self.h1=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs: self.ids.add(attrs['id'])
        if tag=='h1': self.h1+=1
        if tag=='a': self.links.append(attrs.get('href',''))
        if tag=='img': self.images.append((attrs['src'],attrs.get('alt')))
        if tag=='link': self.links.append(attrs.get('href',''))
pages={}
for p in root.rglob('*.html'):
    x=Parser(); x.feed(p.read_text()); pages[p]=x
    assert x.h1==1,(p,'h1')
    assert all(a for _,a in x.images),(p,'alt')
for p,x in pages.items():
    for raw in x.links+[n for n,_ in x.images]:
        if raw in REFERENCE_URLS and raw in x.links: continue
        u=urlparse(raw); assert not u.scheme and not u.netloc,raw
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target.is_relative_to(root) and target.is_file(),(p,raw,target)
        if u.fragment: assert target in pages and u.fragment in pages[target].ids,(p,raw)
    print(p.relative_to(root),'PASS')
print('OK')
