import json,re,sys
slugs=json.load(open('chosen.json'))
PL={"Karotte":"Karotten","Zwiebel":"Zwiebeln","Knoblauchzehe":"Knoblauchzehen","Frühlingszwiebel":"Frühlingszwiebeln","Limette":"Limetten","Tomate":"Tomaten","Kartoffel":"Kartoffeln","Avocado":"Avocados","Schalotte":"Schalotten","Radieschen":"Radieschen","Zucchini":"Zucchini","Paprika":"Paprika","Chilischote":"Chilischoten","Birne":"Birnen","Apfel":"Äpfel","Banane":"Bananen","Zitrone":"Zitronen","Brötchen":"Brötchen"}
def fmt_amt(a):
    if a is None: return ""
    return str(int(a)) if float(a).is_integer() else str(a).replace('.',',')
def ing_list(rec,n=2):
    y=[y for y in rec['yields'] if y['yields']==n][0]
    byid={i['id']:i for i in rec['ingredients']}
    out=[]
    for it in y['ingredients']:
        ing=byid.get(it['id'])
        if not ing: continue
        name=ing['name']; a=it.get('amount'); u=it.get('unit') or ''
        shipped=ing.get('shipped',True)
        if u=='Stück' or u=='':
            if a and a>1 and name in PL: name=PL[name]
            s=f"{fmt_amt(a)} {name}".strip() if a else name
        else:
            s=f"{fmt_amt(a)} {u} {name}".strip() if a else name
        out.append((s,shipped))
    return out
def resolve(t):
    t=re.sub(r'\s*\[[^\]|]*\|[^\]]*\]','',t)
    t=t.replace('\\*','').replace('*','')
    return re.sub(r'[ \t]{2,}',' ',t).strip()
def show(nr):
    rec=json.load(open(f'pages/{slugs[str(nr)]}.json'))
    print(f"=== {nr} {rec['name']} | {rec['totalTime']} | {rec['headline']}")
    il=ing_list(rec)
    print("ZUTATEN:", "; ".join(s+("" if sh else " (Vorrat)") for s,sh in il))
    for s in rec['steps']:
        print(f"{s['index']}. {resolve(s['instructionsMarkdown'])}")
if __name__=="__main__":
    for a in sys.argv[1:]: show(a)
