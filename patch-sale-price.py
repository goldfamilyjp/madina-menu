#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='var b=document.getElementById("add-"+x[0]);if(b){var f=b.closest(".dish-foot");'
new='["add-","pop-add-"].forEach(function(pre){var b=document.getElementById(pre+x[0]);if(b){var f=b.closest(".dish-foot");'
src=src.replace(old,new,1)
src=src.replace('}}});},800);','}}});});},800);',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
