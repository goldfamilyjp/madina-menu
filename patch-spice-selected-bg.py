import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="spice-selected-bg-fix">
.sp-mini button[aria-checked="true"]{background:#c62828!important;color:#fff!important;border-color:#8e1414!important;box-shadow:0 2px 8px rgba(198,40,40,.45)!important}
.sp-mini button[aria-checked="true"] .sp-num{color:#fff!important}
</style>'''
assert 'spice-selected-bg-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
