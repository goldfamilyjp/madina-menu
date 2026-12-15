#!/usr/bin/env python3
# Remove checkout coupon box + codes (Ali 2026-12-14: all offers cancelled)
import sys, re
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
orig = src
# 1) Empty the COUPONS table so no code can discount
src = re.sub(r'var COUPONS = \{.*?\};', 'var COUPONS = {}; /*coupon-off*/', src, count=1, flags=re.S)
# 2) Hide the coupon field in checkout
script = ('<script>/*coupon-off*/setInterval(function(){'
          'var i=document.getElementById("coupon-code");'
          'if(i){var f=i.closest(".field");if(f)f.style.display="none";}'
          'if(window.appliedCoupon)window.appliedCoupon="";'
          '},400);</script>\n')
if '/*coupon-off*/setInterval' not in src:
    src = src.replace('</body>', script + '</body>', 1)
assert src != orig, 'no change made'
assert 'MADINA500": { off' not in src, 'codes still present'
open(path, 'w', encoding='utf-8').write(src)
print('patched OK')
