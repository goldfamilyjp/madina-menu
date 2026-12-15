import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('駐車場は安城店4台、豊田店6台あります。','駐車場は安城店4台、豊田店6台です。安城は隣が新安城マスジドのため、礼拝時間は駐車場が使われることがあります。事前にご予約のご連絡をいただくか、礼拝時間を外すと空いていることが多いです。')
s=s.replace('Parking: 4 cars at Anjo, 6 cars at Toyota.','Parking: 4 cars at Anjo, 6 at Toyota. Anjo is next to Shin-Anjo Masjid, so at prayer times parking may be in use; please contact us ahead to reserve, or come outside prayer times.')
s=s.replace('পার্কিং: আনজোতে ৪টা গাড়ি, টয়োটাতে ৬টা গাড়ির জায়গা আছে।','পার্কিং: আনজোতে ৪টা, টয়োটাতে ৬টা গাড়ির জায়গা। আনজোতে পাশে শিন-আনজো মসজিদ, নামাজের সময় পার্কিং মসজিদে ব্যবহার হতে পারে; আগে দোকানে যোগাযোগ করে বুকিং দিন, অথবা নামাজের সময় বাদে এলে ফ্রি পাওয়া যাবে।')
s=s.replace('Parkir: Anjo 4 mobil, Toyota 6 mobil.','Parkir: Anjo 4 mobil, Toyota 6 mobil. Anjo di samping Masjid Shin-Anjo, saat waktu sholat parkir mungkin dipakai; hubungi kami dulu untuk reservasi, atau datang di luar waktu sholat.')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
