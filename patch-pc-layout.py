import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="pc-layout-fix">
@media(min-width:1024px){
 .wrap,.popular{max-width:1240px}
 .find-wrap,.catnav-inner{max-width:1240px}
 .pop-strip{display:grid!important;grid-template-columns:1fr 1fr;gap:16px;align-items:start}
 .grid{grid-template-columns:1fr 1fr 1fr!important}
}
</style>'''
assert 'pc-layout-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
