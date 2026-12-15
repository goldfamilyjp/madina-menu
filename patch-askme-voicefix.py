import sys, re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
old=re.search(r'function speakFallback\(text, lang\)\{.*?\n\}', s, re.S)
assert old, 'speakFallback not found'
new='''function speakFallback(text, lang){
  try {
    var u = new SpeechSynthesisUtterance(text);
    u.lang = lang === "ja" ? "ja-JP" : (lang === "id" ? "id-ID" : (lang === "bn" ? "bn-BD" : "en-US"));
    u.rate = 0.95;
    try {
      var vs = speechSynthesis.getVoices();
      for (var i = 0; i < vs.length; i++) { if (vs[i].lang && vs[i].lang.indexOf(u.lang.slice(0,2)) === 0) { u.voice = vs[i]; break; } }
    } catch (e) {}
    u.onend = vaStopSpeak; u.onerror = vaStopSpeak;
    speechSynthesis.cancel();
    setTimeout(function(){ try { speechSynthesis.resume(); speechSynthesis.speak(u); } catch (e) {} }, 60);
    vaStartSpeak();
  } catch (e) { vaStopSpeak(); }
  vaStop.style.display = "none";
}'''
s=s[:old.start()]+new+s[old.end():]
# warm up voices on panel open / first tap
if 'getVoices' not in s.split('function speakFallback')[0][-2000:]:
    s=s.replace('function speakFallback', 'try { speechSynthesis.getVoices(); speechSynthesis.onvoiceschanged = function(){}; } catch (e) {}\nfunction speakFallback',1)
s=s.replace('if (VA_DESC[VA_ITEMS[i][0]]) { vaSpeechKind = "answer"; speakFallback(spokenItem(VA_ITEMS[i], lang), lang); } else { playClip("item-" + pad2(i) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[i], lang), lang); }',
'playClip("item-" + pad2(i) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[i], lang), lang);')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
