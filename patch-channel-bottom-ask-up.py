#!/usr/bin/env python3
"""Channel selector fixed at cart bottom; Ask me button moved up."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
rep('#va-btn{position:fixed;right:14px;bottom:100px;','#va-btn{position:fixed;right:14px;bottom:185px;')
script='''<script>
(function(){
  var seg=document.querySelector('.channel-seg');
  var btn=document.getElementById('btn-order');
  if(seg&&btn){
    var field=seg.closest('.field')||seg.parentElement;
    field.style.cssText='position:sticky;bottom:0;background:#fff;padding:10px 0 6px;z-index:5;box-shadow:0 -6px 14px rgba(0,0,0,.08)';
    btn.parentElement.insertBefore(field,btn);
  }
})();
</script>
</body>'''
rep('</body>',script)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
