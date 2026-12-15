import sys, re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
# move rules before FAQ_KEYS and guard empty norm
rules=re.search(r'  for \(var r = 0; r < VA_FAQ_RULES\.length; r\+\+\)\{\n.*?\n  \}\n',s,re.S)
assert rules
block=rules.group(0); s=s.replace(block,'',1)
s=s.replace('  for (var k = 0; k < FAQ_KEYS.length; k++){', block+'  for (var k = 0; k < FAQ_KEYS.length; k++){',1)
s=s.replace('if (nq.indexOf(norm(words[w])) >= 0 || q.indexOf(words[w]) >= 0)',
'if ((norm(words[w]) && nq.indexOf(norm(words[w])) >= 0) || q.indexOf(words[w]) >= 0)')
s=s.replace('  var lang = answerLang(q);',
'  q = q.replace(/মাটন বিরিয়ানি/g,"Mutton Biryani").replace(/চিকেন বিরিয়ানি/g,"Chicken Biryani").replace(/বাটার চিকেন/g,"Butter Chicken").replace(/বিরিয়ানি/g,"Biryani");\n  var lang = answerLang(q);',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
