import json,re,zlib,struct,sys,html,os
sys.path.insert(0,'.')
from show import ing_list, resolve, slugs, fmt_amt
B="https://www.hellofresh.de/recipes/"
CHIP_RE = re.compile(r'(\d+(?:,\d+)?\s*(?:Min\.|Sek\.)(?:\s*\d+\s*Sek\.)?)\s*/\s*(?:(\d+\s*°\s*C|Varoma)\s*/\s*)?(?:(Linkslauf)\s*/\s*)?(Stufe\s*\d+(?:,\d+)?|Sanftrührstufe|Teigstufe)')
def parse_chip(inner):
    m=CHIP_RE.fullmatch(inner.strip())
    if not m: raise ValueError("chip? "+inner)
    t,temp,rev,sp=m.groups()
    secs=0
    for n,u in re.findall(r'(\d+(?:,\d+)?)\s*(Min\.|Sek\.)',t):
        secs+=int(float(n.replace(',','.'))*(60 if u=='Min.' else 1))
    d={}
    if rev: d['direction']='CCW'
    sp=sp.replace('Stufe','').strip().replace(',','.')
    if sp.startswith(('Sanft','Teig')): raise ValueError("speed "+sp)
    d['speed']=sp; d['time']=secs
    if temp:
        if temp=='Varoma': d['temperature']={'value':'varoma'}
        else: d['temperature']={'value':re.sub(r'\D','',temp),'unit':'C'}
    text=re.sub(r'\s*°\s*C','°C',inner.strip()); text=re.sub(r'\s*/\s*','/',text)
    return text,d
def build_step(raw):
    raw=re.sub(r'(?<!\{)'+CHIP_RE.pattern, lambda m:'{'+m.group(0)+'}', raw) if '{' not in raw else raw
    out='';ann=[];i=0
    for m in re.finditer(r'\{([^}]*)\}',raw):
        out+=raw[i:m.start()]
        text,d=parse_chip(m.group(1))
        ann.append({"type":"TTS","data":d,"position":{"offset":len(out),"length":len(text)}})
        out+=text; i=m.end()
    out+=raw[i:]
    s={"type":"STEP","text":out.strip()}
    if ann: s["annotations"]=ann
    return s
def clean_html(t):
    t=re.sub(r'</p>\s*<p[^>]*>',' ',t); t=re.sub(r'<[^>]+>','',t); t=html.unescape(t)
    t=t.replace('﻿','').replace('​','')
    return re.sub(r'\s+',' ',t).strip()
UNITS={'Esslöffel':'EL','Teelöffel':'TL'}
FIX=[('vorw. festk.','vorwiegend festkochende'),('ital. Art','italienischer Art'),('Gewürzmischung','Gewürzmischung')]
def ingredients(rec):
    out=[]
    for s,sh in ing_list(rec):
        for a,b in UNITS.items(): s=re.sub(r'\b'+a+r'\b',b,s)
        for a,b in FIX: s=s.replace(a,b)
        s=s.replace('*','')
        out.append(s)
    return out
def secs(iso):
    m=re.fullmatch(r'PT(?:(\d+)H)?(?:(\d+)M)?',iso or '')
    return (int(m.group(1) or 0)*3600+int(m.group(2) or 0)*60) if m else 0
def auto_steps(rec):
    steps=[]
    for s in rec['steps']:
        t=clean_html(resolve(s['instructionsMarkdown']))
        t=re.sub(r'\s*Guten Appetit!?\s*$','',t).strip()
        t=t.replace('1.5 TL','1,5 TL').replace('1.200 g','1200 g').replace('Reverse','Linkslauf').replace(' [und im Varoma-Behälter]','').replace('Varoma, aufsetzen','Varoma aufsetzen')
        if t: steps.append(t)
    return steps
def make(nr, steps=None, name=None, time=None, ing_drop=(), ing_add=(), ing_replace=None, note="", ing=None, outside=()):
    rec=json.load(open(f'pages/{slugs[str(nr)]}.json'))
    il=ing if ing is not None else [x for x in ingredients(rec) if not any(d in x for d in ing_drop)]
    if ing_replace:
        il=[ing_replace.get(x,x) for x in il]
    il=il+list(ing_add)
    st=steps if steps is not None else auto_steps(rec)
    st=[('Außerhalb des Thermomix: '+x if (i+1) in outside else x) for i,x in enumerate(st)]
    tm=time if time else (secs(rec['totalTime']) or 2400)
    link=B+slugs[str(nr)]
    hints="Aus HelloFresh übernommen. Thermomix-Einstellungen sind noch nicht ausprobiert. "+(note+" " if note else "")+link
    return {"name":name or rec['name'],"nr":nr,"payload":{"totalTime":tm,"prepTime":0,"yield":{"value":2,"unitText":"portion"},"hints":hints,"tools":["TM7"],"ingredients":[{"type":"INGREDIENT","text":x} for x in il],"instructions":[build_step(x) for x in st]}}
def png(data:bytes):
    data=struct.pack('>I',len(data))+data
    npx=(len(data)+2)//3; W=min(npx,1024); H=(npx+W-1)//W
    buf=data+b'\0'*(W*H*3-len(data))
    raw=b''.join(b'\0'+buf[y*W*3:(y+1)*W*3] for y in range(H))
    def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b'')
def emit(recipes, label, serve='serve'):
    os.makedirs(serve,exist_ok=True)
    js=json.dumps(recipes,ensure_ascii=False).encode('utf-8')
    open(f'{serve}/{label}.png','wb').write(png(js))
    open(f'{serve}/{label}.json','wb').write(js)
    for r in recipes:
        print(f"--- {r['nr']} {r['name']} ({r['payload']['totalTime']//60} Min.)")
        for x in r['payload']['ingredients']: print("   *",x['text'])
        for k,s in enumerate(r['payload']['instructions'],1):
            print(f"   {k}. {s['text']}  [{len(s.get('annotations',[]))} chip]")
