#!/usr/bin/env python3
# Popup warning: order is NOT confirmed until customer presses SEND in WhatsApp/LINE (Ali 2026-12-15)
import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
script = """<script>/*sendwarn*/
(function(){
  var orig = window.placeOrder;
  if (typeof orig !== 'function') return;
  window.placeOrder = function(){
    var ok = confirm(
      "⚠️ 大切なお知らせ / IMPORTANT\\n\\n" +
      "このあと WhatsApp / LINE が開きます。\\n" +
      "必ず「送信」ボタンを押してください。\\n" +
      "送信しないと注文は確定しません！\\n\\n" +
      "WhatsApp / LINE will open next.\\n" +
      "Please press the SEND button there.\\n" +
      "Your order is NOT confirmed until you send the message!\\n\\n" +
      "WhatsApp / LINE akan terbuka. Tekan tombol KIRIM — pesanan belum terkonfirmasi sebelum terkirim!"
    );
    if (ok) orig();
  };
  setInterval(function(){
    var t = document.getElementById('ticket');
    if (t && t.innerHTML && t.innerHTML.indexOf('注文番号') >= 0 && !document.getElementById('sendwarn-banner')) {
      var b = document.createElement('div');
      b.id = 'sendwarn-banner';
      b.style.cssText = 'background:#c62828;color:#fff;font-weight:900;font-size:19px;line-height:1.5;padding:16px;border-radius:14px;margin:0 0 14px;text-align:center';
      b.innerHTML = '⚠️ WhatsApp / LINEで「送信」を押すまで注文は確定しません！<br>Your order is NOT confirmed until you press SEND in WhatsApp / LINE!';
      t.insertBefore(b, t.firstChild);
    }
  }, 500);
})();
</script>
"""
if '/*sendwarn*/' not in src:
    src = src.replace('</body>', script + '</body>', 1)
    open(path, 'w', encoding='utf-8').write(src)
    print('patched OK')
else:
    print('already patched')
