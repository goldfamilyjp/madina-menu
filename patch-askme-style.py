import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="askme-style-fix">
#va-answer{border:3px solid #0a7a42;border-radius:16px;background:linear-gradient(180deg,#f2fff6,#e2f7e9);box-shadow:0 4px 14px rgba(10,122,66,.25),inset 0 1px 0 #fff;padding:14px 16px;margin-top:14px;font-size:19px;line-height:1.5;color:#064d29}
.va-chips{scrollbar-width:thin;scrollbar-color:#0a7a42 #e2f7e9;border:2px solid #0a7a42;border-radius:16px;padding:10px;background:linear-gradient(180deg,#ffffff,#f2fff6);box-shadow:inset 0 2px 8px rgba(10,122,66,.18)}
.va-chips::-webkit-scrollbar{width:12px}
.va-chips::-webkit-scrollbar-track{background:#e2f7e9;border-radius:8px;box-shadow:inset 0 1px 4px rgba(0,0,0,.25)}
.va-chips::-webkit-scrollbar-thumb{background:linear-gradient(180deg,#12a85c,#064d29);border-radius:8px;border:2px solid #e2f7e9;box-shadow:0 2px 6px rgba(0,0,0,.35)}
</style>'''
assert 'askme-style-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
