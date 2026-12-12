#!/usr/bin/env python3
"""Daily special box: add Sunday Butter Chicken 790."""
import sys
path=sys.argv[1]
src=open(path,encoding="utf-8").read()
old="    MENU.unshift({id:'friday-mutton-biryani'"
new="    var bc=itemById('butter-chicken');\n    MENU.unshift({id:'sunday-butter-chicken',cat:'lunch',jp:'日曜スペシャル バターチキン',en:'Sunday Special Butter Chicken',price:790,img:bc?bc.img:''});\n    MENU.unshift({id:'friday-mutton-biryani'"
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
old="      if(String(id).indexOf('friday-')===0 && d>0){"
new="      if(String(id).indexOf('sunday-')===0 && d>0){\n        var nowS=new Date(new Date().toLocaleString('en-US',{timeZone:'Asia/Tokyo'}));\n        if(nowS.getDay()!==0){\n          alert('日曜限定です。\\\\nSunday Special: Sundays only.');\n          return;\n        }\n      }\n      if(String(id).indexOf('friday-')===0 && d>0){"
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
old='    function row(id,jp,en,img){'
new="    function row(id,jp,en,img,price,regular,note){ price=price||800; regular=regular||'1,190円'; note=note||'Takeout Only / 持ち帰りのみ';"
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
old='<span style="font-size:17px;color:#888;text-decoration:line-through">1,190円</span> 800円 <span style="font-size:14px;color:#333">Takeout Only / 持ち帰りのみ</span>'
new='<span style="font-size:17px;color:#888;text-decoration:line-through">\'+regular+\'</span> \'+price+\'円 <span style="font-size:14px;color:#333">\'+note+\'</span>'
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
old="      +row('friday-mutton-biryani','マトンビリヤニ','Mutton Biryani',mb?mb.img:'');"
new='      +row(\'friday-mutton-biryani\',\'マトンビリヤニ\',\'Mutton Biryani\',mb?mb.img:\'\')\n      +\'<div style="text-align:center;font-size:22px;font-weight:900;color:#b3001b;margin-top:18px">⏰ SUNDAY SPECIAL — 毎週日曜</div>\'\n      +\'<div style="text-align:center;font-size:19px;font-weight:900">🍛 Sunday Butter Chicken Offer — 790 yen</div>\'\n      +row(\'sunday-butter-chicken\',\'バターチキン\',\'Butter Chicken\',bc?bc.img:\'\',790,\'1,090円\',\'Sunday Only / 日曜限定\');'
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
