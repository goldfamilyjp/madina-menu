#!/usr/bin/env python3
# SEND button itself is the action (Ali 2026-12-15): remove separate OK, pulsing SEND proceeds
import sys, re
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
old_send = """'<div style="display:inline-block;background:#25D366;color:#fff;font-size:26px;font-weight:900;padding:16px 44px;border-radius:999px;animation:swPulse 1.1s infinite">➤ 送信 / SEND</div>' +"""
new_send = """'<button id="sw-ok" type="button" style="display:inline-block;background:#25D366;color:#fff;border:none;font-size:26px;font-weight:900;padding:18px 48px;border-radius:999px;cursor:pointer;animation:swPulse 1.1s infinite">➤ 送信 / SEND</button>' +"""
assert old_send in src, 'send div not found'
src = src.replace(old_send, new_send, 1)
old_ok = """'<button id="sw-ok" type="button" style="margin-top:22px;width:100%;background:#0b5e34;color:#fff;border:none;font-size:21px;font-weight:900;padding:18px;border-radius:14px;cursor:pointer">わかりました / OK — 注文へ進む</button>' +"""
assert old_ok in src, 'ok button not found'
src = src.replace(old_ok, '', 1)
# hint text under send
src = src.replace('margin-top:16px">Your order is NOT confirmed',
                  'margin-top:20px">👆 上の送信ボタンを押して進んでください<br>Your order is NOT confirmed', 1)
open(path, 'w', encoding='utf-8').write(src)
print('patched OK')
