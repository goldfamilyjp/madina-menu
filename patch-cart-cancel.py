import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'cart-cancel-fix' not in s
s=s.replace('<h2>ご注文内容 / Your Order</h2>',
'<h2>ご注文内容 / Your Order</h2><button type="button" id="cart-cancel-fix" onclick="cancelCart()" style="display:block;width:100%;margin:8px 0;padding:13px;border:2px solid #c0392b;border-radius:12px;background:#fff;color:#c0392b;font-size:17px;font-weight:800;cursor:pointer">✕ カートをキャンセル / Cancel Cart</button>',1)
s=s.replace('function closeCart(){',
'''function cancelCart(){
        if (!confirm("カートを空にしますか？ / Clear your cart?")) return;
        cart = {}; cartOrder = [];
        renderCartLines(); syncCartBar(); closeCart();
      }
      function closeCart(){''',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
