from pathlib import Path
from urllib.parse import urlsplit
import sys,xml.etree.ElementTree as E
from html import escape
p=Path(__file__).resolve().parent
base=sys.argv[1].rstrip('/') if len(sys.argv)>1 else ''
u=urlsplit(base)
if u.scheme!='https' or not u.hostname or u.query or u.fragment: raise SystemExit('Uso: python configurar_dominio.py https://SEU-DOMINIO')
pages=[f.name for f in p.glob('*.html') if f.name!='404.html']
r=E.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for name in sorted(pages):
 url=base+'/'+name
 E.SubElement(E.SubElement(r,'url'),'loc').text=url
 f=p/name;s=f.read_text();import re
 s=re.sub(r'<link rel="canonical"[^>]*>','',s)
 s=s.replace('</head>', '<link rel="canonical" href="'+escape(url,quote=True)+'"/></head>',1);f.write_text(s)
E.ElementTree(r).write(p/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(p/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
