import re,json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'.')
from cands import C,B
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15"
def fetch(slug):
    p=f"pages/{slug}.json"
    if os.path.exists(p): return json.load(open(p))
    r=subprocess.run(["curl","-sS","-L","-m","40","-A",UA,B+slug],capture_output=True)
    h=r.stdout.decode('utf-8','replace')
    m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S)
    if not m: return None
    rec=json.loads(m.group(1))['props']['pageProps']['ssrPayload']['recipe']
    json.dump(rec,open(p,'w'),ensure_ascii=False)
    return rec
os.makedirs("pages",exist_ok=True)
def kcal(rec):
    for n in rec.get('nutrition',[]):
        if n['name'].startswith('Energie (kcal)'): return n['amount']
    return None
jobs=[(nr,s) for nr,(n,k,ss) in C.items() for s in ss]
with ThreadPoolExecutor(8) as ex:
    res=list(ex.map(lambda j: fetch(j[1]),jobs))
out={}
for (nr,s),rec in zip(jobs,res):
    n,k,_=C[nr]
    if not rec: print(nr,s,"FAIL"); continue
    kc=kcal(rec); mark="  <== MATCH" if k and kc and abs(kc-k)<=2 else ""
    print(nr,n[:28],"| card",k,"| page",kc,rec['totalTime'],rec['headline'][:40] if rec.get('headline') else '',"|",s[-24:],mark)
