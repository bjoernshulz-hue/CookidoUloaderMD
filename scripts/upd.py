import csv,sys,json
import os
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
IDS=json.loads(sys.argv[1]); NOTES=json.loads(sys.argv[2])
p=BASE
rows=list(csv.reader(open(p+'rezepte.csv',encoding='utf-8')))
for r in rows[1:]:
    nr=r[0]
    if nr in IDS:
        r[3]='fertig (Bild fehlt)'
        if nr in NOTES: r[4]=r[4]+'; '+NOTES[nr]
csv.writer(open(p+'rezepte.csv','w',encoding='utf-8',newline='')).writerows(rows)
# ids file
try: ids=list(csv.reader(open(p+'cookidoo-ids.csv',encoding='utf-8')))
except FileNotFoundError: ids=[['Nr','Name','Cookidoo-ID','Cookidoo-URL']]
have={x[0] for x in ids[1:]}
names={r[0]:r[1] for r in rows[1:]}
for nr,i in IDS.items():
    if nr not in have: ids.append([nr,names[nr],i,'https://cookidoo.de/created-recipes/de-DE/'+i])
ids=[ids[0]]+sorted(ids[1:],key=lambda x:int(x[0]))
csv.writer(open(p+'cookidoo-ids.csv','w',encoding='utf-8',newline='')).writerows(ids)
print(len(ids)-1,'ids')
