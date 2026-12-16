import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
for name in ['cancelbanners','daygate']:
    s=re.sub(r'<script>/\*'+name+r'\*/.*?</script>','',s,flags=re.S)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
