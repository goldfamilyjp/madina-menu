#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('"chicken-biryani", "mutton-biryani"','"mutton-kacchi-biryani", "chicken-biryani", "mutton-biryani"',1)
script='''<script>/*kacchilabel*/(function(){function tag(id,text,bg){document.querySelectorAll('#pop-dish-'+id+' .pop-photo, #dish-'+id+' .dish-photo').forEach(function(p){if(p.querySelector('.madina-tag'))return;p.style.position='relative';var s=document.createElement('span');s.className='madina-tag';s.textContent=text;s.style.cssText='position:absolute;top:6px;left:6px;background:'+bg+';color:#fff;font-size:11px;font-weight:900;padding:3px 8px;border-radius:999px;z-index:5';p.appendChild(s);});}function run(){tag('mutton-kacchi-biryani','NEW','#b3001b');tag('butter-chicken','⏰ TIME SALE','#b3001b');tag('chicken-biryani','⏰ TIME SALE','#b3001b');}run();setTimeout(run,800);})();</script>\n'''
if 'kacchilabel' not in src: src=src.replace('</body>',script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
