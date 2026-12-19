# Setzt die Pfadzeile in allen Tickets neu (nur Lesen der Sub-Issue-Verknüpfung, dann Beschreibung oben ersetzen).
# Aufruf: python3 tools/pfadzeilen.py  (braucht gh mit Schreibrecht auf Issues)
import json,subprocess,sys
R="repos/antonmueller174/appstadl-website"
def api(*a,inp=None):
    return subprocess.run(["gh","api",*a],capture_output=True,text=True,input=inp,check=True).stdout
def issue(n): return json.loads(api(f"{R}/issues/{n}"))
def subs(n): return json.loads(api(f"{R}/issues/{n}/sub_issues?per_page=100"))
def seg(kind,i,me): 
    s=f"{kind} #{i['number']} {i['title']}"
    return f"**{s}**" if me else s
def setbody(n,path):
    i=issue(n); b=i['body'] or ""
    lines=b.split("\n")
    if lines and lines[0].startswith("**Pfad:**"):
        lines=lines[1:]
        while lines and lines[0]=="": lines=lines[1:]
    nb="**Pfad:** "+path+"\n\n"+"\n".join(lines)
    api("-X","PATCH",f"{R}/issues/{n}","-F","body=@-",inp=nb)
    print(n,"|",path)
EPICS=[i["number"] for i in json.loads(api(f"{R}/issues?labels=typ::epic&state=all&per_page=100"))]
for e in sorted(EPICS):
    E=issue(e); setbody(e, seg("Epic",E,True))
    for t in subs(e):
        setbody(t['number'], seg("Epic",E,False)+" › "+seg("Task",t,True))
        for a in subs(t['number']):
            setbody(a['number'], seg("Epic",E,False)+" › "+seg("Task",t,False)+" › "+seg("Sub-Task",a,True))
