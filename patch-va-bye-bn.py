import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
# Bengali answer with description
s=s.replace('if (lang === "bn") return it[0] + " — " + bnDigits(it[2]) + " ইয়েন";',
'if (lang === "bn") return it[0] + " — " + bnDigits(it[2]) + " ইয়েন" + (VA_DESC[it[0]] ? "।" + VA_DESC[it[0]] : "");',1)
# Bengali voice via TTS (clip price may be stale)
s=s.replace('playClip("item-" + pad2(best) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[best], lang), lang);',
'if (lang === "bn") { speakFallback(vaAnswer.textContent, "bn"); } else { playClip("item-" + pad2(best) + "-" + lang + ".mp3", spokenItem(VA_ITEMS[best], lang), lang); }',1)
# closing message voice + text
old='''  vaClosing = true;
  vaAudio.pause();
  vaStopSpeak();'''
new='''  vaClosing = true;
  vaAudio.pause();
  vaAnswer.textContent = "ありがとうございました。フィー・アマーニッラー！またお越しください。";
  speakFallback("ありがとうございました。フィー・アマーニッラー。またお越しください。", "ja");'''
assert old in s; s=s.replace(old,new,1)
s=s.replace('vaByeTimer = setTimeout(vaFinishClose, 2500);','vaByeTimer = setTimeout(vaFinishClose, 4200);',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
