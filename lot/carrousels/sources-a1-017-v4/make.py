import re,subprocess,sys,json,wave,os
src=open('/tmp/nc/base.py').read()
css=re.search(r'CSS = f"""\n(.*?)"""',src,re.S).group(1).replace('{{','{').replace('}}','}')
css=re.sub(r"@font-face.*?\}\n",'',css); css="@font-face{font-family:Serif;src:url('file:///tmp/nc/serif.ttf');font-weight:200 900}\n"+css
css=css.replace('height: 1350px','height: 1920px').replace('top: 130px; bottom: 120px;','top: 330px; bottom: 330px;').replace('top: 52px;','top: 250px;').replace('bottom: 48px;','bottom: 250px;')
W=re.search(r'WAVES = """(.*?)"""',src,re.S).group(1)
css=css.replace('font-family: Serif','font-family: JGS').replace('font-family:Serif','font-family:JGS')
exec(open('/tmp/nc/content.py').read().replace('font-family:Serif','font-family:JGS'))
js="const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});for(let i=1;i<=11;i++){await p.goto('file:///tmp/nc/img/'+i+'.html');await p.evaluate(()=>document.fonts.ready);const o=await p.evaluate(()=>{const m=document.querySelector('main');return m.scrollHeight>m.clientHeight+2||[...m.querySelectorAll('*')].some(e=>e.getBoundingClientRect().right>1000||e.getBoundingClientRect().top<320)});if(o)console.log('OVERFLOW',i);await p.screenshot({path:'/tmp/nc/img/'+i+'.png'})}await b.close()})()"
for n,(t,b) in S.items():
    f='Next →' if n<11 else 'Save it ✦'
    open(f'/tmp/nc/img/{n}.html','w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><div class="slide {t}">{W if t=="dark" else ""}<div class="top"><span class="pill">{TAG}</span><span class="count">{n:02d} / 11</span></div><main><div>{b}</div></main><div class="foot"><span class="brand"><img src="file:///tmp/nc/logo.png">JG\'s Learning English</span><span class="swipe">{f}</span></div></div>')
open('/tmp/nc/shot.js','w').write(js)
subprocess.run(['node','/tmp/nc/shot.js'],check=True)
subprocess.run('cd img; ffmpeg -v error -y -framerate 1 -start_number 1 -i %d.png -vf scale=400:-1,tile=6x2 -frames:v 1 ../sheet.png',shell=True,check=True)
