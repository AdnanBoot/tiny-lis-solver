import bisect as b,glob
f=glob.glob('/input/*')[0]
o=open(f'/output/{f[7:-2]}out','w')
for l in[*open(f)][2::2]:
 s=[]
 for x in map(int,l.split()):j=b.bisect_left(s,x);s[j:j+1]=x,
 print(len(s),file=o)