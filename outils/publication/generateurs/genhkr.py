import re,glob,os,subprocess,yaml,sys
R='/home/user/humankind-rising-studio'
plan=[('016','2026-12-19'),('020','2026-12-20'),('019','2026-12-21'),('015','2026-12-22'),('013','2026-12-23'),('011','2026-12-24'),('007','2026-12-25'),('003','2026-12-26'),('002','2026-12-27')]
def legende(d):
    f=glob.glob(f'{d}/08-final-tiktok-caption.md')
    t=open(f[0]).read() if f else ''
    # take first fenced block if exists
    m=re.search(r'```(?:\w+)?\n(.*?)```',t,re.S)
    if m: t=m.group(1)
    out=[]
    for l in t.splitlines():
        s=l.strip()
        if s.startswith('#') and not s.startswith('#'+s[1:2]) : pass
        if re.match(r'^#+\s',s) or s.startswith('*') and s.endswith('*') or re.search(r'^statut|sadhguru|pixabay|légende|caption|^>|^---|^\|',s,re.I): continue
        out.append(s)
    txt='\n'.join(out).strip()
    txt=re.sub(r'\n{3,}','\n\n',txt)
    return txt
lot={'lot':'2026-12-humankind-fbq','description':"Facebook, rythme quotidien (JG 19/12 2 h 36 : toutes les pages publient) : page HumanKind Rising, vidéos du dépôt HumanKind-Rising-Studio (déjà sorties sur TikTok ou prêtes), légende finale du dépôt sans mention de source.",'fuseau':'Europe/Brussels','sources':{},'publications':[]}
for n,date in plan:
    d=[x for x in glob.glob(f'{R}/0*/{n}-*') if os.path.isdir(x)][0]
    mp4=[x for x in glob.glob(f'{d}/export/*avec-voix.mp4')][0]
    name=f'hkr-{n}.mp4'
    lot['sources'][name]={'branche':'claude/project-thread-ewyrj3-fichiers','chemin':f'lot/humankind/{name}'}
    leg=legende(d)
    titre=leg.splitlines()[0][:95]
    lot['publications'].append({'id':f'facebook-{n}','plateforme':'facebook','compte':'facebook_humankind','quand':f'{date} 20:00','video':name,'titre':titre,'description':leg})
    if len(sys.argv)>1: print('=====',n,mp4.split('/')[-1]); print(leg)
yaml.safe_dump(lot,open('/tmp/lots/publication/lots/2026-12-humankind-fbq.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
