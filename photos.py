"""Download only manually approved, openly licensed contextual photos.
Future headlines are matched to explicit subject rules; no arbitrary stock images.
"""
import hashlib, urllib.request, urllib.parse, pathlib, io
from PIL import Image
ROOT=pathlib.Path(__file__).parent
CATALOG=[(r'\b(amazon|aws|trainium)\b','Amazon_Spheres.jpg','Buiobuione','Amazon headquarters, 2019'),(r'\b(quantum|post-quantum)\b','IBM_Quantum_Computer_Demo.jpg','Dev Jadiya','IBM quantum computer exhibit, 2024')]
def attach(stories):
 import re
 for s in stories:
  for pattern,name,author,caption in CATALOG:
   if not re.search(pattern,s['title'],re.I): continue
   h=hashlib.md5(name.encode()).hexdigest(); url=f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(name)}'
   page='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(name)
   dest=ROOT/'images'/(h+'.webp')
   try:
    if not dest.exists():
     with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'WeeklyTechBrief/1.0 (editorial photo downloader)'}),timeout=30) as r: raw=r.read(20_000_001)
     if len(raw)>20_000_000: raise ValueError('Image too large')
     with Image.open(io.BytesIO(raw)) as im:
      im.thumbnail((640,640)); dest.parent.mkdir(exist_ok=True); im.convert('RGB').save(dest,'WEBP',quality=85)
    s['photo']={'src':str(dest.relative_to(ROOT)), 'caption':caption,'author':author,'page':page,'license':'https://creativecommons.org/licenses/by-sa/4.0/','remote':url}
   except Exception as e:
    print('Photo unavailable:',name,e)
    s['photo']={'src':url,'caption':caption,'author':author,'page':page,'license':'https://creativecommons.org/licenses/by-sa/4.0/'}
   break
