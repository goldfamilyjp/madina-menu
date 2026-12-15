import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'search-suggest-fix' not in s
block='''<style id="search-suggest-fix">
.find-wrap{position:relative}
#dish-suggest{position:absolute;left:18px;right:18px;top:100%;z-index:60;background:#fff;border:2px solid #0a7a42;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.22);max-height:300px;overflow-y:auto;display:none}
#dish-suggest button{display:flex;justify-content:space-between;width:100%;padding:12px 16px;border:0;border-bottom:1px solid #e2f7e9;background:#fff;font-size:16px;font-weight:600;color:#064d29;text-align:left;cursor:pointer}
#dish-suggest button:active{background:#e2f7e9}
</style>
<script id="search-suggest-js">
(function(){
  var inp=document.getElementById('dish-search'); if(!inp) return;
  var box=document.createElement('div'); box.id='dish-suggest';
  inp.closest('.find-wrap').appendChild(box);
  function hide(){ box.style.display='none'; }
  inp.addEventListener('input',function(){
    var q=inp.value.trim().toLowerCase();
    if(!q || typeof VA_ITEMS==='undefined'){ hide(); return; }
    var hits=VA_ITEMS.filter(function(it){ return it[0].toLowerCase().indexOf(q)>=0 || (it[1]&&it[1].indexOf(inp.value.trim())>=0); }).slice(0,10);
    if(!hits.length){ hide(); return; }
    box.innerHTML='';
    hits.forEach(function(it){
      var b=document.createElement('button'); b.type='button';
      b.innerHTML='<span>'+it[1]+' / '+it[0]+'</span><span>'+it[2]+'円</span>';
      b.addEventListener('click',function(){ inp.value=it[0]; hide(); inp.dispatchEvent(new Event('input',{bubbles:true})); inp.dispatchEvent(new Event('change',{bubbles:true})); });
      box.appendChild(b);
    });
    box.style.display='block';
  });
  document.addEventListener('click',function(e){ if(!box.contains(e.target)&&e.target!==inp) hide(); });
})();
</script>'''
s=s.replace('</body>',block+'</body>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
