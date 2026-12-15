import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
old='''        qtoks.forEach(function(qt){ if (en.indexOf(qt) >= 0) score = Math.max(score, 30 + qt.length); });'''
new='''        qtoks.forEach(function(qt){
          if (en.indexOf(qt) >= 0) score = Math.max(score, 30 + qt.length);
          en.split(" ").forEach(function(et){
            if (et.indexOf(qt) === 0 && qt.length >= 2) score = Math.max(score, 28 + qt.length);
            var d = 0, a = qt, b = et;
            if (Math.abs(a.length - b.length) <= 2) {
              var dp = []; for (var x = 0; x <= a.length; x++) dp[x] = [x];
              for (var y = 0; y <= b.length; y++) dp[0][y] = y;
              for (var x2 = 1; x2 <= a.length; x2++) for (var y2 = 1; y2 <= b.length; y2++)
                dp[x2][y2] = Math.min(dp[x2-1][y2]+1, dp[x2][y2-1]+1, dp[x2-1][y2-1]+(a[x2-1]===b[y2-1]?0:1));
              d = dp[a.length][b.length];
              if (d <= 2 && qt.length >= 3) score = Math.max(score, 25 - d);
            }
          });
        });'''
assert old in s; s=s.replace(old,new,1)
s=s.replace('filter(function(t){ return t.length > 2; })','filter(function(t){ return t.length >= 2; })')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
