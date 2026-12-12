import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, "count %d for %s" % (c, old[:70])
    src = src.replace(old, new)

# 1) hero point + branch selector wording (no longer pickup-only)
rep('<span>店頭受け取りのみ / Pickup Only</span>',
    '<span>テイクアウト・店内飲食OK / Takeout &amp; Eat-in OK</span>')
rep('🏪 受け取り店舗（必須）<span class="en">SELECT PICKUP BRANCH — REQUIRED</span>',
    '🏪 ご利用店舗（必須）<span class="en">SELECT BRANCH — REQUIRED</span>')
rep('お受け取りになる店舗を必ず先にお選びください。<span class="bi-en">First, please choose the branch where you will pick up your order.</span>',
    'ご利用になる店舗を必ず先にお選びください。<span class="bi-en">First, please choose your branch.</span>')

# 2) cart: takeout / eat-in toggle + people stepper above pickup-time
rep('''          <div class="field">
            <label for="pickup-time">受け取り希望時間（必須）<span class="bi-en">Pickup Time — Required</span></label>''',
'''          <div class="field">
            <label>ご利用方法<span class="bi-en">Takeout or Eat-in</span></label>
            <div style="display:flex;gap:10px">
              <button type="button" id="mode-takeout" onclick="setOrderMode('takeout')" style="flex:1;padding:16px 8px;border-radius:14px;border:3px solid #0a7a42;background:#0a7a42;color:#fff;font-size:19px;font-weight:800;cursor:pointer;min-height:62px">🥡 テイクアウト<br><span style="font-size:15px">Takeout</span></button>
              <button type="button" id="mode-eatin" onclick="setOrderMode('eatin')" style="flex:1;padding:16px 8px;border-radius:14px;border:3px solid #0a7a42;background:#fff;color:#064d29;font-size:19px;font-weight:800;cursor:pointer;min-height:62px">🍽 店内飲食<br><span style="font-size:15px">Eat-in</span></button>
            </div>
            <div id="eatin-people-row" style="display:none;align-items:center;gap:12px;margin-top:12px">
              <span style="font-size:17px;font-weight:700">人数 / People</span>
              <button type="button" onclick="setEatInPeople(-1)" style="width:52px;height:52px;border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:12px;font-size:26px;font-weight:800;cursor:pointer">−</button>
              <span id="eatin-people-num" style="min-width:34px;text-align:center;font-size:22px;font-weight:800">2</span>
              <button type="button" onclick="setEatInPeople(1)" style="width:52px;height:52px;border:2px solid #0a7a42;background:#0a7a42;color:#fff;border-radius:12px;font-size:26px;font-weight:800;cursor:pointer">＋</button>
            </div>
            <p class="hint" id="eatin-hint" style="display:none">ご来店時間に合わせてお作りします。ナンはご来店後に焼きたてをお出しします。<br>We prepare for your arrival time; naan is baked fresh after you arrive.</p>
          </div>
          <div class="field">
            <label for="pickup-time" id="pickup-time-label">受け取り希望時間（必須）<span class="bi-en">Pickup Time — Required</span></label>''')

# 3) mode state + functions
rep('var orderChannel = "wa";',
'''var orderChannel = "wa";
      var orderMode = "takeout"; /* "takeout" | "eatin" */
      var eatInPeople = 2;
      function setOrderMode(m){
        orderMode = m;
        var tk = byId("mode-takeout"), ei = byId("mode-eatin");
        if (tk){ tk.style.background = m === "takeout" ? "#0a7a42" : "#fff"; tk.style.color = m === "takeout" ? "#fff" : "#064d29"; }
        if (ei){ ei.style.background = m === "eatin" ? "#0a7a42" : "#fff"; ei.style.color = m === "eatin" ? "#fff" : "#064d29"; }
        var row = byId("eatin-people-row"); if (row) row.style.display = m === "eatin" ? "flex" : "none";
        var hint = byId("eatin-hint"); if (hint) hint.style.display = m === "eatin" ? "block" : "none";
        var lab = byId("pickup-time-label");
        if (lab) lab.innerHTML = m === "eatin"
          ? 'ご来店希望時間（必須）<span class="bi-en">Arrival Time — Required</span>'
          : '受け取り希望時間（必須）<span class="bi-en">Pickup Time — Required</span>';
      }
      function setEatInPeople(d){
        eatInPeople = Math.max(1, Math.min(40, eatInPeople + d));
        var el = byId("eatin-people-num"); if (el) el.textContent = eatInPeople;
      }''')

# 4) ticket carries mode + people
rep('no: num, branchName: d.name, branchEn: d.en, pickupName: pk.name, pickupTime: pk.time, note: pk.note, channel: orderChannel,',
    'no: num, branchName: d.name, branchEn: d.en, pickupName: pk.name, pickupTime: pk.time, note: pk.note, channel: orderChannel, mode: orderMode, people: eatInPeople,')

# 5) WhatsApp/LINE message lines
rep('''          "店舗 / Branch: " + t.branchName + " (" + t.branchEn + ")",
          "日時 / Date: " + t.time,
          
          "受け取り希望 / Pickup time: " + (t.pickupTime || "―"),''',
'''          "店舗 / Branch: " + t.branchName + " (" + t.branchEn + ")",
          "日時 / Date: " + t.time,
          t.mode === "eatin" ? "🍽 店内飲食 / Eat-in（" + t.people + "名）" : "🥡 テイクアウト / Takeout",
          (t.mode === "eatin" ? "ご来店希望 / Arrival time: " : "受け取り希望 / Pickup time: ") + (t.pickupTime || "―"),''')
rep('msgLines.push("受け取り / Pickup: 店頭受け取りのみ");',
    'msgLines.push(t.mode === "eatin" ? "店内飲食 / Eat-in: ご来店時にお席へご案内します" : "受け取り / Pickup: 店頭受け取り");')

# 6) sheet save lines (unicode-escaped in source)
rep(r'''"\u53d7\u3051\u53d6\u308a Pickup: " + t.branchName + " " + (t.pickupTime || "")];''',
    r'''(t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df Eat-in (" + t.people + "\u540d): " : "\u53d7\u3051\u53d6\u308a Pickup: ") + t.branchName + " " + (t.pickupTime || "")];''')
rep(r'''params.set("entry.1424967474", "\u5e97\u982d\u53d7\u53d6\uff08" + t.branchName + "\uff09");''',
    r'''params.set("entry.1424967474", (t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df" : "\u5e97\u982d\u53d7\u53d6") + "\uff08" + t.branchName + "\uff09");''')
rep(r'''params.set("entry.974216843", t.branchName + " / \u53d7\u3051\u53d6\u308a " + (t.pickupTime || ""));''',
    r'''params.set("entry.974216843", t.branchName + " / " + (t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df " + t.people + "\u540d \u6765\u5e97 " : "\u53d7\u3051\u53d6\u308a ") + (t.pickupTime || ""));''')

open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
