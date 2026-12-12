from bisect import*;from glob import*
n,=glob('/i*/*');o=open(n.replace('in','out'),'w')
for s in[*open(n)][2::2]:t=[];exec('for x in map(eval,s.split()):i=bisect_left(t,x);t[i:i+1]=x,');print(len(t),file=o)