from bisect import*
from glob import*
p=glob('/input/*')[0];a=map(int,open(p).read().split());o=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):x=next(a);q=bisect_left(t,x);t[q:q+1]=[x]
 o+=str(len(t))+'\n'
open(p.replace('input','output')[:-2]+'out','w').write(o)
