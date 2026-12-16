import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="checkout-colors-fix">
input[type="date"],input[type="time"],select{color:#111!important;background:#fff!important;color-scheme:light!important;font-weight:700!important}
.cart-item,.cart-line,.checkout-item{color:#111!important}
.cart-item .jp,.cart-line .jp,.item-jp,.dish-jp{color:#333!important}
</style>'''
assert 'checkout-colors-fix' not in s
s=s.replace('</head>',css+'</head>',1)
# time label English
s=s.replace('受け取り時間','受け取り時間 Pickup Time')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
