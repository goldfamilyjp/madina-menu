/* Madina Favorite heart v3 — heart on photo corner, never over name — Ali 2026-12-22 */
(function(){
'use strict';
var KEY='madinaFavoritesV1';
function load(){try{var a=JSON.parse(localStorage.getItem(KEY)||'[]');return Array.isArray(a)?a.filter(function(x){return typeof x==='string'}):[]}catch(e){return[]}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(favs))}catch(e){}}
var favs=load();
var style=document.createElement('style');
style.textContent=[
'.dish,.pop-card{position:relative!important}',
'.fav-photo-wrap{position:relative;flex:none;line-height:0}',
'.pop-photo,.dish-photo{position:relative}',
'.fav-heart{position:absolute;top:6px;right:6px;z-index:30;width:44px;height:44px;padding:0;border-radius:50%;border:2.5px solid #fff;background:rgba(255,255,255,.95);color:#c9a0b4;font-size:25px;line-height:1;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;-webkit-tap-highlight-color:transparent}',
'.fav-heart.on{color:#e91e63;background:#fff0f5}',
'.fav-heart:active{transform:scale(.92)}',
'#favorites-section{display:none;margin:18px auto;max-width:1200px;padding:0 12px}',
'#favorites-section.show{display:block}',
'.fav-head{background:linear-gradient(135deg,#c2185b,#e91e63);color:#fff;border-radius:18px;padding:14px 18px;font-size:26px;font-weight:900;box-shadow:0 6px 18px rgba(194,24,91,.35)}',
'.fav-head small{display:block;font-size:14px;letter-spacing:2px}',
'.fav-strip{display:flex;gap:12px;overflow-x:auto;padding:14px 2px;-webkit-overflow-scrolling:touch}',
'.fav-item{flex:0 0 190px;background:#fff;border:3px solid #f8bbd0;border-radius:18px;overflow:hidden;box-shadow:0 5px 16px rgba(0,0,0,.14);position:relative}',
'.fav-item img{width:100%;height:120px;object-fit:cover;display:block;background:#eee}',
'.fav-item .fav-name{font-weight:900;font-size:16px;line-height:1.25;padding:10px 10px 4px;min-height:42px}',
'.fav-item .fav-price{font-weight:900;color:#0a7a42;padding:0 10px 8px;font-size:17px}',
'.fav-add{width:calc(100% - 20px);margin:0 10px 12px;padding:13px;border:0;border-radius:13px;background:linear-gradient(180deg,#66bb6a,#1a7f37);color:#fff;font-size:17px;font-weight:900;cursor:pointer}',
'.fav-remove{position:absolute;top:6px;right:6px;width:44px;height:44px;border-radius:50%;border:3px solid #fff;background:#fff0f5;color:#e91e63;font-size:25px;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.3)}',
'@media(max-width:600px){.fav-heart{width:44px;height:44px;font-size:25px}.fav-head{font-size:23px}}'
].join('');
document.head.appendChild(style);

function cardId(card){
  var id=card.id||'';
  if(id.indexOf('pop-dish-')===0)return id.slice(9);
  if(id.indexOf('dish-')===0)return id.slice(5);
  var b=card.querySelector('[onclick*="changeQty"]');
  if(b){var m=(b.getAttribute('onclick')||'').match(/changeQty\(['\"]([^'\"]+)['\"]/);if(m)return m[1];}
  return '';
}
function info(id){
  var card=document.getElementById('dish-'+id)||document.getElementById('pop-dish-'+id);
  if(!card)return null;
  var nameEl=card.querySelector('.dish-name,.pop-jp,.dish-en,.pop-en');
  var priceEl=card.querySelector('.price');
  var img=card.querySelector('img');
  return {id:id,name:nameEl?nameEl.textContent.trim():id,price:priceEl?priceEl.textContent.trim():'',img:img?(img.getAttribute('src')||''):''};
}
var section=document.createElement('section');
section.id='favorites-section';
section.setAttribute('aria-label','お気に入り / Favorites');
section.innerHTML='<div class="fav-head">❤️ お気に入り<small>MY FAVORITES</small></div><div class="fav-strip"></div>';
var popular=document.getElementById('popular-section');
if(popular&&popular.parentNode)popular.parentNode.insertBefore(section,popular);
else document.body.insertBefore(section,document.body.firstChild);

function render(){
  document.querySelectorAll('.fav-heart').forEach(function(h){
    var on=favs.indexOf(h.dataset.favId)>=0;
    h.classList.toggle('on',on);
    h.textContent=on?'♥':'♡';
    h.setAttribute('aria-pressed',on?'true':'false');
    h.setAttribute('aria-label',on?'お気に入りから外す / Remove favorite':'お気に入りに追加 / Add favorite');
  });
  var strip=section.querySelector('.fav-strip');
  strip.innerHTML='';
  var shown=0;
  favs.forEach(function(id){
    var d=info(id); if(!d)return; shown++;
    var item=document.createElement('div');item.className='fav-item';
    if(d.img){var im=document.createElement('img');im.src=d.img;im.alt=d.name;im.loading='lazy';item.appendChild(im);}
    var rm=document.createElement('button');rm.type='button';rm.className='fav-remove';rm.textContent='♥';rm.setAttribute('aria-label','お気に入りから外す / Remove favorite');
    rm.addEventListener('click',function(){toggle(id);});
    item.appendChild(rm);
    var nm=document.createElement('div');nm.className='fav-name';nm.textContent=d.name;item.appendChild(nm);
    var pr=document.createElement('div');pr.className='fav-price';pr.textContent=d.price;item.appendChild(pr);
    var add=document.createElement('button');add.type='button';add.className='fav-add';add.textContent='追加 / Add';
    add.addEventListener('click',function(){if(typeof window.changeQty==='function')window.changeQty(id,1);});
    item.appendChild(add);
    strip.appendChild(item);
  });
  section.classList.toggle('show',shown>0);
}
function toggle(id){
  var i=favs.indexOf(id);
  if(i>=0)favs.splice(i,1);else favs.unshift(id);
  save();render();
}
function attach(){
  document.querySelectorAll('article.dish,article.pop-card').forEach(function(card){
    if(card.querySelector('.fav-heart'))return;
    var id=cardId(card); if(!id)return;
    var h=document.createElement('button');
    h.type='button';h.className='fav-heart';h.dataset.favId=id;h.textContent='♡';
    h.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();toggle(id);});
    /* Anchor to the PHOTO corner — never over the dish name */
    var photo=card.querySelector(':scope > .pop-photo,:scope > .dish-photo');
    if(photo){photo.appendChild(h);return;}
    var img=card.querySelector(':scope > img');
    if(img){
      var wrap=document.createElement('div');wrap.className='fav-photo-wrap';
      img.parentNode.insertBefore(wrap,img);wrap.appendChild(img);wrap.appendChild(h);return;
    }
    card.appendChild(h);
  });
  render();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',attach);else attach();
/* Cards may be re-rendered by search/category code */
var obs=new MutationObserver(function(){obs.disconnect();attach();obs.observe(document.body,{childList:true,subtree:true});});
obs.observe(document.body,{childList:true,subtree:true});
})();
