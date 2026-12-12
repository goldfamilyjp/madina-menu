import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
repls = [
 # two send buttons: WhatsApp / LINE
 ('<button type="button" id="rsv-submit">Send request / リクエストを送る</button>',
  '<button type="button" id="rsv-submit-wa" style="display:block;width:100%;margin-top:18px;background:#0a7a42;color:#fff;border:none;border-radius:14px;padding:16px;font-size:19px;font-weight:700;cursor:pointer;min-height:60px">💬 WhatsAppで送る / Send by WhatsApp</button>\n'
  '<button type="button" id="rsv-submit-line" style="display:block;width:100%;margin-top:10px;background:#06c755;color:#fff;border:none;border-radius:14px;padding:16px;font-size:19px;font-weight:700;cursor:pointer;min-height:60px">💬 LINEで送る / Send by LINE</button>'),
 # date min = tomorrow, default tomorrow, on open
 ("""function openReservation(){
document.getElementById("rsv-overlay").classList.add("rsv-on");
}""",
  """function rsvTomorrow(){
var now = new Date(Date.now() + 9 * 3600 * 1000);
now.setUTCDate(now.getUTCDate() + 1);
return now.toISOString().slice(0, 10);
}
function openReservation(){
var dEl = document.getElementById("rsv-date");
var tmr = rsvTomorrow();
dEl.min = tmr;
if (!dEl.value || dEl.value < tmr) dEl.value = tmr;
document.getElementById("rsv-overlay").classList.add("rsv-on");
}"""),
 # submit takes channel
 ('function submitReservation(){', 'function submitReservation(channel){'),
 # date must be tomorrow or later
 ("""var r = buildReservation(d);
var err = document.getElementById("rsv-error");""",
  """var r = buildReservation(d);
var err = document.getElementById("rsv-error");
if (d.date && d.date < rsvTomorrow()){
err.textContent = "Please choose tomorrow or a later date. / 明日以降の日付を選んでください。";
err.style.display = "block";
return;
}"""),
 # channel-aware send
 ("""window.open("https://wa.me/819065842039?text=" + encodeURIComponent(r.waText), "_blank");
closeReservation();""",
  """if (channel === "line"){
try { if (navigator.clipboard) navigator.clipboard.writeText(r.waText); } catch (e) {}
alert("予約内容をコピーしました。LINEのトークに貼り付けて送信してください。\\nYour reservation text is copied — please paste it into the LINE chat and send.");
window.open("https://line.me/ti/p/arHUoKCEv0", "_blank");
} else {
window.open("https://wa.me/819065842039?text=" + encodeURIComponent(r.waText), "_blank");
}
closeReservation();"""),
 # button bindings
 ('document.getElementById("rsv-submit").addEventListener("click", submitReservation);',
  'document.getElementById("rsv-submit-wa").addEventListener("click", function(){ submitReservation("wa"); });\n'
  'document.getElementById("rsv-submit-line").addEventListener("click", function(){ submitReservation("line"); });'),
]
for old, new in repls:
    n = src.count(old)
    assert n == 1, "count %d for %s" % (n, old[:70])
    src = src.replace(old, new)
open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
