import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
old='''    playClip("item-" + pad2(best) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[best], lang), lang);'''
new='''    if (/辛|spicy|ঝাল|pedas/i.test(q)) { speakFallback(vaAnswer.textContent, lang); } else { playClip("item-" + pad2(best) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[best], lang), lang); }'''
assert old in s; s=s.replace(old,new,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
