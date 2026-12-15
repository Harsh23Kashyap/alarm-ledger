from calibrate import threshold,alarm
from math import inf
assert threshold(range(1,11),'0.05')=={'rank':11,'n':10,'threshold':inf}
assert threshold(range(1,11),'0.10')=={'rank':10,'n':10,'threshold':10.0}
assert threshold([3,1,2],'0.25')['threshold']==3
assert alarm([1,1,1],1,strict=True)is None
assert alarm([1,1,1],1,strict=False)==0
assert alarm([0,4,1],3)==1
# Exact continuous exchangeable rank census: every test rank equally likely.
checked=0
for n in range(2,101):
 for a in ['0.05','0.10','0.20']:
  info=threshold(list(range(n)),a);k=info['rank'];violating_ranks=max(0,n+1-k)
  assert violating_ranks/(n+1)<=float(a)+1e-15;checked+=1
print('Finite-rank, tie, early-maximum fixtures and',checked,'exact exchangeable-rank bounds pass')
