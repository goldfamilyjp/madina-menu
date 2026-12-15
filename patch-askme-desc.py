import sys, json
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
DESC={
"Mutton Kacchi Biryani":"一度食べたら忘れられない、骨付きマトンの王様ビリヤニ！",
"Chicken Biryani":"香りが食欲をそそる、人気No.1チキンビリヤニ！",
"Mutton Biryani":"とろけるマトンと香辛料の至福の一皿！",
"Beef Biryani":"濃厚ビーフの旨みがぎっしり詰まった一皿！",
"Chicken Kuttu Parata":"スリランカの屋台の味、そのまま日本で！",
"Mutton Kuttu Parata":"マトンの旨み爆発、スリランカ名物！",
"Beef Kuttu Parata":"ビーフ好き必食のスリランカ風炒め！",
"Ayam Pedas":"辛いもの好きに挑戦状、激辛インドネシアチキン！",
"Nashigoreng Rendang":"ルンダンの深いコク、やみつき激辛炒飯！",
"Butter Chicken":"誰もが恋する、クリーミーな人気カレー！プレーン バターナン1枚無料！",
"Chicken Curry":"毎日食べたい、定番の美味しさ！プレーン バターナン1枚無料！",
"Mutton Curry":"柔らかマトンにスパイスが染み込んだ逸品！プレーン バターナン1枚無料！",
"Beef Curry":"じっくり煮込んだ、深いコクのビーフ！プレーン バターナン1枚無料！",
"Beef Kala Bhuna":"バングラデシュの誇り、濃厚スパイスビーフ！プレーン バターナン1枚無料！",
"Beef Rendang":"世界一美味しい料理に選ばれたルンダン！プレーン バターナン1枚無料！",
"Nihari Mutton":"とろける食感、伝統のマトンシチュー！プレーン バターナン1枚無料！",
"Keema Curry":"ひき肉の旨みが止まらないスパイシーカレー！プレーン バターナン1枚無料！",
"Aloo Keema":"ほくほくじゃがいもとひき肉の相性抜群！プレーン バターナン1枚無料！",
"Keema Palak":"ほうれん草の緑とひき肉の旨みが絶妙！プレーン バターナン1枚無料！",
"Tandoori Chicken":"窯焼きの香ばしさ、ジューシーな一本！",
"Chicken Tikka":"スパイス香る窯焼きチキン！",
"Sheek Kebab":"肉汁あふれる窯焼きケバブ！",
"Garlic Nan":"にんにくの香りがたまらない窯焼きナン！",
"Cheese Nan":"とろ〜りチーズが伸びる幸せナン！",
"Chocolate Nan":"デザート感覚の甘いチョコナン！",
"Plain Nan":"カレーの最高の相棒、焼きたてナン！",
"Parata":"サクサク層が楽しい焼きパン！",
"Tandoori Roti":"ヘルシー全粒粉、窯焼きロティ！"}
inject='var VA_DESC = '+json.dumps(DESC,ensure_ascii=False)+';\n'
assert 'var VA_DESC' not in s
s=s.replace('function spokenItem(it, lang){', inject+'function spokenItem(it, lang){',1)
s=s.replace('if (lang === "ja") return it[1] + "は" + it[2] + "円です。";',
'if (lang === "ja") return it[1] + "は" + it[2] + "円です。" + (VA_DESC[it[0]] || "");',1)
s=s.replace('return it[0] + " — " + it[2] + " yen";',
'return it[0] + " — " + it[2] + " yen" + (VA_DESC[it[0]] ? "。" + VA_DESC[it[0]] : "");',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
