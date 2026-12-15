#!/usr/bin/env python3
# Animated popup: pulsing SEND button + bouncing arrow (Ali 2026-12-15)
import sys, re
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
# remove v1 sendwarn script if present
src = re.sub(r'<script>/\*sendwarn\*/.*?</script>\n?', '', src, flags=re.S)
script = """<script>/*sendwarn2*/
(function(){
  var orig = window.placeOrder;
  if (typeof orig !== 'function') return;
  var style = document.createElement('style');
  style.textContent =
    '@keyframes swPulse{0%{transform:scale(1);box-shadow:0 0 0 0 rgba(37,211,102,.7)}70%{transform:scale(1.12);box-shadow:0 0 0 26px rgba(37,211,102,0)}100%{transform:scale(1);box-shadow:0 0 0 0 rgba(37,211,102,0)}}' +
    '@keyframes swBounce{0%,100%{transform:translateY(0)}50%{transform:translateY(14px)}}' +
    '@keyframes swBlink{0%,100%{opacity:1}50%{opacity:.35}}';
  document.head.appendChild(style);
  function showModal(done){
    var ov = document.createElement('div');
    ov.style.cssText = 'position:fixed;inset:0;z-index:200000;background:rgba(0,0,0,.72);display:flex;align-items:center;justify-content:center;padding:20px';
    ov.innerHTML =
      '<div style="background:#fff;border-radius:22px;max-width:480px;width:100%;padding:28px 24px;text-align:center;box-shadow:0 18px 50px rgba(0,0,0,.4)">' +
      '<div style="font-size:54px;animation:swBlink 1s infinite">⚠️</div>' +
      '<div style="font-size:24px;font-weight:900;color:#c62828;line-height:1.45;margin:8px 0">送信ボタンを押すまで<br>注文は確定しません！</div>' +
      '<div style="font-size:17px;font-weight:700;line-height:1.5;color:#222">このあと WhatsApp / LINE が開きます。<br>下のボタンのように「送信」を押してください。</div>' +
      '<div style="font-size:44px;margin:10px 0 2px;animation:swBounce .8s infinite">👇</div>' +
      '<div style="display:inline-block;background:#25D366;color:#fff;font-size:26px;font-weight:900;padding:16px 44px;border-radius:999px;animation:swPulse 1.1s infinite">➤ 送信 / SEND</div>' +
      '<div style="font-size:15px;font-weight:700;line-height:1.5;color:#444;margin-top:16px">Your order is NOT confirmed until you press SEND in WhatsApp / LINE!<br>Tekan tombol KIRIM — pesanan belum terkonfirmasi sebelum terkirim!</div>' +
      '<button id="sw-ok" type="button" style="margin-top:22px;width:100%;background:#0b5e34;color:#fff;border:none;font-size:21px;font-weight:900;padding:18px;border-radius:14px;cursor:pointer">わかりました / OK — 注文へ進む</button>' +
      '<button id="sw-cancel" type="button" style="margin-top:10px;width:100%;background:#eee;color:#333;border:none;font-size:16px;font-weight:700;padding:13px;border-radius:14px;cursor:pointer">キャンセル / Cancel</button>' +
      '</div>';
    document.body.appendChild(ov);
    ov.querySelector('#sw-ok').onclick = function(){ ov.remove(); done(true); };
    ov.querySelector('#sw-cancel').onclick = function(){ ov.remove(); done(false); };
  }
  window.placeOrder = function(){
    showModal(function(ok){ if (ok) orig(); });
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
if '/*sendwarn2*/' not in src:
    src = src.replace('</body>', script + '</body>', 1)
open(path, 'w', encoding='utf-8').write(src)
print('patched OK')
