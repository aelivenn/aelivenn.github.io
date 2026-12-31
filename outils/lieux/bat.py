import json,urllib.request as u,urllib.parse as q,time,io,requests
from PIL import Image,ImageDraw
def g(**k):time.sleep(1.2);return json.load(u.urlopen('https://api.inaturalist.org/v1/observations?'+q.urlencode(k),timeout=60))['results']
P=[]
for t in (40695,40645,57534,40281,40364,40583):
    for o in g(taxon_id=t,photo_license='cc-by,cc-by-nc,cc0,cc-by-sa,cc-by-nc-sa',order_by='votes',per_page=14):
        if any(a.get('controlled_value_id')==19 for a in o.get('annotations')or[]):continue
        p=o['photos'][0]
        if p.get('license_code'):P.append([p['id'],p['url'].rsplit('.',1)[-1].split('?')[0],p['attribution'],p['license_code'],o['id'],t])
o=Image.new('RGB',(1600,1500));d=ImageDraw.Draw(o)
for k,p in enumerate(P[:80]):
    try:a=Image.open(io.BytesIO(requests.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/small.{p[1]}').content)).convert('RGB');a.thumbnail((158,148));o.paste(a,(k%10*160,k//10*150));d.text((k%10*160+3,k//10*150+3),str(k),fill='red')
    except Exception as e:print(e)
o.save('lieu/bat.jpg');json.dump(P,open('lieu/bat.json','w'))
