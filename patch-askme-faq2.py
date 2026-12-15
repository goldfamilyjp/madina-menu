import sys, json
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
# replace rule answers with multilingual objects via marker rewrite
import re
RULES=[
("辛|spicy|ঝাল|pedas","辛さは1〜5で選べます。おすすめは3、苦手な方は1〜2、辛いのが好きな方は4〜5をどうぞ。","Spice level 1 to 5. Level 3 is recommended; 1-2 if you dislike spicy, 4-5 if you love it.","ঝাল ১ থেকে ৫ পর্যন্ত বেছে নিতে পারবেন। ৩ নম্বরটা সবার জন্য ভালো, ঝাল কম চাইলে ১-২, বেশি চাইলে ৪-৫।","Level pedas 1 sampai 5. Rekomendasi level 3; 1-2 kalau tidak suka pedas, 4-5 kalau suka pedas."),
("子供|こども|sweet|kids|বাচ্চা","お子様には辛さ1がおすすめです。バターチキンやキッズカレーセットが人気です。","For children, spice level 1 is best. Butter Chicken and Kids Curry Set are popular.","বাচ্চাদের জন্য ঝাল ১ ভালো। বাটার চিকেন আর কিডস কারি সেট জনপ্রিয়।","Untuk anak, level pedas 1 paling cocok. Butter Chicken dan Kids Curry Set populer."),
("アレルギー|allergy|অ্যালার্জি","アレルギーの方は注文前にスタッフへご相談ください。","Please tell our staff about allergies before ordering.","অ্যালার্জি থাকলে অর্ডারের আগে স্টাফকে বলুন।","Beri tahu staf kami tentang alergi sebelum memesan."),
("ベジ|野菜だけ|vegetarian|vegan|নিরামিষ","野菜カレーやダルなど、ベジタリアンメニューがあります。","We have vegetarian dishes like vegetable curry and dal.","সবজি কারি, ডালসহ নিরামিষ আইটেম আছে।","Ada menu vegetarian seperti kari sayur dan dal."),
("豚|pork|アルコール|alcohol|শূকর","当店はハラールです。豚肉とアルコールは一切使っていません。","We are halal. No pork and no alcohol at all.","আমরা হালাল। শূকরের মাংস আর অ্যালকোহল একদম ব্যবহার হয় না।","Kami halal. Tidak ada babi dan alkohol sama sekali."),
("配達|デリバリー|delivery|宅配|ডেলিভারি","配達はUber Eatsでご注文いただけます。テイクアウトはこのメニューから直接注文できます。","Delivery is on Uber Eats. Takeout can be ordered directly from this menu.","ডেলিভারি Uber Eats-এ পাবেন। টেকআউট এই মেনু থেকেই অর্ডার করা যায়।","Pengantaran lewat Uber Eats. Takeout bisa pesan langsung dari menu ini."),
("駐車|parking|পার্কিং","駐車場はお店へお電話ください。安城店 0566-98-9995、豊田店 0565-41-5616 です。","Please call us about parking: Anjo 0566-98-9995, Toyota 0565-41-5616.","পার্কিংয়ের জন্য ফোন করুন: আনজো 0566-98-9995, টয়োটা 0565-41-5616।","Telepon kami soal parkir: Anjo 0566-98-9995, Toyota 0565-41-5616."),
("何分|時間かかる|how long|কতক্ষণ","通常15〜25分ほどです。お急ぎの方は事前にご注文ください。","Usually 15 to 25 minutes. Please order ahead if you are in a hurry.","সাধারণত ১৫ থেকে ২৫ মিনিট লাগে। তাড়া থাকলে আগে অর্ডার করুন।","Biasanya 15 sampai 25 menit. Pesan lebih awal kalau terburu-buru."),
("おすすめ|人気|recommend|popular|ভালো কোনটা","人気はマトンカッチビリヤニ、バターチキン、チキンビリヤニです。","Most popular: Mutton Kacchi Biryani, Butter Chicken, Chicken Biryani.","সবচেয়ে জনপ্রিয়: মাটন কাচ্চি বিরিয়ানি, বাটার চিকেন, চিকেন বিরিয়ানি।","Paling populer: Mutton Kacchi Biryani, Butter Chicken, Chicken Biryani."),
("支払|カード|pay|card|পেমেন্ট","お支払い方法は店頭でご確認ください。","Please check payment methods at the shop.","পেমেন্টের ব্যাপারটা দোকানে জিজ্ঞেস করুন।","Silakan tanya metode pembayaran di toko."),
("宴会|party|পার্টি","宴会はお一人様2,000円のビュッフェ、またはご予算に合わせてご用意します。","Party buffet is 2,000 yen per person, or arranged to your budget.","পার্টি বুফে জনপ্রতি দুই হাজার ইয়েন, অথবা বাজেট অনুযায়ী সাজিয়ে দিই।","Buffet pesta 2.000 yen per orang, atau sesuai anggaran Anda."),
]
js="var VA_FAQ_RULES=[\n"+",\n".join(
 "[/"+kw+"/i,{ja:"+json.dumps(ja,ensure_ascii=False)+",en:"+json.dumps(en,ensure_ascii=False)+",bn:"+json.dumps(bn,ensure_ascii=False)+",id:"+json.dumps(id_,ensure_ascii=False)+"}]"
 for kw,ja,en,bn,id_ in RULES)+"\n];"
s=re.sub(r'var VA_FAQ_RULES=\[.*?\];', js, s, flags=re.S)
s=s.replace('vaAnswer.textContent = VA_FAQ_RULES[r][1]; speakFallback(VA_FAQ_RULES[r][1], "ja");',
'var fa = VA_FAQ_RULES[r][1][lang] || VA_FAQ_RULES[r][1].ja; vaAnswer.textContent = fa; speakFallback(fa, lang);')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
