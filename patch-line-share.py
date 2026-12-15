#!/usr/bin/env python3
# LINE: prefilled share URL — customer picks Madina chat, text ready, SEND (Ali 2026-12-15)
import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
old = """          : isLine
          ? LINE_URL"""
new = """          : isLine
          ? "https://line.me/R/share?text=" + encodeURIComponent(lastOrderText)"""
assert old in src; src = src.replace(old, new, 1)
# update LINE instruction texts: no paste needed
src = src.replace("LINEが開きました。注文内容はコピー済みです — LINEのトークに貼り付けて「送信」を押すと、注文が店舗に届きます<br>LINE has opened and your order text is copied — paste it into the LINE chat and press Send, and the shop receives it.",
"LINEが開きました。Madinaのトークを選ぶと注文内容が入っています — 「送信」を押すと注文が店舗に届きます<br>LINE has opened — choose the Madina chat, your order text is already filled in, press Send.")
src = src.replace("✓ LINEが開きました（注文内容はコピー済みです）","✓ LINEが開きました（注文内容入力済み）")
src = src.replace("LINE IS OPEN — YOUR ORDER TEXT IS COPIED","LINE IS OPEN — ORDER TEXT FILLED IN")
src = src.replace("LINEのトーク画面に注文内容を<strong>貼り付けて「送信」</strong>を押すと、注文が店舗に届きます。",
"Madinaのトークを選んで<strong>「送信」</strong>を押すと、注文が店舗に届きます。")
src = src.replace("<strong>Paste</strong> your order text into the LINE chat and press <strong>Send</strong> — the shop receives your order.",
"Choose the Madina chat and press <strong>Send</strong> — the shop receives your order.")
open(path, 'w', encoding='utf-8').write(src)
print('patched OK')
