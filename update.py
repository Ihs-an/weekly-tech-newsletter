import json, urllib.request, xml.etree.ElementTree as ET, datetime as dt, pathlib, email.utils, re
import urllib.parse
from html import escape
ROOT=pathlib.Path(__file__).parent
now=dt.datetime.now(dt.timezone.utc)
feeds={'AI & research':'https://openai.com/news/rss.xml','Enterprise technology':'https://www.microsoft.com/en-us/microsoft-365/blog/feed/','Hardware':'https://www.tomshardware.com/feeds/all','Security':'https://www.cisa.gov/cybersecurity-advisories/all.xml'}
items=[]; errors=[]
for category,url in feeds.items():
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'WeeklyTechBrief/1.0'})
  with urllib.request.urlopen(req,timeout=25) as r: tree=ET.fromstring(r.read())
  for node in tree.findall('.//item'):
   title=node.findtext('title'); link=node.findtext('link'); date=node.findtext('pubDate')
   if not all((title,link,date)): continue
   try: published=email.utils.parsedate_to_datetime(date).astimezone(dt.timezone.utc)
   except Exception: continue
   if not now-dt.timedelta(days=7)<=published<=now: continue
   if not link.startswith('https://'): continue
   items.append(dict(category=category,title=title,url=link,date=published.isoformat(),source=urllib.parse.urlparse(link).netloc))
 except Exception as e: errors.append(category+': '+str(e))
if not items: raise SystemExit('No recent feed items; retaining previous edition. '+str(errors))
items.sort(key=lambda x:x['date'],reverse=True)
selected=[]
for category in feeds: selected.extend([x for x in items if x['category']==category][:5])
selected.sort(key=lambda x:x['date'],reverse=True)
from photos import attach
attach(selected)
path=ROOT/'edition.json'; old=json.loads(path.read_text()); archive=ROOT/'archive'; archive.mkdir(exist_ok=True)
if old.get('updated'): (archive/(old['updated'][:10]+'.json')).write_text(json.dumps(old,indent=2))
path.write_text(json.dumps(dict(updated=now.isoformat(),stories=selected,errors=errors),indent=2))
(ROOT/'archive.json').write_text(json.dumps(sorted([p.name for p in archive.glob('*.json')],reverse=True)))
