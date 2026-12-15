import sys, re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace("#dish-suggest{position:absolute;","#dish-suggest{position:fixed;")
s=s.replace("inp.addEventListener('input',function(){","function showSuggest(){ var r=inp.getBoundingClientRect(); box.style.left=r.left+'px'; box.style.right='auto'; box.style.width=r.width+'px'; box.style.top=(r.bottom+6)+'px';")
s=s.replace("  });\n  document.addEventListener('click'","  }\n  inp.addEventListener('input',showSuggest);\n  inp.addEventListener('keyup',showSuggest);\n  inp.addEventListener('focus',showSuggest);\n  document.addEventListener('click'")
open(p,'w',encoding='utf-8').write(s); print('patched OK')
