import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=re.sub(r'<style id="pc-layout-fix">.*?</style>','',s,flags=re.S)
css='''<style id="pc-layout-fix">
@media(min-width:1024px){
 html,body{overflow-x:hidden!important}
 .wrap,.popular,.find-wrap,.catnav-inner{max-width:920px;margin-left:auto;margin-right:auto}
 .pop-strip{display:flex!important;flex-direction:column;gap:14px}
 .grid{grid-template-columns:1fr 1fr!important}
 img{max-width:100%}
}
</style>'''
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
