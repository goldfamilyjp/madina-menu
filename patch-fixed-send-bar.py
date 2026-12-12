#!/usr/bin/env python3
"""Fixed WhatsApp/LINE send bar at cart bottom; Ask me at top."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
rep('#va-btn{position:fixed;right:14px;bottom:185px;','#va-btn{position:fixed;right:14px;top:84px;')
script='''<script>
(function(){
  var seg=document.querySelector('.channel-seg');
  if(seg){var f=seg.closest('.field')||seg.parentElement; f.style.display='none';}
  var btn=document.getElementById('btn-order');
  if(btn) btn.style.display='none';
  var bar=document.createElement('div');
  bar.id='fixed-send-bar';
  bar.style.cssText='position:fixed;left:0;right:0;bottom:0;z-index:100000;display:none;gap:10px;padding:12px 14px calc(12px + env(safe-area-inset-bottom));background:#fff;box-shadow:0 -6px 18px rgba(0,0,0,.18)';
  bar.innerHTML='<button type="button" id="fsb-wa" style="flex:1;background:#25D366;color:#fff;border:none;border-radius:14px;padding:16px 8px;font-size:19px;font-weight:800;cursor:pointer">WhatsAppで注文<br><span style="font-size:14px">Order via WhatsApp</span></button>'
    +'<button type="button" id="fsb-line" style="flex:1;background:#06C755;color:#fff;border:none;border-radius:14px;padding:16px 8px;font-size:19px;font-weight:800;cursor:pointer">LINEで注文<br><span style="font-size:14px">Order via LINE</span></button>';
  document.body.appendChild(bar);
  document.getElementById('fsb-wa').onclick=function(){ setChannel('wa'); placeOrder(); };
  document.getElementById('fsb-line').onclick=function(){ setChannel('line'); placeOrder(); };
  var ov=document.getElementById('cart-overlay');
  function sync(){ bar.style.display=(ov&&ov.classList.contains('on'))?'flex':'none'; }
  if(ov){ new MutationObserver(sync).observe(ov,{attributes:true,attributeFilter:['class']}); sync(); }
  var co=document.getElementById('cart-checkout');
  if(co) co.style.paddingBottom='110px';
})();
</script>
</body>'''
rep('</body>',script)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
