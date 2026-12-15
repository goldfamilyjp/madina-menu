import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('事前にご予約のご連絡をいただくか、礼拝時間を外すと空いていることが多いです。','特に金曜のジュムアと夜のイシャーの時間は混み合い、駐車が難しいことがあります。事前にご連絡いただくか、その時間を外すと空いていることが多いです。')
s=s.replace('please contact us ahead to reserve, or come outside prayer times.','especially Friday Jumuah and night Isha are busy and parking can be difficult; contact us ahead, or come outside those times.')
s=s.replace('আগে দোকানে যোগাযোগ করে বুকিং দিন, অথবা নামাজের সময় বাদে এলে ফ্রি পাওয়া যাবে।','বিশেষ করে শুক্রবার জুম্মা আর রাতে এশার সময় অনেক রাশ হয়, পার্কিং পাওয়া কঠিন হতে পারে; আগে যোগাযোগ করুন, অথবা ওই সময় বাদে এলে ফ্রি পাওয়া যাবে।')
s=s.replace('hubungi kami dulu untuk reservasi, atau datang di luar waktu sholat.','terutama Jumat Jumuah dan Isya malam sangat ramai, parkir bisa sulit; hubungi kami dulu, atau datang di luar waktu itu.')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
