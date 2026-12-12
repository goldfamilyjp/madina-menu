import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, "count %d for %s" % (c, old[:70])
    src = src.replace(old, new)

# split state + helpers (after eatInPeople decl)
rep('      var eatInPeople = 2;',
'''      var eatInPeople = 2;
      var lineEat = {}; /* cart key -> eat-in qty (rest is takeout) */
      function eatQty(key){
        var q = cart[key] || 0;
        var e = lineEat[key];
        if (e === undefined) e = orderMode === "eatin" ? q : 0;
        return Math.max(0, Math.min(q, e));
      }
      function setLineEat(key, d){
        lineEat[key] = Math.max(0, Math.min(cart[key] || 0, eatQty(key) + d));
        renderCartLines();
      }
      function derivedMode(){
        var eat = 0, take = 0;
        cartKeys().forEach(function(k){ var e = eatQty(k); eat += e; take += (cart[k] || 0) - e; });
        return eat > 0 && take > 0 ? "both" : (eat > 0 ? "eatin" : "takeout");
      }''')

# mode buttons = presets for all lines
rep('''      function setOrderMode(m){
        orderMode = m;''',
'''      function setOrderMode(m){
        orderMode = m;
        if (m !== "both") cartKeys().forEach(function(k){ lineEat[k] = m === "eatin" ? (cart[k] || 0) : 0; });
        if (byId("cart-lines")) renderCartLines();''')

# both hint: touch, no writing needed
rep('下のメッセージ欄に内訳をお書きください。例：ビリヤニ2つ店内、2つテイクアウト<br>Please write the split in the message box below. e.g. 2 biryani eat-in, 2 takeout',
    '各料理の下の 🍽／🥡 ボタンで、店内とテイクアウトの数をタップで分けてください。書く必要はありません。<br>Tap the 🍽 / 🥡 buttons under each dish to split eat-in and takeout. No writing needed.')

# cart line split row
rep('''              + "</div>"
              + '<span class="mini-stepper">''',
'''              + '<div style="display:flex;align-items:center;gap:8px;margin-top:8px;flex-wrap:wrap">'
              + '<span style="font-size:15px;font-weight:800;color:#064d29">🍽 店内</span>'
              + '<button onclick="setLineEat(\\'' + key + '\\',-1)" style="width:44px;height:44px;border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:10px;font-size:22px;font-weight:800;cursor:pointer">−</button>'
              + '<span style="min-width:26px;text-align:center;font-size:19px;font-weight:800">' + eatQty(key) + '</span>'
              + '<button onclick="setLineEat(\\'' + key + '\\',1)" style="width:44px;height:44px;border:2px solid #0a7a42;background:#0a7a42;color:#fff;border-radius:10px;font-size:22px;font-weight:800;cursor:pointer">＋</button>'
              + '<span style="font-size:15px;font-weight:800;color:#555">🥡 テイクアウト ' + (cart[key] - eatQty(key)) + '</span></div>'
              + "</div>"
              + '<span class="mini-stepper">''')

# ticket lines carry split; mode derived from split
rep('return { jp: m.jp, en: m.en, unit: m.price, qty: cart[key], amt: m.price * cart[key], spice: p.spice };',
    'return { jp: m.jp, en: m.en, unit: m.price, qty: cart[key], amt: m.price * cart[key], spice: p.spice, eat: eatQty(key), take: cart[key] - eatQty(key) };')
rep('channel: orderChannel, mode: orderMode, people: eatInPeople,',
    'channel: orderChannel, mode: derivedMode(), people: eatInPeople,')

# message item annotation
rep('''          msgLines.push((i + 1) + ". " + l.en + "（" + l.jp + "） " + yen(l.unit) + " × " + l.qty + " = " + yen(l.amt)
            + (l.spice ? " ・ 辛さ / Spice: " + spiceLabel(l.spice) : ""));''',
'''          msgLines.push((i + 1) + ". " + l.en + "（" + l.jp + "） " + yen(l.unit) + " × " + l.qty + " = " + yen(l.amt)
            + (l.eat > 0 && l.take > 0 ? " 【🍽店内×" + l.eat + " / 🥡テイクアウト×" + l.take + "】" : "")
            + (l.spice ? " ・ 辛さ / Spice: " + spiceLabel(l.spice) : ""));''')

# sheet item annotation
rep(r'''lines.push(l.en + "\uff08" + l.jp + "\uff09 \u00d7 " + l.qty + " \u2014 " + yen(l.amt) + (l.spice ? " [" + spiceLabel(l.spice) + "]" : ""));''',
    r'''lines.push(l.en + "\uff08" + l.jp + "\uff09 \u00d7 " + l.qty + " \u2014 " + yen(l.amt) + (l.eat > 0 && l.take > 0 ? " [\u5e97\u5185\u00d7" + l.eat + " / \u30c6\u30a4\u30af\u30a2\u30a6\u30c8\u00d7" + l.take + "]" : "") + (l.spice ? " [" + spiceLabel(l.spice) + "]" : ""));''')

open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
