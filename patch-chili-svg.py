import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
svg='<svg class="chili-svg" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M16.5 3.5c.8-1.2 2.4-1.7 3.8-1.2-.5 1.2-1.6 2-3 2.2C19 6 20 8.4 19.3 11 17.9 16.4 12 21 5.6 21.6c-1 .1-1.6-1.1-.9-1.9C8.6 15.4 13 11 15.2 6.4c.4-.9.8-1.9 1.3-2.9z" fill="#d92323"/><path d="M16.5 3.5c1.2-.6 2.7-.5 3.9.3-1 .9-2.4 1.1-3.7.7z" fill="#1a7a33"/></svg>'
s=re.sub(r'(<span class="sp-peppers">)(🌶+)(</span>)',lambda m:m.group(1)+svg*len(m.group(2))+m.group(3),s)
s=s.replace('chilies += "🌶";','chilies += '+repr(svg)+';')
css='<style id="chili-svg-fix">.chili-svg{vertical-align:-4px;margin-right:1px}@media(min-width:1024px){.chili-svg{width:30px;height:30px}}</style>'
assert 'chili-svg-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK',s.count('chili-svg'))
