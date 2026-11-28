import os, sys
for p in ('1_clique','2_conjunto_independente','3_3sat','4_sat'):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', p))
import random, itertools, sys

from clique import clique_maximo
from conjunto_independente import resolver_ci
from sat3 import resolver_3sat, verificar
from sat import resolver_sat
r = random.Random(7)
def bf_clique(adj):
    n=len(adj); best=0
    for mask in range(1<<n):
        vs=[i for i in range(n) if mask>>i&1]
        if len(vs)>best and all(adj[a]>>b&1 for a,b in itertools.combinations(vs,2)): best=len(vs)
    return best
import time; t0=time.time()
for _ in range(150):
    n=r.randint(1,11); p=r.random()
    adj=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if r.random()<p: adj[i]|=1<<j; adj[j]|=1<<i
    c,_=clique_maximo(adj); assert len(c)==bf_clique(adj)
    comp=[(~adj[v])&((1<<n)-1)&~(1<<v) for v in range(n)]
    ci,_,_=resolver_ci(adj); assert len(ci)==bf_clique(comp)
print("grafos ok", time.time()-t0, flush=True)
def bf_sat(n,cls):
    return any(verificar(cls,dict(zip(range(1,n+1),bits))) for bits in itertools.product([False,True],repeat=n))
for _ in range(300):
    n=r.randint(1,7); m=r.randint(1,14)
    cls=[[v if r.random()<.5 else -v for v in r.sample(range(1,n+1),r.randint(0,min(n,3)))] for _ in range(m)]
    s,a,_,_=resolver_3sat(n,cls); assert s==bf_sat(n,cls),(n,cls)
    if s: assert verificar(cls,a)
    cls=[[v if r.random()<.5 else -v for v in r.sample(range(1,n+1),r.randint(0,n))] for _ in range(m)]
    s,a,_,_,_=resolver_sat(n,cls); assert s==bf_sat(n,cls),(n,cls)
    if s: assert verificar(cls,a)
print("todos os testes passaram")
