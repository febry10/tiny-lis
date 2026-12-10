import glob
from bisect import bisect_left as b
from pathlib import Path
Path("/output").mkdir(exist_ok=True)
for p in glob.glob("/input/*.in"):
 d=list(map(int,open(p).read().split()));t=d[0];i=1;o=[]
 for _ in range(t):
  n=d[i];i+=1;a=d[i:i+n];i+=n;L=[]
  for x in a:
   j=b(L,x)
   if j<len(L):L[j]=x
   else:L.append(x)
  o+=[str(len(L))]
 open(p.replace("/input/","/output/")[:-2]+"out","w").write("\n".join(o)+"\n")
