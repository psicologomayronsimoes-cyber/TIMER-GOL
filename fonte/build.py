import base64,sys,os,json
W='/home/claude/work'; FN='/home/claude/fonts/node_modules/@fontsource'
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
css=''
for fam,dirn,ws in [('Montserrat Alternates','montserrat-alternates',[600,700,800]),('Source Sans 3','source-sans-3',[400,600,700])]:
    for w in ws:
        f=f'{FN}/{dirn}/files/{dirn}-latin-{w}-normal.woff2'
        css+=f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}\n"
s=open(f'{W}/template.html').read().replace('/*FONTS*/',css)
for k in ['body','leg','ball']:
    s=s.replace(f'/*IMG_{k.upper()}*/','data:image/webp;base64,'+b64(f'{W}/c2/{k}.webp' if k!='ball' else f'{W}/{k}.webp'))
pwa = len(sys.argv)>1 and sys.argv[1]=='pwa'
if pwa:
    s=s.replace('<!--PWA-->','<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">')
    s=s.replace('/*SW*/',"if('serviceWorker' in navigator&&/^https?:$/.test(location.protocol)){navigator.serviceWorker.register('sw.js').catch(()=>{})}")
out=sys.argv[2] if len(sys.argv)>2 else f'{W}/dist/index.html'
os.makedirs(os.path.dirname(out),exist_ok=True); open(out,'w').write(s); print(out, len(s)//1024,'KB')
