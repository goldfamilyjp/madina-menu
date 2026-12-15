import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'VA_SUPER' not in s
block='''var VA_SUPER=[
[/一番人気|most popular|সবচেয়ে জনপ্রিয়|paling populer/i,{ja:"一番人気はマトンカッチビリヤニです。次にバターチキン、チキンビリヤニが人気です。",en:"Most popular is Mutton Kacchi Biryani, then Butter Chicken and Chicken Biryani.",bn:"সবচেয়ে জনপ্রিয় মাটন কাচ্চি বিরিয়ানি। তারপর বাটার চিকেন আর চিকেন বিরিয়ানি।",id:"Paling populer Mutton Kacchi Biryani, lalu Butter Chicken dan Chicken Biryani."}],
[/一番辛|spiciest|সবচেয়ে ঝাল|paling pedas/i,{ja:"一番辛いのはアヤムペダスです。カレーは辛さ5まで選べます。",en:"Spiciest is Ayam Pedas. Curries can go up to spice level 5.",bn:"সবচেয়ে ঝাল আয়াম পেডাস। কারিতে ঝাল ৫ পর্যন্ত নেওয়া যায়।",id:"Paling pedas Ayam Pedas. Kari bisa sampai level 5."}],
[/一番おいしい|一番美味|best|সবচেয়ে ভালো|terbaik/i,{ja:"おすすめはマトンカッチビリヤニとバターチキンです。",en:"Our best: Mutton Kacchi Biryani and Butter Chicken.",bn:"সবচেয়ে ভালো মাটন কাচ্চি বিরিয়ানি আর বাটার চিকেন।",id:"Terbaik kami: Mutton Kacchi Biryani dan Butter Chicken."}],
[/一番安|cheapest|সবচেয়ে সস্তা|termurah/i,{ja:"一番安いのはプレーンナンです。ランチは790円からあります。",en:"Cheapest is Plain Nan. Lunch starts at 790 yen.",bn:"সবচেয়ে সস্তা প্লেন নান। লাঞ্চ ৭৯০ ইয়েন থেকে।",id:"Termurah Plain Nan. Makan siang mulai 790 yen."}]
];
'''
s=s.replace('function ask(q){', block+'function ask(q){',1)
old='  var lang = answerLang(q);'
new='''  var lang = answerLang(q);
  for (var sr = 0; sr < VA_SUPER.length; sr++){ if (VA_SUPER[sr][0].test(q)){ var sa = VA_SUPER[sr][1][lang] || VA_SUPER[sr][1].ja; vaAnswer.textContent = sa; speakFallback(sa, lang); return; } }'''
assert old in s; s=s.replace(old,new,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
