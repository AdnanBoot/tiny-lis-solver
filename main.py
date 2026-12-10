import os
from bisect import*
f=os.listdir('/input')[0]
p=open(f'/output/{f[:-2]}out','w')
for l in[*open(f'/input/{f}')][2::2]:
 s=[]
 for x in map(int,l.split()):j=bisect_left(s,x);s[j:j+1]=[x]
 print(len(s),file=p)
