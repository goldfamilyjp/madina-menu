import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
repls = [
 ('var vaLang = "auto";', 'var vaLang = "ja";'),
 ('<button data-lang="auto" class="va-sel">Auto</button>', '<button data-lang="auto">Auto</button>'),
 ('<button data-lang="ja">日本語</button>', '<button data-lang="ja" class="va-sel">日本語</button>'),
 ('function chipLang(){ return vaLang === "auto" ? "en" : vaLang; }',
  'function chipLang(){ return vaLang === "auto" ? "ja" : vaLang; }'),
 ('var lang = vaLang === "auto" ? "en" : vaLang;',
  'var lang = vaLang === "auto" ? "ja" : vaLang;'),
]
for old, new in repls:
    n = src.count(old)
    assert n == 1, "count %d for %s" % (n, old[:60])
    src = src.replace(old, new)
open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
