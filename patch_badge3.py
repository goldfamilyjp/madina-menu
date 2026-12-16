import re, pathlib
p = pathlib.Path('index.html')
s = p.read_text(encoding='utf-8')
old = 'justify-self:start;margin:3px 0 1px;background:#b3001b;color:#fff;font-size:11px;font-weight:800;letter-spacing:.04em;padding:4px 9px;'
new = 'justify-self:start;margin:3px 0 1px;white-space:nowrap;background:#b3001b;color:#fff;font-size:10px;font-weight:800;letter-spacing:0;padding:4px 8px;'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new, 1)
assert 'Limited Time Offer / 期間限定オファー' in s
p.write_text(s, encoding='utf-8')
q = pathlib.Path('sw.js')
t = q.read_text(encoding='utf-8')
t2, n = re.subn(r'madina-menu-v(\d+)', lambda m: 'madina-menu-v' + str(int(m.group(1)) + 1), t, count=1)
assert n == 1
q.write_text(t2, encoding='utf-8')
print('PATCH_OK badge one line')
