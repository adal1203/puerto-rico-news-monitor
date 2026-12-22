import concurrent.futures, datetime as dt, email.utils, json, pathlib, urllib.parse, urllib.request, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).parent
SOURCES={'Telemundo Puerto Rico':'telemundopr.com','WAPA / NotiCentro':'wapa.tv','TeleOnce / Las Noticias':'teleonce.com','El Nuevo Día':'elnuevodia.com','Primera Hora':'primerahora.com','El Vocero':'elvocero.com','Metro Puerto Rico':'metro.pr','NotiCel':'noticel.com','NotiUno 630':'notiuno.com','WKAQ 580':'wkaq580.com','Radio Isla 1320':'radioisla.tv','CyberNews':'cybernewspr.com','Policía de Puerto Rico':'policia.pr.gov','Manejo de Emergencias':'manejodeemergencias.pr.gov','Servicio Nacional de Meteorología':'weather.gov/sju','LUMA Energy':'lumapr.com','AAA':'acueductospr.com','Red Sísmica de Puerto Rico':'redsismica.uprm.edu','La Fortaleza':'fortaleza.pr.gov'}
def collect(pair):
    name,domain=pair
    url='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':f'site:{domain} when:7d','hl':'es-419','gl':'PR','ceid':'PR:es-419'})
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'PuertoRicoNewsMonitor/1.0'}),timeout=25) as r: root=ET.fromstring(r.read())
        posts=[]
        for item in root.findall('./channel/item'):
            title=item.findtext('title',''); link=item.findtext('link',''); date=item.findtext('pubDate','')
            if not title or not link or not date: continue
            try: published=email.utils.parsedate_to_datetime(date).isoformat()
            except (ValueError,TypeError): continue
            posts.append(dict(title=title,url=link,published=published,source=name,platform='Website'))
        return posts,dict(source=name,platform='Website',status='active' if posts else 'Sin resultados',method='Google News RSS')
    except Exception as e: return [],dict(source=name,platform='Website',status='Error de conexión',detail=str(e))
def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: results=list(pool.map(collect,SOURCES.items()))
    old=json.loads((ROOT/'feed.json').read_text()); now=dt.datetime.now(dt.timezone.utc); posts={p['url']:p for p in old.get('posts',[]) if dt.datetime.fromisoformat(p['published'])>now-dt.timedelta(days=7)}
    for batch,_ in results:
        for p in batch: posts[p['url']]=p
    connections=[c for _,c in results]; success=any(c['status'] in ('active','Sin resultados') for c in connections)
    data=dict(updated=now.isoformat() if success else old.get('updated'),attempted=now.isoformat(),posts=sorted(posts.values(),key=lambda p:p['published'],reverse=True),connections=connections)
    (ROOT/'feed.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
    print(len(posts),'posts;',sum(c['status']=='active' for c in connections),'active sources')
if __name__=='__main__': main()
