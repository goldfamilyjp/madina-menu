#!/usr/bin/env python3
"""Clear SVG icons: cloche (eat-in) and shopping bag (takeout) instead of emoji."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
cloche = '<svg width="56" height="42" viewBox="0 0 56 42" style="vertical-align:middle"><rect x="2" y="8" width="5" height="18" rx="2" fill="#064d29"/><rect x="2" y="24" width="13" height="5" rx="2" fill="#0a7a42"/><rect x="4" y="29" width="4" height="11" fill="#064d29"/><rect x="11" y="29" width="4" height="11" fill="#064d29"/><rect x="49" y="8" width="5" height="18" rx="2" fill="#064d29"/><rect x="41" y="24" width="13" height="5" rx="2" fill="#0a7a42"/><rect x="41" y="29" width="4" height="11" fill="#064d29"/><rect x="48" y="29" width="4" height="11" fill="#064d29"/><rect x="17" y="18" width="22" height="5" rx="2" fill="#064d29"/><rect x="25.5" y="23" width="5" height="15" fill="#064d29"/><rect x="20" y="37" width="16" height="3.5" rx="1.7" fill="#064d29"/><path d="M21 18 a7 5 0 0 1 14 0 Z" fill="#f0c040"/></svg>'
bag = ('<svg width="40" height="40" viewBox="0 0 40 40" style="vertical-align:middle">'
 '<path d="M13 13 a7 7 0 0 1 14 0" fill="none" stroke="#8a5200" stroke-width="3.4"/>'
 '<path d="M7 13 h26 l-2.4 23 a3 3 0 0 1 -3 2.6 H12.4 a3 3 0 0 1 -3 -2.6 Z" fill="#e08a00"/>'
 '<circle cx="14" cy="17" r="2.2" fill="#fff"/><circle cx="26" cy="17" r="2.2" fill="#fff"/></svg>')
old1='<span style="font-size:28px">🪑🍽</span> Eat-in'
new1=cloche+' Eat-in'
assert src.count(old1)==1, src.count(old1)
src=src.replace(old1,new1)
old2='<span style="font-size:28px">🥡</span> Takeout'
new2=bag+' Takeout'
assert src.count(old2)==1, src.count(old2)
src=src.replace(old2,new2)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
