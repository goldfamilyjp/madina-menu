#!/usr/bin/env python3
import sys
path=sys.argv[1]
lines=open(path,encoding='utf-8').readlines()
bullet=[l for l in lines if 'noticebullet' in l]
lines=[l for l in lines if 'noticebullet' not in l]
if bullet:
    b=bullet[0].replace('setTimeout(function(){','(function(){').replace('},0);','})();')
    # insert after notice-board closing script line 787 area: after first script following notice-today
    for i,l in enumerate(lines):
        if 'id="notice-today"' in l:
            # find next </script> line
            for j in range(i,i+5):
                if '</script>' in lines[j]:
                    lines.insert(j+1,b)
                    break
            break
open(path,'w',encoding='utf-8').writelines(lines)
print('patched OK')
