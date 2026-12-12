import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, "count %d for %s" % (c, old[:70])
    src = src.replace(old, new)

# third button
rep('''              <button type="button" id="mode-eatin" onclick="setOrderMode('eatin')" style="flex:1;padding:16px 8px;border-radius:14px;border:3px solid #0a7a42;background:#fff;color:#064d29;font-size:19px;font-weight:800;cursor:pointer;min-height:62px">🍽 店内飲食<br><span style="font-size:15px">Eat-in</span></button>
            </div>''',
'''              <button type="button" id="mode-eatin" onclick="setOrderMode('eatin')" style="flex:1;padding:16px 4px;border-radius:14px;border:3px solid #0a7a42;background:#fff;color:#064d29;font-size:18px;font-weight:800;cursor:pointer;min-height:62px">🍽 店内飲食<br><span style="font-size:14px">Eat-in</span></button>
              <button type="button" id="mode-both" onclick="setOrderMode('both')" style="flex:1;padding:16px 4px;border-radius:14px;border:3px solid #0a7a42;background:#fff;color:#064d29;font-size:18px;font-weight:800;cursor:pointer;min-height:62px">🍽🥡 両方<br><span style="font-size:14px">Both</span></button>
            </div>
            <p class="hint" id="both-hint" style="display:none">下のメッセージ欄に内訳をお書きください。例：ビリヤニ2つ店内、2つテイクアウト<br>Please write the split in the message box below. e.g. 2 biryani eat-in, 2 takeout</p>''')
rep('style="flex:1;padding:16px 8px;border-radius:14px;border:3px solid #0a7a42;background:#0a7a42;color:#fff;font-size:19px',
    'style="flex:1;padding:16px 4px;border-radius:14px;border:3px solid #0a7a42;background:#0a7a42;color:#fff;font-size:18px')
rep('🥡 テイクアウト<br><span style="font-size:15px">Takeout</span>',
    '🥡 テイクアウト<br><span style="font-size:14px">Takeout</span>')

# setOrderMode handles both
rep('''        var tk = byId("mode-takeout"), ei = byId("mode-eatin");
        if (tk){ tk.style.background = m === "takeout" ? "#0a7a42" : "#fff"; tk.style.color = m === "takeout" ? "#fff" : "#064d29"; }
        if (ei){ ei.style.background = m === "eatin" ? "#0a7a42" : "#fff"; ei.style.color = m === "eatin" ? "#fff" : "#064d29"; }
        var row = byId("eatin-people-row"); if (row) row.style.display = m === "eatin" ? "flex" : "none";
        var hint = byId("eatin-hint"); if (hint) hint.style.display = m === "eatin" ? "block" : "none";
        var lab = byId("pickup-time-label");
        if (lab) lab.innerHTML = m === "eatin"''',
'''        ["takeout", "eatin", "both"].forEach(function(k){
          var b = byId("mode-" + k);
          if (b){ b.style.background = m === k ? "#0a7a42" : "#fff"; b.style.color = m === k ? "#fff" : "#064d29"; }
        });
        var row = byId("eatin-people-row"); if (row) row.style.display = m !== "takeout" ? "flex" : "none";
        var hint = byId("eatin-hint"); if (hint) hint.style.display = m !== "takeout" ? "block" : "none";
        var bh = byId("both-hint"); if (bh) bh.style.display = m === "both" ? "block" : "none";
        var lab = byId("pickup-time-label");
        if (lab) lab.innerHTML = m !== "takeout"''')

# message lines
rep('t.mode === "eatin" ? "🍽 店内飲食 / Eat-in（" + t.people + "名）" : "🥡 テイクアウト / Takeout",',
    't.mode === "both" ? "🍽🥡 店内＋テイクアウト / Eat-in + Takeout（" + t.people + "名）" : (t.mode === "eatin" ? "🍽 店内飲食 / Eat-in（" + t.people + "名）" : "🥡 テイクアウト / Takeout"),')
rep('(t.mode === "eatin" ? "ご来店希望 / Arrival time: " : "受け取り希望 / Pickup time: ")',
    '(t.mode !== "takeout" ? "ご来店希望 / Arrival time: " : "受け取り希望 / Pickup time: ")')
rep('msgLines.push(t.mode === "eatin" ? "店内飲食 / Eat-in: ご来店時にお席へご案内します" : "受け取り / Pickup: 店頭受け取り");',
    'msgLines.push(t.mode === "both" ? "店内＋テイクアウト / Eat-in + Takeout: 内訳はメッセージ欄をご確認ください" : (t.mode === "eatin" ? "店内飲食 / Eat-in: ご来店時にお席へご案内します" : "受け取り / Pickup: 店頭受け取り"));')

# sheet lines
rep(r'''(t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df Eat-in (" + t.people + "\u540d): " : "\u53d7\u3051\u53d6\u308a Pickup: ")''',
    r'''(t.mode === "both" ? "\u5e97\u5185\uff0b\u30c6\u30a4\u30af\u30a2\u30a6\u30c8 Eat-in+Takeout (" + t.people + "\u540d): " : (t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df Eat-in (" + t.people + "\u540d): " : "\u53d7\u3051\u53d6\u308a Pickup: "))''')
rep(r'''(t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df" : "\u5e97\u982d\u53d7\u53d6")''',
    r'''(t.mode === "both" ? "\u5e97\u5185\uff0b\u30c6\u30a4\u30af\u30a2\u30a6\u30c8" : (t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df" : "\u5e97\u982d\u53d7\u53d6"))''')
rep(r'''(t.mode === "eatin" ? "\u5e97\u5185\u98f2\u98df " + t.people + "\u540d \u6765\u5e97 " : "\u53d7\u3051\u53d6\u308a ")''',
    r'''(t.mode !== "takeout" ? (t.mode === "both" ? "\u5e97\u5185\uff0b\u30c6\u30a4\u30af\u30a2\u30a6\u30c8 " : "\u5e97\u5185\u98f2\u98df ") + t.people + "\u540d \u6765\u5e97 " : "\u53d7\u3051\u53d6\u308a ")''')

open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
