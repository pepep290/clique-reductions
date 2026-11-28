"""Executa os 4 programas nas 12 instâncias (tempo = mínimo de 3 execuções) e imprime tabelas em Markdown.
Também faz um experimento de escalabilidade do Clique em grafos aleatórios G(n,p)."""
import os, sys, time, random
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
for _p in ("1_clique", "2_conjunto_independente", "3_3sat", "4_sat"):
    sys.path.insert(0, os.path.join(RAIZ, _p))


def inst(pasta, nome):
    return os.path.join(RAIZ, pasta, "instancias", nome + ".txt")


from clique import ler_grafo, clique_maximo
from sat3 import ler_formula
from clique import resolver_clique
from conjunto_independente import resolver_ci
from sat3 import resolver_3sat, verificar
from sat import resolver_sat, sat_para_3sat


def melhor(f, rep=3):
    ts, r = [], None
    for _ in range(rep):
        t = time.perf_counter(); r = f(); ts.append(time.perf_counter() - t)
    return r, min(ts)


print("| Problema | Instância | Entrada | Resultado | Nós B&B | Tempo (s) |")
print("|---|---|---|---|---|---|")
for i in (1, 2, 3):
    adj = ler_grafo(inst("1_clique", f"clique_{i}"))
    (c, nos, _), t = melhor(lambda: resolver_clique(adj))
    print(f"| Clique | clique_{i} | n={len(adj)} | |K|={len(c)} | {nos} | {t:.4f} |")
for i in (1, 2, 3):
    adj = ler_grafo(inst("2_conjunto_independente", f"ci_{i}"))
    (c, nos, _), t = melhor(lambda: resolver_ci(adj))
    print(f"| Conj. Indep. | ci_{i} | n={len(adj)} | |S|={len(c)} | {nos} | {t:.4f} |")
for i in (1, 2, 3):
    n, cls = ler_formula(inst("3_3sat", f"sat3_{i}"))
    (s, a, nos, V), t = melhor(lambda: resolver_3sat(n, cls))
    if s: assert verificar(cls, a)
    print(f"| 3-SAT | sat3_{i} | n={n}, m={len(cls)}, |V(G)|={V} | {'SAT' if s else 'UNSAT'} | {nos} | {t:.4f} |")
for i in (1, 2, 3):
    n, cls = ler_formula(inst("4_sat", f"sat_{i}"))
    (s, a, nos, V, m3), t = melhor(lambda: resolver_sat(n, cls))
    if s: assert verificar(cls, a)
    print(f"| SAT | sat_{i} | n={n}, m={len(cls)} -> m3={m3}, |V(G)|={V} | {'SAT' if s else 'UNSAT'} | {nos} | {t:.4f} |")

print("\nEscalabilidade (Clique, G(n,p), média de 5 grafos, semente fixa)\n")
print("| n | p | tamanho médio do clique | nós médios | tempo médio (s) |")
print("|---|---|---|---|---|")
for p in (0.5, 0.7):
    for n in (50, 100, 150, 200):
        if p == 0.7 and n > 150:
            continue
        tot_t = tot_n = tot_k = 0
        for s in range(5):
            r = random.Random(1000 * n + s)
            adj = [0] * n
            for a in range(n):
                for b in range(a + 1, n):
                    if r.random() < p:
                        adj[a] |= 1 << b; adj[b] |= 1 << a
            t = time.perf_counter(); c, nos = clique_maximo(adj); tot_t += time.perf_counter() - t
            tot_n += nos; tot_k += len(c)
        print(f"| {n} | {p} | {tot_k/5:.1f} | {tot_n/5:.0f} | {tot_t/5:.4f} |")


print("\nEvolução Exaustiva -> Backtracking -> Branch-and-Bound (Clique, G(n,0.5), média de 5 grafos)\n")
print("| n | Exaustiva: nós | Backtracking: nós | B&B: nós | tempo Exaust. (s) | tempo Backtr. (s) | tempo B&B (s) |")
print("|---|---|---|---|---|---|---|")
for n in (12, 16, 20):
    tot = {"be": [0, 0.0], "bt": [0, 0.0], "bb": [0, 0.0]}
    for sd in range(5):
        r = random.Random(500 * n + sd)
        adj = [0] * n
        for a in range(n):
            for b in range(a + 1, n):
                if r.random() < 0.5:
                    adj[a] |= 1 << b; adj[b] |= 1 << a
        tam = None
        for m in ("be", "bt", "bb"):
            t = time.perf_counter(); c, nos = clique_maximo(adj, modo=m); tt = time.perf_counter() - t
            tot[m][0] += nos; tot[m][1] += tt
            assert tam is None or tam == len(c); tam = len(c)
    print(f"| {n} | {tot['be'][0]/5:.0f} | {tot['bt'][0]/5:.0f} | {tot['bb'][0]/5:.0f} | {tot['be'][1]/5:.4f} | {tot['bt'][1]/5:.4f} | {tot['bb'][1]/5:.4f} |")
