// Praefix "HF " vor alle Titel setzen (idempotent). IDs aus cookidoo-ids.csv einsetzen. Im eingeloggten Cookidoo-Tab ausfuehren.
const ids=[/* '01M9...', ... */]; const H={'Content-Type':'application/json',Accept:'application/json','X-Requested-With':'xmlhttprequest'};
const out=[]; for (const id of ids){ const g=await (await fetch('/created-recipes/de-DE/'+id,{headers:H})).json(); const old=g.recipeContent.name; if(old.startsWith('HF ')){ out.push('skip '+old); continue; } const r=await fetch('/created-recipes/de-DE/'+id,{method:'PATCH',headers:H,body:JSON.stringify({name:'HF '+old})}); out.push(r.status===200?'ok':'ERR '+r.status+' '+old); }
JSON.stringify({n:ids.length,ok:out.filter(x=>x==='ok').length,errs:out.filter(x=>x.startsWith('ERR'))})
