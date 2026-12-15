import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'rsv-close-fix' not in s
s=s.replace('<div id="rsv-box">','<div id="rsv-box" style="position:relative"><button type="button" id="rsv-close-fix" aria-label="Close" onclick="document.getElementById(\'rsv-overlay\').classList.remove(\'rsv-on\')" style="position:sticky;top:0;float:right;width:48px;height:48px;border-radius:50%;border:2px solid #0a7a42;background:#fff;color:#064d29;font-size:26px;font-weight:900;cursor:pointer;z-index:5">✕</button>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
