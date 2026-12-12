#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='''        if (add){
          add.style.display = q > 0 ? "none" : "";
          step.classList.toggle("on", q > 0);
          qty.textContent = q;
        }'''
new='''        if (add){
          add.style.display = q > 0 ? "none" : "";
          step.classList.toggle("on", q > 0);
          qty.textContent = q;
        } else if (qty){ qty.textContent = q; }'''
assert src.count(old)==1; src=src.replace(old,new)
src=src.replace('font-size:20px;font-weight:900;margin-top:10px','font-size:17px;font-weight:900;margin-top:10px')
src=src.replace('font-size:20px;font-weight:900;margin-top:18px','font-size:17px;font-weight:900;margin-top:18px')
src=src.replace('font-size:20px;font-weight:900;margin-top:6px','font-size:17px;font-weight:900;margin-top:6px')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
