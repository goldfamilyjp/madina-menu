import re, pathlib
p = pathlib.Path('index.html')
s = p.read_text(encoding='utf-8')
s, n1 = re.subn(r'<span class="lunch-badge lunch-pop-badge">[^<]*YEAR ENDING.*?</span>', '', s, count=1)
assert n1 == 1, ('badge remove', n1)
old = "マディナ 年末オファー</div>'"
new = old + "\n+'<span class=\"lunch-badge lunch-pop-badge\">Limited Time Offer / 期間限定オファー</span>'"
assert s.count(old) == 1, ('jp title', s.count(old))
s = s.replace(old, new, 1)
oldcss = '.lunch-pop-badge{position:absolute;bottom:8px;left:8px;'
newcss = '.lunch-pop-badge{position:static;display:inline-block;justify-self:start;margin:3px 0 1px;'
assert s.count(oldcss) == 1, ('css', s.count(oldcss))
s = s.replace(oldcss, newcss, 1)
assert 'YEAR ENDING' not in s
assert 'Limited Time Offer / 期間限定オファー' in s
p.write_text(s, encoding='utf-8')
q = pathlib.Path('sw.js')
t = q.read_text(encoding='utf-8')
t2, n2 = re.subn(r'madina-menu-v(\d+)', lambda m: 'madina-menu-v' + str(int(m.group(1)) + 1), t, count=1)
assert n2 == 1, ('sw', n2)
q.write_text(t2, encoding='utf-8')
print('PATCH_OK badge moved off photo')
