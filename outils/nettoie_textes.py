"""Retire des introductions les restes d'encadré (« Nom latin · synonymes ») et remplit une intro vide avec la première section utile."""
import json,glob,re
a=b=c=0
for f in glob.glob('donnees/textes/*.json'):
    D=json.load(open(f));ch=False
    for k,t in list(D.items()):
        if 'intro' not in t:continue
        i=t['intro']
        if ' · ' in i[:300]:
            r=i.split(' · ',1)[1];e=re.search(r' (est|sont|désigne|regroupe|appartient|ou) ',r);z=r[:e.start()] if e else r
            m=re.search(r"(?<=\s)(L[ea]s? |L['’]|Une? |"+re.escape(t['t'])+r"\b|[A-Z][a-z]+ [a-z]{3,}(?=[ ,(].{0,80}$))",z)
            t['intro']=r[m.start():] if m else r[re.search(r"[A-ZÉÈ][^,]*$",z).start():] if re.search(r"[A-ZÉÈ][^,]*$",z) else r;ch=True;a+=1;c+=0 if m else 1
        if not t['intro']:
            for q in('reconnaitre','habitat','vie','nourriture','petits','menaces','confusions'):
                if t['p'].get(q):t['intro']=t['p'][q].split('\n')[0][:600];b+=1;ch=True;break
            else:del D[k];ch=True
    if ch:json.dump(D,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print(a,'encadrés',c,'sans repère',b,'intros vides')
