"""Conjunto Independente máximo, por redução ao Clique (grafo complementar).
Uso: python conjunto_independente.py grafo.txt"""
import sys, time
from clique import ler_grafo, clique_maximo


def complemento(adj):
    """Redução polinomial CI -> Clique: G' = complemento de G. Custo O(n)·operações em bitmask (O(n²) bits)."""
    n = len(adj)
    tudo = (1 << n) - 1
    return [(~adj[v]) & tudo & ~(1 << v) for v in range(n)]


def resolver_ci(adj):
    ini = time.perf_counter()
    comp = complemento(adj)
    ci, nos = clique_maximo(comp)  # S é independente em G  <=>  S é clique em G'
    return ci, nos, time.perf_counter() - ini


def eh_independente(adj, vs):
    return all(not (adj[a] >> b) & 1 for i, a in enumerate(vs) for b in vs[i + 1:])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conjunto_independente.py <arquivo_de_entrada.txt>")
    adj = ler_grafo(sys.argv[1])
    ci, nos, t = resolver_ci(adj)
    assert eh_independente(adj, ci)
    print(f"Conjunto independente máximo (tamanho {len(ci)}): vértices {' '.join(str(v+1) for v in ci)}")
    print(f"Nós explorados no B&B: {nos}")
    print(f"Tempo de execução: {t:.6f} s")
