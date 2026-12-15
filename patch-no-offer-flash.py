#!/usr/bin/env python3
# Kill offer flash during load: hide notice board + time-sale section statically (Ali 2026-12-15)
import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
orig = src
# early CSS in head
css = '<style>/*noofferflash*/#notice-board,#cat-timesale,.madina-tag,.sale-tag{display:none!important}</style>'
if 'noofferflash' not in src:
    src = src.replace('</head>', css + '</head>', 1)
# inline display:none on the two static blocks (works even before head CSS applies)
src = src.replace('<div id="notice-board" style="', '<div id="notice-board" style="display:none;', 1)
src = src.replace('<section id="cat-timesale" style="', '<section id="cat-timesale" style="display:none;', 1)
assert src != orig
assert 'noofferflash' in src
open(path, 'w', encoding='utf-8').write(src)
print('patched OK')
