import sys, json
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
rule='[/礼拝|マスジド|prayer|namaz|নামাজ|sholat/i,{ja:"安城店は礼拝時間に15〜20分ほど一時的に閉まることがあります。",en:"Anjo shop may close temporarily for 15-20 minutes at prayer time.",bn:"আনজো দোকান নামাজের সময় ১৫-২০ মিনিট সাময়িক বন্ধ থাকতে পারে।",id:"Toko Anjo bisa tutup sementara 15-20 menit saat waktu sholat."}],\n'
s=s.replace('var VA_FAQ_RULES=[\n','var VA_FAQ_RULES=[\n'+rule,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
