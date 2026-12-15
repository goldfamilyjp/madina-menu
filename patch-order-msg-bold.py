#!/usr/bin/env python3
# Bold ticket no / item names / total in WhatsApp order message (Ali 2026-12-15)
import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
old1 = '"注文番号 / Order No: " + t.no,'
new1 = '(isLine? "🧾 ": "🧾 *注文番号 / Order No: " + t.no + "*"),'
assert old1 in src; src = src.replace(old1, new1, 1)
old2 = ''' msgLines.push((i + 1) + ". " + l.en + "（" + l.jp + "） " + yen(l.unit) + " × " + l.qty + " = " + yen(l.amt)'''
new2 = ''' msgLines.push((isLine? "▶ ": "*▶ ") + (i + 1) + ". " + l.en + " × " + l.qty + (isLine? "": "*") + "\\n　　" + l.jp + " " + yen(l.unit) + " × " + l.qty + " = " + yen(l.amt)'''
assert old2 in src; src = src.replace(old2, new2, 1)
old3 = 'msgLines.push("合計 / TOTAL（税込）: " + yen(t.total));'
new3 = 'msgLines.push(isLine? "💰 ": "💰 *合計 / TOTAL（税込）: " + yen(t.total) + "*");'
assert old3 in src; src = src.replace(old3, new3, 1)
open(path, 'w', encoding='utf-8').write(src)
print('patched OK')
