import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="pc-spice-big-fix">
@media(min-width:1024px){
 .spice .sp-mini button{font-size:20px!important;padding:8px 12px!important;gap:5px!important}
 .spice .sp-mini button .sp-num{font-size:16px!important;font-weight:900!important}
 .sp-lab{font-size:16px!important;font-weight:900!important}
}
</style>'''
assert 'pc-spice-big-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
