#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
# after MENU, apply cached config
anchor='      var branch = null;'
code='''      try{var __sale=JSON.parse(localStorage.getItem("madina_sale")||"null");if(__sale&&__sale.on){MENU.forEach(function(m){var v=__sale.items[m.id];if(v)m.price=(v.price||v);});}}catch(e){}
'''
if 'madina_sale' not in src.split(anchor)[0][-2000:]:
    src=src.replace(anchor,code+anchor,1)
script='''<script>/*saleadmin*/fetch("https://goldfamilyjp.github.io/madina-supershop/products.json?v="+Date.now()).then(function(r){return r.json()}).then(function(d){var s=d.restaurantSale||{on:false,items:{}};var old=localStorage.getItem("madina_sale");var nw=JSON.stringify(s);localStorage.setItem("madina_sale",nw);if(old!==nw&&old!==null){location.reload();return;}if(!s.on)return;Object.keys(s.items).forEach(function(id){var v=s.items[id];var price=v.price||v;var badge=v.badge||"⏰ TIME SALE";document.querySelectorAll('#pop-dish-'+id+' .pop-photo, #dish-'+id+' .dish-photo').forEach(function(p){if(p.querySelector('.sale-tag'))return;p.style.position='relative';var t=document.createElement('span');t.className='sale-tag';t.textContent=badge;t.style.cssText='position:absolute;top:34px;right:6px;background:#b3001b;color:#fff;font-size:12px;font-weight:900;padding:5px 10px;border-radius:999px;z-index:6;box-shadow:0 2px 6px rgba(0,0,0,.4)';p.appendChild(t);});["add-","pop-add-"].forEach(function(pre){var b=document.getElementById(pre+id);if(b){var f=b.closest(".dish-foot");if(f){var p=f.querySelector(".price");if(p)p.innerHTML="<b style=color:red>"+price.toLocaleString()+"円</b> <small>税込</small>";}}});});}).catch(function(){});</script>\n'''
if 'saleadmin' not in src: src=src.replace('</body>',script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
