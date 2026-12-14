"""Validate the public artifact and source before every Pages deployment."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
from content import COPY, LANGUAGES, RTL_LANGUAGES, APP_ADS, STORE_URL

ROOT = Path(__file__).resolve().parent
DIST = ROOT/'dist'
ALLOWED = {'.html','.css','.js','.svg','.webp','.png','.ttf','.woff2','.txt','.xml'}
issues = []
patterns = [r'-----BEGIN [A-Z ]*PRIVATE KEY-----', r'gh[pousr]_[A-Za-z0-9]{30,}', r'github_pat_[A-Za-z0-9_]{40,}', r'sk-[A-Za-z0-9_-]{30,}', r'AKIA[A-Z0-9]{16}', r'AIza[A-Za-z0-9_-]{30,}']
# The language menu shared by every Sunimori site: order, native names, short codes; English first and default.
SPEC = [('en','English','EN'),('zh-Hans','简体中文','简中'),('zh-Hant','繁體中文','繁中'),('ja','日本語','JA'),('ko','한국어','KO'),
        ('es','Español','ES'),('fr','Français','FR'),('de','Deutsch','DE'),('pt-BR','Português (Brasil)','PT'),('it','Italiano','IT'),
        ('ru','Русский','RU'),('ar','العربية','AR')]
assert LANGUAGES == SPEC, 'LANGUAGES must follow the shared 12-language menu'
assert RTL_LANGUAGES == {'ar'}, 'Arabic, and only Arabic, is right to left'
assert all(len(values)==12 and all(v.strip() for v in values) for values in COPY.values())

class Page(HTMLParser):
    def __init__(self,path):
        super().__init__(); self.path=path; self.refs=[]; self.ids=set(); self.langs=[]; self.h1=0; self.store=0; self.html={}; self.panel={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'): self.ids.add(a['id'])
        if tag=='h1': self.h1+=1
        if tag=='html': self.html=a
        if a.get('id')=='languages': self.panel=a
        if a.get('data-lang'): self.langs.append((a['data-lang'],a.get('lang'),a.get('data-short'),a.get('data-dir')))
        if a.get('data-t') and a['data-t'] not in COPY: issues.append(f'{self.path}: missing translation')
        if tag=='img' and ('alt' not in a or not a.get('width') or not a.get('height')): issues.append(f'{self.path}: image needs alt/dimensions')
        if tag=='a' and a.get('target')=='_blank' and 'noopener' not in a.get('rel',''): issues.append(f'{self.path}: unsafe external link')
        for attr in ['href','src']:
            if a.get(attr): self.refs.append((tag,a[attr]))
        if tag=='script' and not a.get('src'): issues.append(f'{self.path}: inline script')
        if tag=='a' and 'apps.apple.com' in a.get('href',''):
            self.store+=1
            if a['href']!=STORE_URL: issues.append(f'{self.path}: store link is not the App Store page')

pages={}
for file in DIST.rglob('*'):
    if not file.is_file(): continue
    if file.name not in ['CNAME','.nojekyll'] and file.suffix not in ALLOWED: issues.append(f'Unexpected public file: {file}')
    if file.is_symlink(): issues.append(f'Symlink in public artifact: {file}')
    if file.suffix=='.html':
        p=Page(file);p.feed(file.read_text(encoding='utf-8'));pages[file]=p
        if p.h1!=1: issues.append(f'{file}: expected one h1')
        if p.langs!=[(c,c,s,'rtl' if c=='ar' else None) for c,_,s in SPEC]: issues.append(f'{file}: language menu must list the 12 languages in order, Arabic right to left')
        if p.html.get('lang')!='en': issues.append(f'{file}: pages must be rendered in English')
        if p.panel.get('dir')!='ltr': issues.append(f'{file}: the language panel must be dir="ltr"')
for file,p in pages.items():
    for tag,ref in p.refs:
        url=urlsplit(ref)
        if url.scheme or url.netloc: continue
        target=DIST/unquote(url.path.lstrip('/')) if url.path.startswith('/') else file.parent/unquote(url.path)
        if not url.path: target=file
        if target.is_dir(): target=target/'index.html'
        if not target.exists(): issues.append(f'{file}: missing {ref}')
        if url.fragment and target in pages and url.fragment not in pages[target].ids: issues.append(f'{file}: missing anchor {ref}')
for file in ROOT.rglob('*'):
    if not file.is_file() or '.git' in file.parts or '__pycache__' in file.parts or 'qa' in file.parts: continue
    if file.suffix not in ['.py','.md','.yml','.js','.css','.html','.json','.txt','.svg','.xml']: continue
    text=file.read_text(encoding='utf-8')
    if any(re.search(p,text) for p in patterns): issues.append(f'Credential pattern found: {file}')
# Released 2026-09-26: the home page (hero and release section) and the support FAQ link the store.
for route, count in [('index.html', 2), ('support/index.html', 1)]:
    if pages[DIST/route].store!=count: issues.append(f'{route}: expected {count} App Store link(s)')
# English unless the visitor asks: ?lang= or an earlier choice, never the browser's language.
if re.search(r'navigator\.languages?', (DIST/'app.js').read_text(encoding='utf-8')): issues.append('app.js must not pick the language from the browser')
assert (DIST/'CNAME').read_text().strip()=='playkintsugi.com'
assert (DIST/'app-ads.txt').read_text()==APP_ADS, 'app-ads.txt must match the AdMob publisher line'
assert not issues, '\n'.join(issues)
print(f'Passed: {len(pages)} pages, {len(LANGUAGES)} complete languages (Arabic right to left), local links, assets, App Store links and public-file scan.')
