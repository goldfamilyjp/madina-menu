import sys, json
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
def rep(old, new, label):
    global src
    n = src.count(old)
    assert n == 1, "%s count %d" % (label, n)
    src = src.replace(old, new)

# ---- 1. CHIPS: Mutton Biryani after Chicken Biryani; booking + reserve chips ----
rep('en: [["How much is Chicken Biryani?","item:Chicken Biryani"],',
'en: [["How much is Chicken Biryani?","item:Chicken Biryani"],["How much is Mutton Biryani?","item:Mutton Biryani"],', 'chip en mutton')
rep('["Toyota shop phone?","faq:address-toyota"]],',
'["Toyota shop phone?","faq:address-toyota"],["Booking / contact?","faq:booking"],["Reserve a table","reserve"]],', 'chip en booking')
rep('ja: [["チキンビリヤニはいくら？","item:Chicken Biryani"],',
'ja: [["チキンビリヤニはいくら？","item:Chicken Biryani"],["マトンビリヤニはいくら？","item:Mutton Biryani"],', 'chip ja mutton')
rep('["豊田店の電話は？","faq:address-toyota"]],',
'["豊田店の電話は？","faq:address-toyota"],["ご予約・お問い合わせ","faq:booking"],["席を予約する","reserve"]],', 'chip ja booking')
rep('id: [["Berapa harga Chicken Biryani?","item:Chicken Biryani"],',
'id: [["Berapa harga Chicken Biryani?","item:Chicken Biryani"],["Berapa harga Mutton Biryani?","item:Mutton Biryani"],', 'chip id mutton')
rep('["Telepon cabang Toyota?","faq:address-toyota"]],',
'["Telepon cabang Toyota?","faq:address-toyota"],["Reservasi / kontak?","faq:booking"],["Pesan meja","reserve"]],', 'chip id booking')
rep('bn: [["চিকেন বিরিয়ানির দাম কত?","item:Chicken Biryani"],',
'bn: [["চিকেন বিরিয়ানির দাম কত?","item:Chicken Biryani"],["মাটন বিরিয়ানির দাম কত?","item:Mutton Biryani"],', 'chip bn mutton')
rep('["আনজো শাখার ফোন নম্বর?","faq:address-anjo"]]',
'["আনজো শাখার ফোন নম্বর?","faq:address-anjo"],["বুকিং / যোগাযোগ?","faq:booking"],["টেবিল রিজার্ভ করুন","reserve"]]', 'chip bn booking')

# ---- 2. VA_FAQ booking entry (append before closing}};) ----
booking = {
"en": "For a booking or any question, please call or message our mobile: 090-6584-2039. Once again: 090-6584-2039. WhatsApp is also OK.",
"ja": "ご予約・お問い合わせは、携帯電話 090-6584-2039 までお電話・メッセージください。もう一度、090-6584-2039 です。WhatsAppも大丈夫です。",
"id": "Untuk reservasi atau pertanyaan, silakan telepon atau kirim pesan ke nomor HP kami: 090-6584-2039. Sekali lagi: 090-6584-2039. WhatsApp juga bisa.",
"bn": "বুকিং বা যেকোনো প্রয়োজনে আমাদের মোবাইলে ফোন বা মেসেজ করুন: ০৯০-৬৫৮৪-২০৩৯। আবার বলছি: ০৯০-৬৫৮৪-২০৩৯। WhatsApp-এও যোগাযোগ করতে পারেন।"
}
tail = 'ফোন নম্বর ০৫৬৫-৪১-৫৬১৬।"}};'
assert src.count(tail) == 1, "faq tail count %d" % src.count(tail)
src = src.replace(tail, 'ফোন নম্বর ০৫৬৫-৪১-৫৬১৬।"},"booking":' + json.dumps(booking, ensure_ascii=False) + '};')

# ---- 3. FAQ_KEYS booking before group ----
rep(' ["group", ["group","団体","rombongan","party","宴会","orang","people","予約","গ্রুপ","জন বসতে"]],',
' ["booking", ["book","booking","reservation","reserve","予約","reservasi","বুকিং","রিজার্ভেশন"]],\n'
' ["group", ["group","団体","rombongan","party","宴会","orang","people","団体予約","গ্রুপ","জন বসতে"]],', 'faqkeys booking')

# ---- 4. Reserve button inside voice panel ----
rep('  <div class="va-chips" id="va-chips"></div>\n  <button id="va-mic"',
'  <div class="va-chips" id="va-chips"></div>\n'
'  <button id="va-reserve-btn" type="button">📅 Reserve a table / ご予約はこちら</button>\n'
'  <button id="va-mic"', 'reserve button')

# ---- 5. Reservation modal HTML + CSS after panel ----
modal = '''  <audio id="va-audio" preload="none"></audio>
</div>
<style>
#va-reserve-btn{display:block;width:100%;margin:12px 0 4px;background:#0a7a42;color:#fff;border:none;border-radius:14px;padding:16px;font-size:19px;font-weight:700;cursor:pointer;min-height:58px}
#rsv-overlay{position:fixed;inset:0;background:rgba(0,0,0,.55);z-index:99992;display:none;overflow-y:auto}
#rsv-overlay.rsv-on{display:block}
#rsv-box{background:#fff;max-width:520px;margin:24px auto;border-radius:18px;padding:20px 18px 24px;font-family:sans-serif}
#rsv-box h3{margin:0 0 4px;font-size:22px;color:#064d29}
#rsv-note{font-size:16px;color:#555;margin:0 0 14px}
.rsv-label{display:block;font-size:17px;font-weight:700;color:#064d29;margin:14px 0 6px}
.rsv-branch{display:flex;gap:10px}
.rsv-branch button{flex:1;border:2px solid #0a7a42;background:#fff;color:#064d29;border-radius:12px;padding:14px;font-size:18px;font-weight:700;cursor:pointer;min-height:56px}
.rsv-branch button.rsv-sel{background:#0a7a42;color:#fff}
#rsv-box input[type=date],#rsv-box input[type=time],#rsv-box input[type=text],#rsv-box input[type=tel]{width:100%;box-sizing:border-box;font-size:18px;padding:14px;border:2px solid #0a7a42;border-radius:12px;min-height:56px}
.rsv-people{display:flex;align-items:center;gap:12px}
.rsv-people button{width:56px;height:56px;border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:12px;font-size:26px;font-weight:700;cursor:pointer}
#rsv-people-num{font-size:24px;font-weight:700;min-width:44px;text-align:center}
#rsv-error{display:none;background:#fdecec;color:#a00;border-radius:10px;padding:12px;font-size:16px;margin-top:14px}
#rsv-submit{display:block;width:100%;margin-top:18px;background:#0a7a42;color:#fff;border:none;border-radius:14px;padding:16px;font-size:19px;font-weight:700;cursor:pointer;min-height:60px}
#rsv-cancel{display:block;width:100%;margin-top:10px;background:#fff;color:#555;border:2px solid #bbb;border-radius:14px;padding:13px;font-size:17px;cursor:pointer;min-height:54px}
</style>
<div id="rsv-overlay" role="dialog" aria-modal="true" aria-label="Reservation request">
<div id="rsv-box">
<h3>📅 Reserve a table / ご予約</h3>
<p id="rsv-note">This is a request — we will reply to confirm.<br>ご予約リクエストです。確認のご連絡をいたします。</p>
<span class="rsv-label">Branch / 店舗</span>
<div class="rsv-branch">
<button type="button" id="rsv-branch-anjo">Anjo / 安城店</button>
<button type="button" id="rsv-branch-toyota">Toyota / 豊田店</button>
</div>
<label class="rsv-label" for="rsv-date">Date / 日付</label>
<input type="date" id="rsv-date">
<label class="rsv-label" for="rsv-time">Time / 時間</label>
<input type="time" id="rsv-time" step="900">
<span class="rsv-label">People / 人数</span>
<div class="rsv-people">
<button type="button" id="rsv-minus" aria-label="Fewer people">−</button>
<span id="rsv-people-num">2</span>
<button type="button" id="rsv-plus" aria-label="More people">＋</button>
</div>
<label class="rsv-label" for="rsv-menu">Menu choice / note (optional)・ご希望メニュー（任意）</label>
<input type="text" id="rsv-menu" placeholder="Buffet, course, biryani… / バイキング、コースなど">
<label class="rsv-label" for="rsv-name">Your name / お名前</label>
<input type="text" id="rsv-name" autocomplete="name">
<label class="rsv-label" for="rsv-phone">Phone / 電話番号</label>
<input type="tel" id="rsv-phone" autocomplete="tel" placeholder="090-0000-0000">
<div id="rsv-error"></div>
<button type="button" id="rsv-submit">Send request / リクエストを送る</button>
<button type="button" id="rsv-cancel">Cancel / キャンセル</button>
</div>
</div>'''
rep('  <audio id="va-audio" preload="none"></audio>\n</div>', modal, 'reservation modal')

# ---- 6. runTarget reserve + reservation JS ----
rep('''function runTarget(target, lang){
  var parts = target.split(":");''',
'''function runTarget(target, lang){
  if (target === "reserve"){ openReservation(); return; }
  var parts = target.split(":");''', 'runTarget reserve')

rsv_js = r'''
/* ---- reservation request form ---- */
function buildReservation(d){
var errors = [];
if (!d.branch) errors.push("branch");
if (!d.date) errors.push("date");
if (!d.time) errors.push("time");
if (!d.people ||!(d.people >= 1)) errors.push("people");
if (!d.name ||!String(d.name).trim()) errors.push("name");
if (!d.phone || String(d.phone).replace(/\D/g, "").length < 9) errors.push("phone");
if (errors.length) return { ok: false, errors: errors};
var branchName = d.branch === "toyota"? "Toyota / 豊田店": "Anjo / 安城店";
var lines = ["\u3010\u4e88\u7d04\u30ea\u30af\u30a8\u30b9\u30c8 RESERVATION\u3011",
"店舗 Branch: " + branchName,
"日付 Date: " + d.date,
"時間 Time: " + d.time,
"人数 People: " + d.people];
if (d.menu && String(d.menu).trim()) lines.push("メニュー Menu/note: " + String(d.menu).trim());
lines.push("名前 Name: " + String(d.name).trim());
lines.push("電話 Phone: " + String(d.phone).trim());
var wa = "Assalamu Alaikum! Reservation request / ご予約リクエスト\n" +
lines.slice(1).join("\n") + "\nPlease confirm my reservation. / 確認をお願いいたします。";
return { ok: true, errors: [], branchName: branchName, sheetLines: lines, waText: wa};
}
var rsvBranch = "", rsvPeople = 2;
function openReservation(){
document.getElementById("rsv-overlay").classList.add("rsv-on");
}
function closeReservation(){
document.getElementById("rsv-overlay").classList.remove("rsv-on");
}
function rsvSetBranch(b){
rsvBranch = b;
document.getElementById("rsv-branch-anjo").classList.toggle("rsv-sel", b === "anjo");
document.getElementById("rsv-branch-toyota").classList.toggle("rsv-sel", b === "toyota");
}
function rsvSetPeople(n){
rsvPeople = Math.max(1, Math.min(60, n));
document.getElementById("rsv-people-num").textContent = rsvPeople;
}
function submitReservation(){
var d = {
branch: rsvBranch,
date: document.getElementById("rsv-date").value,
time: document.getElementById("rsv-time").value,
people: rsvPeople,
menu: document.getElementById("rsv-menu").value,
name: document.getElementById("rsv-name").value,
phone: document.getElementById("rsv-phone").value
};
var r = buildReservation(d);
var err = document.getElementById("rsv-error");
if (!r.ok){
var labels = { branch: "Branch / 店舗", date: "Date / 日付", time: "Time / 時間",
people: "People / 人数", name: "Name / お名前", phone: "Phone / 電話番号"};
err.textContent = "Please fill in: " + r.errors.map(function(e){ return labels[e];}).join(", ") +
" / 入力をご確認ください。";
err.style.display = "block";
return;
}
err.style.display = "none";
/* Same Google Form order-sheet mechanism as saveRestaurantOrderToSheet. */
try {
var params = new URLSearchParams();
params.set("entry.1545102884", r.sheetLines.join("\n"));
params.set("entry.1670999267", "予約 Reservation");
params.set("entry.1493757328", String(d.name).trim());
params.set("entry.815110876", String(d.phone).trim());
params.set("entry.222938360", "");
params.set("entry.1424967474", "予約（" + r.branchName + "）");
params.set("entry.1361570823", "店頭支払い");
params.set("entry.974216843", r.branchName + " / " + d.date + " " + d.time + " / " + d.people + "名");
params.set("entry.1376764568", "なし");
fetch("https://docs.google.com/forms/d/e/1FAIpQLSenr_nuMWAbwOuqgvo5NujCPK9B9zBwra7dA8PjzedssF05mw/formResponse",
{ method: "POST", mode: "no-cors", body: params}).catch(function(){});
} catch (e) {}
window.open("https://wa.me/819065842039?text=" + encodeURIComponent(r.waText), "_blank");
closeReservation();
}
document.getElementById("va-reserve-btn").addEventListener("click", openReservation);
document.getElementById("rsv-branch-anjo").addEventListener("click", function(){ rsvSetBranch("anjo");});
document.getElementById("rsv-branch-toyota").addEventListener("click", function(){ rsvSetBranch("toyota");});
document.getElementById("rsv-minus").addEventListener("click", function(){ rsvSetPeople(rsvPeople - 1);});
document.getElementById("rsv-plus").addEventListener("click", function(){ rsvSetPeople(rsvPeople + 1);});
document.getElementById("rsv-submit").addEventListener("click", submitReservation);
document.getElementById("rsv-cancel").addEventListener("click", closeReservation);
document.getElementById("rsv-overlay").addEventListener("click", function(e){
if (e.target === this) closeReservation();
});
'''
rep('\nvar FAQ_KEYS = [', rsv_js + '\nvar FAQ_KEYS = [', 'reservation js')

open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
