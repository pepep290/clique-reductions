"""Clique máximo por Branch and Bound (Aula 9).  Uso: python clique.py grafo.txt
Este arquivo também fornece clique_maximo(), usado pelas reduções dos outros programas."""
import sys, time


def ler_grafo(caminho):
    """Lê grafo: 1ª linha = n; depois matriz n x n de 0/1.
    Retorna lista de listas de adjacência codificadas como bitmasks (inteiros)."""
    with open(caminho) as f:
        tokens = f.read().split()
    n = int(tokens[0])
    vals = tokens[1:]
    if len(vals) != n * n:
        raise ValueError(f"Esperados {n*n} valores na matriz, encontrados {len(vals)}")
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and vals[i * n + j] == "1":
                adj[i] |= 1 << j
                adj[j] |= 1 << i  # garante simetria (grafo não direcionado)
    return adj


class _Fim(Exception):
    pass


def clique_maximo(adj, modo="bb", alvo=None):
    """Clique máximo, seguindo os slides (Aulas 8 e 9) de busca exaustiva -> backtracking -> branch-and-bound.

    Modelo CSP: variáveis X_1..X_n binárias (X_v = 1 se o vértice v está no clique), domínio {0,1},
    restrição: dois vértices com X=1 devem ser adjacentes; objetivo: maximizar sum(X_v).

    modo="be": Busca Exaustiva  (BEOtimizacao): testa eConsistente só nas soluções completas.
    modo="bt": Backtracking     (BTOtimizacao): testa eConsistente a cada atribuição X_v = 1.
    modo="bb": Branch-and-Bound (BBOtimizacao): backtracking + ePromissora (estimativa otimista) e
               solução inicial gulosa. Exploração em profundidade; valores na ordem 1, 0.
    Ramificação (fixa): vértices ordenados por grau decrescente.
    Se `alvo` for informado, interrompe ao achar clique de tamanho >= alvo (usado na redução do 3-SAT).
    Retorna (clique, nós_explorados)."""
    n = len(adj)
    sys.setrecursionlimit(max(10000, 4 * n + 100))
    if n == 0:
        return [], 0
    # ordem de ramificação: grau decrescente (renomeia vértices para 0..n-1 nessa ordem)
    ordem = sorted(range(n), key=lambda v: -bin(adj[v]).count("1"))
    pos = {v: k for k, v in enumerate(ordem)}
    A = [0] * n
    for v in range(n):
        for u in range(n):
            if (adj[v] >> u) & 1:
                A[pos[v]] |= 1 << pos[u]

    def e_clique(vs):
        return all((A[a] >> b) & 1 for k, a in enumerate(vs) for b in vs[k + 1:])

    def gulosa():
        """Solução inicial (Gulosa(p)): percorre os vértices na ordem e inclui se compatível."""
        sol, P = [], (1 << n) - 1
        while P:
            v = (P & -P).bit_length() - 1
            sol.append(v)
            P &= A[v]
        return sol

    def cores(P):
        """Limite superior otimista (ePromissora): nº de cores de uma coloração gulosa de P.
        Cada cor é um conjunto independente e um clique usa no máximo um vértice por cor."""
        k = 0
        while P:
            k += 1
            Q = P
            while Q:
                low = Q & -Q
                Q &= ~A[low.bit_length() - 1]
                Q &= ~low
                P &= ~low
        return k

    st = {"melhor": gulosa() if modo == "bb" else [], "nos": 0}

    def promissora(k, P):
        """ePromissora: estimativa otimista k + cores(P) deve poder superar o melhor clique conhecido
        (ou, no modo decisão com `alvo`, ainda poder atingir o tamanho alvo)."""
        precisa = alvo if alvo is not None else len(st["melhor"]) + 1
        return k + cores(P) >= precisa
    atual = []

    def registrar():
        if len(atual) > len(st["melhor"]):
            st["melhor"] = atual.copy()
            if alvo is not None and len(atual) >= alvo:
                raise _Fim

    def busca_be(i):
        # BEOtimizacao: gera as 2^n atribuições; eCompleta e eConsistente só no final
        st["nos"] += 1
        if i == n:
            if e_clique(atual):
                registrar()
            return
        atual.append(i); busca_be(i + 1); atual.pop()   # X_i = 1
        busca_be(i + 1)                                  # X_i = 0

    def busca(i_livres):
        # BTOtimizacao / BBOtimizacao. P = variáveis livres consistentes com o que já foi fixado em 1.
        # eCompleta: nenhuma variável livre pode ser 1 (as restantes valem 0).
        P = i_livres
        st["nos"] += 1
        if P == 0:
            registrar()
            return
        v = (P & -P).bit_length() - 1       # próxima variável (ordem fixa); as anteriores livres já valem 0
        # valor 1: eConsistente já garantida por v ∈ P
        atual.append(v)
        novo = P & A[v]
        if modo != "bb" or promissora(len(atual), novo):   # ePromissora
            busca(novo)
        atual.pop()
        # valor 0
        resto = P & ~(1 << v)
        if modo != "bb" or promissora(len(atual), resto):  # ePromissora
            busca(resto)

    try:
        if alvo is not None and len(st["melhor"]) >= alvo:
            raise _Fim   # a solução inicial gulosa já atinge o alvo
        if modo == "be":
            busca_be(0)
        else:
            busca((1 << n) - 1)
    except _Fim:
        pass
    return sorted(ordem[v] for v in st["melhor"]), st["nos"]


def eh_clique(adj, vs):
    return all((adj[a] >> b) & 1 for i, a in enumerate(vs) for b in vs[i + 1:])


def resolver_clique(adj):
    ini = time.perf_counter()
    clique, nos = clique_maximo(adj)
    return clique, nos, time.perf_counter() - ini


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python clique.py <arquivo_de_entrada.txt>")
    adj = ler_grafo(sys.argv[1])
    clique, nos, t = resolver_clique(adj)
    assert eh_clique(adj, clique)
    print(f"Clique máximo (tamanho {len(clique)}): vértices {' '.join(str(v+1) for v in clique)}")
    print(f"Nós explorados no B&B: {nos}")
    print(f"Tempo de execução: {t:.6f} s")
