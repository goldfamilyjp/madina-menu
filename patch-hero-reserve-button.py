import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
old = """          <span>お支払いは店頭で / Pay at the Shop</span>
        </div>
      </div>
    </header>"""
new = """          <span>お支払いは店頭で / Pay at the Shop</span>
        </div>
        <style>
        .hero-reserve-btn{display:block;width:100%;max-width:520px;margin:18px auto 4px;padding:16px 22px;border:2px solid rgba(255,255,255,.65);border-radius:20px;cursor:pointer;color:#fff;text-align:center;background:linear-gradient(180deg,rgba(255,255,255,.45) 0%,rgba(255,255,255,.08) 45%,rgba(0,0,0,.12) 100%),linear-gradient(180deg,#12a150,#0a7a42);box-shadow:0 10px 24px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.7),inset 0 -3px 8px rgba(0,0,0,.25);font-family:inherit}
        .hero-reserve-btn:active{transform:translateY(2px);box-shadow:0 5px 14px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.7)}
        .hero-reserve-btn .hrb-main{display:block;font-size:26px;font-weight:800;letter-spacing:.02em;text-shadow:0 2px 4px rgba(0,0,0,.35)}
        .hero-reserve-btn .hrb-sub{display:block;margin-top:3px;font-size:15px;font-weight:600;opacity:.95}
        </style>
        <button type="button" class="hero-reserve-btn" onclick="document.getElementById('va-reserve-btn').click()">
          <span class="hrb-main">📅 ご予約はこちら / Reserve a Table</span>
          <span class="hrb-sub">お席のご予約リクエスト — Table reservation request</span>
        </button>
      </div>
    </header>"""
assert src.count(old) == 1, "count %d" % src.count(old)
src = src.replace(old, new)
open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
