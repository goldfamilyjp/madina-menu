#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>.eat-box,.take-box{padding:8px 6px!important}.eat-box .lbl-en,.take-box .lbl-en{font-size:15px!important}.eat-box .lbl-jp,.take-box .lbl-jp{font-size:17px!important}.eat-box .lbl-id,.take-box .lbl-id{font-size:12px!important}</style>\n'
if css not in src:
    src=src.replace('</body>',css+'</body>',1)
for a,b in [('border-radius:16px;padding:12px 6px','border-radius:14px;padding:8px 4px'),
('font-size:20px;font-weight:800;color:#8a5200','font-size:16px;font-weight:800;color:#8a5200'),
('font-size:25px;font-weight:900;line-height:1.5','font-size:19px;font-weight:900;line-height:1.4'),
('font-size:16px;font-weight:700;line-height:1.5','font-size:13px;font-weight:700;line-height:1.4')]:
    src=src.replace(a,b)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
