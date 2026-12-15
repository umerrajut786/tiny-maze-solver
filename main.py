import os
from collections import deque
I=os.getenv('I','/input');O=os.getenv('O','/output')
for n in os.listdir(I):
 L=open(I+'/'+n).read().splitlines();i=1;o=[]
 for _ in range(int(L[0])):
  R,C=map(int,L[i].split());g=L[i+1:i+1+R];i+=R+1
  s=[(x,y)for x in range(R)for y in range(C)if g[x][y]=='S'][0]
  d={s:0};q=deque([s]);a=-1
  while q:
   x,y=q.popleft()
   if g[x][y]=='E':a=d[x,y];break
   for X,Y in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
    if 0<=X<R and 0<=Y<C and g[X][Y]!='#'and(X,Y)not in d:d[X,Y]=d[x,y]+1;q.append((X,Y))
  o+=str(a),
 open(O+'/'+n[:-3]+'.out','w').write('\n'.join(o)+'\n')
