import os
from bisect import*
I='/input/';f=os.listdir(I)[0]
a=list(map(int,open(I+f).read().split()))
o=[];i=1
while i<len(a):
 t=[]
 for x in a[i+1:i+1+a[i]]:j=bisect_left(t,x);t[j:j+1]=[x]
 i+=a[i]+1;o+=len(t),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))
