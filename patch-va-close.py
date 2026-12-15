import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='<style id="va-close-fix">#va-close{position:absolute!important;top:10px!important;right:10px!important;width:52px!important;height:52px!important;border-radius:50%!important;border:2px solid #0a7a42!important;background:#fff!important;color:#064d29!important;font-size:28px!important;font-weight:900!important;cursor:pointer!important;z-index:10!important;box-shadow:0 3px 10px rgba(0,0,0,.25)!important}</style>'
assert 'va-close-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
