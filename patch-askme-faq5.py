import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('辛さは1〜5で選べます。おすすめは3、苦手な方は1〜2、辛いのが好きな方は4〜5をどうぞ。',
'カレーは辛さ1〜5で選べます。ビリヤニなど他は通常の辛さです。')
s=s.replace('Spice level 1 to 5. Level 3 is recommended; 1-2 if you dislike spicy, 4-5 if you love it.',
'Curries: spice level 1 to 5. Other dishes have normal spice by default.')
s=s.replace('ঝাল ১ থেকে ৫ পর্যন্ত বেছে নিতে পারবেন। ৩ নম্বরটা সবার জন্য ভালো, ঝাল কম চাইলে ১-২, বেশি চাইলে ৪-৫।',
'কারিতে ঝাল ১ থেকে ৫ বেছে নেওয়া যায়। বাকিগুলোতে নরমাল ঝাল।')
s=s.replace('Level pedas 1 sampai 5. Rekomendasi level 3; 1-2 kalau tidak suka pedas, 4-5 kalau suka pedas.',
'Kari: level pedas 1 sampai 5. Dish lain pedas normal.')
s=s.replace('" 辛さは1〜5で選べます。"','" カレーは辛さ1〜5、他は通常の辛さです。"')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
