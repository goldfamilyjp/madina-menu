import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'VA_FAQ_RULES' not in s
rules='''var VA_FAQ_RULES=[
[/辛|spicy|ঝাল|pedas/i,"辛さは1〜5で選べます。注文時に辛さレベルを選んでください。おすすめは3、苦手な方は1〜2、辛いのが好きな方は4〜5をどうぞ。"],
[/甘|子供|こども|sweet|kids/i,"お子様には辛さ1がおすすめです。バターチキンやキッズカレーセットが人気です。"],
[/アレルギー|allergy/i,"アレルギーの方は注文前にスタッフへご相談ください。材料は各料理の説明に書いてあります。"],
[/ベジ|野菜だけ|vegetarian|vegan/i,"野菜カレーやダルなど、ベジタリアンメニューがあります。"],
[/豚|pork|アルコール|alcohol/i,"当店はハラールです。豚肉とアルコールは一切使っていません。"],
[/配達|デリバリー|delivery|宅配/i,"配達はUber Eatsでご注文いただけます。テイクアウトはこのメニューから直接注文できます。"],
[/駐車|parking/i,"駐車場はお店へお電話ください。安城店 0566-98-9995、豊田店 0565-41-5616 です。"],
[/何分|時間かかる|how long/i,"通常15〜25分ほどです。お急ぎの方は事前にご注文ください。"],
[/量|多い|portion/i,"量は普通盛りです。たくさん食べたい方はビリヤニやセットがおすすめです。"],
[/おすすめ|人気|recommend|popular/i,"人気はマトンカッチビリヤニ、バターチキン、チキンビリヤニです。Popularの28品をご覧ください。"],
[/支払|カード|pay|card/i,"お支払い方法は店頭でご確認ください。"],
[/宴会|party/i,"宴会はお一人様2,000円のビュッフェ、またはご予算に合わせてご用意します。お電話ください。"]
];
'''
s=s.replace('function ask(q){', rules+'function ask(q){',1)
old='''  var fb = {"en":"Sorry'''
new='''  for (var r = 0; r < VA_FAQ_RULES.length; r++){
    if (VA_FAQ_RULES[r][0].test(q)){ vaAnswer.textContent = VA_FAQ_RULES[r][1]; speakFallback(VA_FAQ_RULES[r][1], "ja"); return; }
  }
  var fb = {"en":"Sorry'''
assert old in s; s=s.replace(old,new,1)
# item + spice combo
old2='''    vaAnswer.textContent = answerLine(VA_ITEMS[best], lang);'''
new2='''    vaAnswer.textContent = answerLine(VA_ITEMS[best], lang) + (/辛|spicy|ঝাল|pedas/i.test(q) ? " 辛さは1〜5で選べます。" : "");'''
assert old2 in s; s=s.replace(old2,new2,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
