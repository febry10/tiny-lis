O=open
from os import*
from bisect import*
makedirs('/output',exist_ok=1)
for f in listdir('/input'):
 s=map(int,O('/input/'+f).read().split());r=[]
 for _ in range(next(s)):
  n=next(s);T=[]
  for _ in range(n):
   x=next(s);j=bisect_left(T,x);T[j:j+1]=[x]
  r+=[str(len(T))]
 O('/output/'+f[:-2]+'out','w').write('\n'.join(r))
