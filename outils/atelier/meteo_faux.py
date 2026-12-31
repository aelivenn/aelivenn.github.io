import json,math,time,subprocess,random
H={'access-control-allow-origin':'*'}
def pose(c,panne=()):
    now=int(time.time());j0=now-now%86400-3600
    def fc(r):
        u=r.request.url
        from urllib.parse import urlparse,parse_qs
        q={k:v[0] for k,v in parse_qs(urlparse(u).query).items()}
        if 'daily' in q and 'ensemble' not in u:
            t=[j0+86400*i for i in range(15)];d={'time':t,'weather_code':[95,63,80,3,2,0,1,61,3,45,71,80,2,3,61],'temperature_2m_max':[11,11,12,10,9,8,10,12,13,12,11,12,12,11,10],'temperature_2m_min':[8,9,10,7,6,3,2,5,8,9,8,9,8,9,7],'precipitation_sum':[12,22,9,3,0,0,0,5,1,0,3,6,1,2,8],'precipitation_probability_max':[100,90,90,55,20,5,5,60,40,30,55,60,45,50,65],'wind_speed_10m_max':[45,60,70,45,30,12,10,20,20,18,20,20,20,18,22],'wind_gusts_10m_max':[75,120,95,62,40,20,18,30,35,30,30,30,30,30,40],'wind_direction_10m_dominant':[270,225,230,315,0,20,60,225,225,270,200,210,220,240,260],'sunrise':t,'sunset':t}
            return r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps({'daily':d}))
        if 'ensemble' in u:
            random.seed(2);t=[j0+86400*i for i in range(15)];d={'time':t};b=[11,11,12,10,9,8,10,12,13,12,11,12,12,11,10];pr=[1,1,.95,.6,.1,.02,.05,.55,.4,.4,.5,.55,.45,.5,.6]
            for m in range(51):
                s='' if m==0 else f'_member{m:02d}';d['temperature_2m_max'+s]=[round(b[i]+random.gauss(0,.4+i*.27),1) for i in range(15)];d['precipitation_sum'+s]=[round(random.uniform(1,9),1) if random.random()<pr[i] else 0 for i in range(15)]
            return r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps({'daily':d}))
        if 'marine' in u:
            t=[j0+3600*i for i in range(72)];return r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps({'hourly':{'time':t,'wave_height':[3.1+1.8*math.sin(i/9) for i in range(72)],'wave_period':[13]*72,'sea_surface_temperature':[13.6]*72,'sea_level_height_msl':[1.5*math.cos(i/12.42*2*math.pi) for i in range(72)]}}))
        m=q.get('models','')
        if m in panne:return r.fulfill(status=400,headers=H,body='{"error":true}')
        k={'meteofrance_seamless':0,'ecmwf_ifs':1,'ecmwf_ifs025':1,'icon_seamless':2,'gfs_seamless':3}.get(m,0);random.seed(k);n=120;t=[j0+3600*i for i in range(n)];h=lambda i:(i+0)%24
        cl=[max(0,min(100,round(95-70*(1 if 34<i<60 else 0)-random.random()*25*(1+k*.4)))) for i in range(n)];d={'time':t,'temperature_2m':[round(9+3*math.sin((h(i)-9)/24*6.28)+k*.6+random.random(),1) for i in range(n)],'relative_humidity_2m':[80]*n,'precipitation':[round(max(0,random.random()*2-.4*k),1) if i<34 else 0 for i in range(n)],'cloud_cover':cl,'cloud_cover_low':[c//2 for c in cl],'cloud_cover_mid':[c//3 for c in cl],'cloud_cover_high':cl,'weather_code':[(63 if i%5 else 80) if i<34 else (2 if c>30 else 0) for i,c in enumerate(cl)],'wind_speed_10m':[30 if i<34 else 9 for i in range(n)],'wind_gusts_10m':[round(70+random.random()*30) if i<34 else 20 for i in range(n)],'is_day':[1 if 8<=h(i)<18 else 0 for i in range(n)]}
        if k==0:
            for x in d: 
                if x!='time':d[x]=[v if i<96 else None for i,v in enumerate(d[x])]
        r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps({'hourly':d}))
    for h in('api','ensemble-api','marine-api'):c.route(f'**://{h}.open-meteo.com/**',fc)
    def tm(r):
        i=time.strftime('%Y%m%d%H',time.gmtime(now-now%21600));r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps({'init':i,'dataseries':[{'timepoint':3*(x+1),'seeing':4+x%3,'transparency':3+x%2,'lifted_index':6} for x in range(24)]}))
    c.route('**://www.7timer.info/**',tm)
    def lp(r):
        f='astronomy/'+r.request.url.split('/astronomy/')[1].split('?')[0]
        try:b=subprocess.run(['git','-C','/tmp/lp','show','HEAD:'+f],capture_output=True,timeout=60);assert b.returncode==0;r.fulfill(status=200,headers=H,content_type='image/png' if f.endswith('png') else 'application/gzip',body=b.stdout)
        except Exception:r.fulfill(status=404,headers=H,body='')
    c.route('**://djlorenz.github.io/**',lp)
