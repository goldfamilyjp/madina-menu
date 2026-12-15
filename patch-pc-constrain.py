import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="pc-constrain-fix">
@media(min-width:1024px){
 body>*{max-width:780px!important;margin-left:auto!important;margin-right:auto!important;box-sizing:border-box!important}
 .wrap,.popular,.find-wrap,.catnav-inner,section,header,footer{max-width:780px!important}
 img{max-width:100%!important}
}
</style>'''
assert 'pc-constrain-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
