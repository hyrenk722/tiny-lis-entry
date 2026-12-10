import os
from bisect import*
f=os.listdir(I:=os.environ['MAKEFUN_INPUT_DIR'])[0]
a=list(map(int,open(I+'/'+f).read().split()))
s='';i=1
for _ in range(a[0]):
 d=[]
 for x in a[i+1:][:a[i]]:
  j=bisect_left(d,x);d[j:j+1]=x,
 i+=a[i]+1;s+=f'{len(d)}\n'
open(os.environ['MAKEFUN_OUTPUT_DIR']+'/'+f[:-2]+'out','w').write(s)
