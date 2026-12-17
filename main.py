import os
from math import gcd
P=2,3,5,7,11,13,17,19,23,29,31,37
def prime(n):
 for p in P:
  if n%p<1:return n==p
 d=n-1;s=0
 while~d&1:d>>=1;s+=1
 return all(pow(a,d,n)in(1,n-1)or any(pow(a,d<<i,n)==n-1 for i in range(1,s))for a in P)
def rho(n):
 if n%2<1:return 2
 for p in P:
  if n%p<1:return p
 c=1
 while 1:
  y=c;r=q=g=1
  while g<2:
   x=y;q=1
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(64,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=64
   r*=2
  if g==n:
   g=1
   while g<2:z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g if prime(g)else rho(g)
  c+=1
def sig(n):
 if n<2:return 1
 if prime(n):return n+1
 p=rho(n);e=0
 while n%p<1:n//=p;e+=1
 return(p**(e+1)-1)//(p-1)*sig(n)
f=os.listdir('/input')[0]
a=open('/input/'+f).read().split()
open('/output/'+f[:-3]+'.out','w').write('\n'.join(str(sig(int(x)))for x in a[1:1+int(a[0])])+'\n')
