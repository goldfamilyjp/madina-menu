#!/usr/bin/env python3
"""Friday Special Biryani 800yen takeout-only highlighted top, chicken/mutton."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
script='''<script>
(function(){
  try{
    var cb=itemById('chicken-biryani'), mb=itemById('mutton-biryani');
    MENU.unshift({id:'friday-mutton-biryani',cat:'lunch',jp:'金曜スペシャル マトンビリヤニ（持ち帰り）',en:'Friday Special Mutton Biryani (Takeout)',price:800,img:mb?mb.img:''});
    MENU.unshift({id:'friday-chicken-biryani',cat:'lunch',jp:'金曜スペシャル チキンビリヤニ（持ち帰り）',en:'Friday Special Chicken Biryani (Takeout)',price:800,img:cb?cb.img:''});
    var _changeQty=changeQty;
    changeQty=function(id,d){
      if(String(id).indexOf('friday-')===0 && d>0){
        var now=new Date(new Date().toLocaleString('en-US',{timeZone:'Asia/Tokyo'}));
        var mins=now.getHours()*60+now.getMinutes();
        if(now.getDay()!==5 || mins<660 || mins>=840){
          alert('金曜11:00〜14:00限定です。\nFriday Special: Fridays 11:00-14:00 only.');
          return;
        }
      }
      return _changeQty(id,d);
    };
    var _eatQty=eatQty;
    eatQty=function(key){ if(String(key).indexOf('friday-')===0) return 0; return _eatQty(key); };
    var root=document.getElementById('menu-root');
    if(!root) return;
    var card=document.createElement('section');
    card.style.cssText='margin:14px;padding:16px;border:4px solid #b3001b;border-radius:18px;background:linear-gradient(180deg,#fff8e1,#ffe082);box-shadow:0 6px 18px rgba(179,0,27,.25)';
    function row(id,jp,en,img){
      return '<div style="display:flex;gap:12px;align-items:center;margin-top:12px;background:#fff;border-radius:14px;padding:10px">'
        +(img?'<img src="'+img+'" style="width:84px;height:104px;object-fit:cover;border-radius:12px;flex:0 0 84px">':'')
        +'<div style="flex:1"><div style="font-size:19px;font-weight:900">'+en+'</div>'
        +'<div style="font-size:16px;font-weight:700;color:#555">'+jp+'</div>'
        +'<div style="font-size:24px;font-weight:900;color:#b3001b"><span style="font-size:17px;color:#888;text-decoration:line-through">1,190円</span> 800円 <span style="font-size:14px;color:#333">Takeout Only / 持ち帰りのみ</span></div></div>'
        +'<div style="text-align:center"><button type="button" onclick="changeQty(\\''+id+'\\',1)" style="background:#1a7f37;color:#fff;border:none;border-radius:12px;padding:14px 16px;font-size:17px;font-weight:800;cursor:pointer">追加 / Add</button>'
        +'<div style="margin-top:8px;font-size:18px;font-weight:800"><button type="button" onclick="changeQty(\\''+id+'\\',-1)" style="width:38px;height:38px;font-size:20px;border-radius:10px">−</button> <span id="qty-'+id+'">0</span> <button type="button" onclick="changeQty(\\''+id+'\\',1)" style="width:38px;height:38px;font-size:20px;border-radius:10px">＋</button></div></div></div>';
    }
    card.innerHTML='<div style="text-align:center;font-size:22px;font-weight:900;color:#b3001b">⏰ TIME SALE — 毎週金曜 11:00〜14:00</div>'
      +'<div style="text-align:center;font-size:19px;font-weight:900">🕌 Friday Special Biryani — 800 yen</div>'
      +'<div style="text-align:center;font-size:15px;font-weight:700">安城店・持ち帰りのみ / Anjo only, Takeout only</div>'
      +row('friday-chicken-biryani','チキンビリヤニ','Chicken Biryani',cb?cb.img:'')
      +row('friday-mutton-biryani','マトンビリヤニ','Mutton Biryani',mb?mb.img:'');
    root.insertBefore(card,root.firstChild);
  }catch(e){}
})();
</script>
</body>'''
c=src.count('</body>'); assert c==1,"count %d"%c
src=src.replace('</body>',script)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
