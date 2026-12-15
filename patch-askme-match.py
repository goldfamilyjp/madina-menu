import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
old='''      if (toks.length && hit === toks.length) score = 50 + hit;'''
new='''      if (toks.length && hit === toks.length) score = 50 + hit;
      else if (hit > 0) score = 20 + hit;
      else {
        var qtoks = nq.split(" ").filter(function(t){ return t.length > 2; });
        qtoks.forEach(function(qt){ if (en.indexOf(qt) >= 0) score = Math.max(score, 30 + qt.length); });
      }'''
assert old in s; s=s.replace(old,new,1)
# Bengali aliases
s=s.replace('.replace(/বিরিয়ানি/g,"Biryani")',
'.replace(/বিরিয়ানি/g,"Biryani").replace(/চিজ/g,"Cheese").replace(/চকো/g,"Chocolate").replace(/চকলেট/g,"Chocolate").replace(/নান/g,"Nan").replace(/কারি/g,"Curry").replace(/চিকেন/g,"Chicken").replace(/মাটন/g,"Mutton").replace(/বিফ/g,"Beef")')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
