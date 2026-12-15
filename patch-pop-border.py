import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='<style id="pop-border-fix">.pop-card{border:2px solid #0a7a42!important;border-radius:16px!important;box-shadow:0 3px 10px rgba(10,122,66,.18)!important;margin-bottom:14px!important;background:#fff!important}</style>'
assert 'pop-border-fix' not in s
s=s.replace('</head>', css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
