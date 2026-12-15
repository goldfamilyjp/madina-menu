import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('駐車場はお店へお電話ください。安城店 0566-98-9995、豊田店 0565-41-5616 です。','駐車場は安城店4台、豊田店6台あります。')
s=s.replace('Please call us about parking: Anjo 0566-98-9995, Toyota 0565-41-5616.','Parking: 4 cars at Anjo, 6 cars at Toyota.')
s=s.replace('পার্কিংয়ের জন্য ফোন করুন: আনজো 0566-98-9995, টয়োটা 0565-41-5616।','পার্কিং: আনজোতে ৪টা গাড়ি, টয়োটাতে ৬টা গাড়ির জায়গা আছে।')
s=s.replace('Telepon kami soal parkir: Anjo 0566-98-9995, Toyota 0565-41-5616.','Parkir: Anjo 4 mobil, Toyota 6 mobil.')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
