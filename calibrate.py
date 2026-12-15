"""Ordinary finite-sample order-statistic calibration; not a new theorem."""
from fractions import Fraction
from math import ceil,inf,isfinite

def threshold(scores,alpha):
 values=sorted(float(x) for x in scores)
 assert values and all(isfinite(x) for x in values)
 a=Fraction(str(alpha));assert 0<a<1
 rank=ceil((len(values)+1)*(1-a))
 return {'rank':rank,'n':len(values),'threshold':values[rank-1] if rank<=len(values) else inf}

def alarm(scores,gamma,strict=True):
 for i,x in enumerate(scores):
  if (x>gamma if strict else x>=gamma):return i
 return None
