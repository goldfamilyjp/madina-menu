import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
old='''        if (!confirm("カートを空にしますか？ / Clear your cart?")) return;'''
new='''        var b = byId("cart-cancel-fix");
        if (b && !b.dataset.armed){ b.dataset.armed = "1"; b.textContent = "本当に空にしますか？もう一度タップ / Tap again to clear"; setTimeout(function(){ delete b.dataset.armed; b.textContent = "✕ カートをキャンセル / Cancel Cart"; }, 4000); return; }'''
assert old in s; s=s.replace(old,new,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
