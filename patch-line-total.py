import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
old = 'msgLines.push(isLine? "💰 ": "💰 *合計 / TOTAL（税込）: " + yen(t.total) + "*");'
new = 'msgLines.push(isLine? "💰 【合計 / TOTAL（税込）: " + yen(t.total) + "】" : "💰 *合計 / TOTAL（税込）: " + yen(t.total) + "*"); /* line-total-fix */'
assert s.count(old) == 1, s.count(old)
assert 'line-total-fix' not in s
s = s.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(s)
print('patched OK: LINE total line fixed')
