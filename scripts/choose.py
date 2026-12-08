import os
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import json,csv,sys
sys.path.insert(0,'.')
from cands import C,B
pick={2:"62cd767c11c7ff47df09ba3f",3:"63eb494e9b1b5e7b4e05836c",4:"6405c841b047dd4988002ede",5:"63e9dff28301206c2d0684e3",6:"62bb04d34934c652c0098534",7:"628b9d73e6b3596aed04c14d",8:"6405c8306c63fc60900dedce",9:"62cd768c9c92d880dd05c28e",10:"62cd7703a514f05f94089a7c",11:"61a61f6e8de50d2ac77b38de",12:"63f4714bbb74b74a9704de2a",13:"640ff0ff43d0b3cf04025ef7",14:"64881fa18984376c530d354b",15:"6283a80f7f6ee41b5f02f83a",16:"6283a7e7a5744fa3ab0cf10a",17:"6283a7c1de43127888015e89",18:"61f0fbcc60928f639d221ff2",19:"630cb72de5fdb210060c9665",20:"64e32c45a2c417189e0d8f2e",21:"5f6b030e3792d05ab377e764",22:"62fbdedb613f35c5520798ff",23:"641908ab16e1f0adbc02e4a8",24:"62d69efcac61933a250fd8c5",25:"62fbdef71573aa9da10a12ef",26:"62f6751b6d31701f58004c5d",27:"63a02696e4806ca3a7088a12",28:"6434bfad9b9a91e0f10da48f",29:"6446bdd2973c4790e704cb60",30:"624bfb6129e0d172e5423d86",31:"61f0fc57d9c29252bf45fc58",32:"6434c03ad0298b71ec01ea45",33:"63282e36a3a156c3b909e2ec",34:"6242da49ab007b188656d703",35:"6268ee602fae1fb41c0cf567",36:"63734e91c5b220d8d90553d2",37:"63e9dfddf4bf9e515b09a5d1",38:"6446bd5dacab43d1d40db0f9",39:"628b9da74c2d6c9f01008d4b",40:"64881feccf6da09e880cb13f",41:"64072238d6c3cf202307df25",42:"6450bdb2c3257e9a440326da",43:"63a026723dfa3e688308609c",44:"6353d2fc3f8b92c12b016632",45:"634e513a21372677410a2fba"}
slugs={}
for nr,(n,k,ss) in C.items():
    s=[x for x in ss if x.endswith(pick[nr])][0]; slugs[nr]=s
json.dump(slugs,open('chosen.json','w'))
def kcal(rec):
    for n in rec['nutrition']:
        if n['name'].startswith('Energie (kcal)'): return n['amount']
rows=list(csv.reader(open(BASE+'rezepte.csv',encoding='utf-8')))
for r in rows[1:]:
    nr=int(r[0])
    if nr==1: continue
    rec=json.load(open(f'pages/{slugs[nr]}.json'))
    k=C[nr][1]; pk=kcal(rec)
    r[2]=B+slugs[nr]
    extra=[]
    if k is None: extra.append(f"Karten-kcal nicht lesbar, Seite {pk} kcal")
    elif abs(pk-k)>3: extra.append(f"Karte {k} kcal, Seite {pk} kcal (leicht andere Version, Titel/Untertitel passen)")
    if extra: r[4]=r[4]+"; "+"; ".join(extra)
w=csv.writer(open(BASE+'rezepte.csv','w',encoding='utf-8',newline=''))
w.writerows(rows)
print("ok")
