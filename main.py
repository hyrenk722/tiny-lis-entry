import os
from bisect import*
I=os.environ['MAKEFUN_INPUT_DIR']
f=os.listdir(I)[0]
a=[*map(int,open(I+'/'+f).read().split())]
s='';i=1
for _ in range(a[0]):
 n=a[i];d=[]
 for x in a[i+1:i+1+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 i+=n+1;s+=str(len(d))+'\n'
open(os.environ['MAKEFUN_OUTPUT_DIR']+'/'+f[:-3]+'.out','w').write(s)
