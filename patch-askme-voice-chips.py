import sys, json
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
# 1) voice speaks detail for popular items
old='playClip("item-" + pad2(i) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[i], lang), lang);'
new='if (VA_DESC[VA_ITEMS[i][0]]) { vaSpeechKind = "answer"; speakFallback(spokenItem(VA_ITEMS[i], lang), lang); } else { playClip("item-" + pad2(i) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[i], lang), lang); }'
assert old in s; s=s.replace(old,new,1)
# 2) smaller chips
s=s.replace('.va-chips button{border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:22px;padding:14px 18px;font-size:18px;font-weight:600;cursor:pointer;min-height:56px}',
'.va-chips button{border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:18px;padding:7px 12px;font-size:14px;font-weight:600;cursor:pointer;min-height:36px}',1)
s=s.replace('.va-chips{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}',
'.va-chips{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0;max-height:180px;overflow-y:auto}',1)
# 3) append 28 popular chips in renderChips
POP=[("Mutton Kacchi Biryani","マトンカッチビリヤニ"),("Chicken Biryani","チキンビリヤニ"),("Mutton Biryani","マトンビリヤニ"),("Beef Biryani","ビーフビリヤニ"),("Chicken Kuttu Parata","チキンコトゥパラタ"),("Mutton Kuttu Parata","マトンコトゥパラタ"),("Beef Kuttu Parata","ビーフコトゥパラタ"),("Ayam Pedas","アヤムペダス"),("Nashigoreng Rendang","ナシゴレンレンダン"),("Butter Chicken","バターチキン"),("Chicken Curry","チキンカレー"),("Mutton Curry","マトンカレー"),("Beef Curry","ビーフカレー"),("Beef Kala Bhuna","ビーフ・カラブナ"),("Beef Rendang","ビーフレンダン"),("Nihari Mutton","ニハリムトン"),("Keema Curry","キーマカレー"),("Aloo Keema","アルキーマ"),("Keema Palak","キーマパラク"),("Tandoori Chicken","タンドリーチキン"),("Chicken Tikka","チキンティッカ"),("Sheek Kebab","シークケバブ"),("Garlic Nan","ガーリックナン"),("Cheese Nan","チーズナン"),("Chocolate Nan","チョコナン"),("Plain Nan","プレーンナン"),("Parata","パラタ"),("Tandoori Roti","タンドリーロティ")]
inject='var POP_CHIPS = '+json.dumps([[jp+"は？","item:"+en] for en,jp in POP],ensure_ascii=False)+';\n'
s=s.replace('function chipLang()', inject+'function chipLang()',1)
old2='''  CHIPS[chipLang()].forEach(function(c){'''
new2='''  CHIPS[chipLang()].concat(POP_CHIPS).forEach(function(c){'''
assert old2 in s; s=s.replace(old2,new2,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
