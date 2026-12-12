#!/usr/bin/env python3
import re, sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
m=re.search(r'<section id="cat-timesale".*?</section>\n', src, re.S)
assert m
card=m.group(0)
src=src.replace(card,'',1)
old='    <section class="popular" id="popular-section"'
assert src.count(old)==1
src=src.replace(old, card+old)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
