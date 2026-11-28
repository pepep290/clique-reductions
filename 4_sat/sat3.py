"""3-SAT por redução ao Clique (Karp).  Uso: python sat3.py formula.txt"""
import sys, time
from clique import clique_maximo


def ler_formula(caminho):
    """Lê fórmula CNF: 1ª linha = nº de variáveis n; cada linha seguinte = uma cláusula
    com n valores (1 = literal positivo, 0 = literal negado, -1 = ausente).
    Retorna (n, cláusulas) com literais inteiros: +v (positivo) ou -v (negado), v >= 1."""
    with open(caminho) as f:
        linhas = [l.split() for l in f if l.strip()]
    n = int(linhas[0][0])
    clausulas = []
    for lin in linhas[1:]:
        if len(lin) != n:
            raise ValueError(f"Cláusula com {len(lin)} colunas; esperado {n}")
        cl = []
        for v, x in enumerate(lin, start=1):
            if x == "1":
                cl.append(v)
            elif x == "0":
                cl.append(-v)
        clausulas.append(cl)
    return n, clausulas


def verificar(clausulas, atrib):
    """atrib: dict var -> bool."""
    return all(any(atrib[abs(l)] == (l > 0) for l in c) for c in clausulas)


def sat3_para_clique(clausulas):
    """Constrói G: um vértice por (cláusula i, literal j). Aresta entre vértices de
    cláusulas DIFERENTES cujos literais NÃO são complementares. A fórmula (m cláusulas)
    é satisfazível  <=>  G possui clique de tamanho m.  Tamanho: |V| <= 3m, |E| = O(m²)."""
    vertices = []  # (índice da cláusula, literal)
    for i, c in enumerate(clausulas):
        for l in c:
            vertices.append((i, l))
    N = len(vertices)
    tudo = (1 << N) - 1
    mask_clausula = {}
    mask_literal = {}
    for idx, (i, l) in enumerate(vertices):
        mask_clausula[i] = mask_clausula.get(i, 0) | (1 << idx)
        mask_literal[l] = mask_literal.get(l, 0) | (1 << idx)
    adj = []
    for (i, l) in vertices:
        adj.append(tudo & ~mask_clausula[i] & ~mask_literal.get(-l, 0))
    return adj, vertices


def resolver_3sat(n, clausulas):
    """Retorna (satisfazivel, atribuicao, nós, tamanho do grafo)."""
    m = len(clausulas)
    if any(len(c) > 3 for c in clausulas):
        raise ValueError("Instância não é 3-SAT (cláusula com mais de 3 literais)")
    if m == 0:
        return True, {v: True for v in range(1, n + 1)}, 0, 0
    if any(len(c) == 0 for c in clausulas):
        return False, None, 0, 0  # cláusula vazia: insatisfazível (nenhum vértice a escolher)
    adj, vertices = sat3_para_clique(clausulas)
    clique, nos = clique_maximo(adj, alvo=m)  # clique nunca passa de m: para ao atingir m
    if len(clique) < m:
        return False, None, nos, len(vertices)
    atrib = {v: True for v in range(1, n + 1)}  # variáveis livres: valor arbitrário
    for idx in clique:
        l = vertices[idx][1]
        atrib[abs(l)] = l > 0
    return True, atrib, nos, len(vertices)


def imprimir(n, clausulas, sat, atrib, nos, t, orig_n=None):
    if sat:
        assert verificar(clausulas, atrib)
        print("Fórmula SATISFAZÍVEL")
        for v in range(1, (orig_n or n) + 1):
            print(f"  x{v} = {'V' if atrib[v] else 'F'}")
    else:
        print("Fórmula INSATISFAZÍVEL (não existe atribuição)")
    print(f"Nós explorados no B&B: {nos}")
    print(f"Tempo de execução: {t:.6f} s")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python sat3.py <arquivo_de_entrada.txt>")
    n, cls = ler_formula(sys.argv[1])
    ini = time.perf_counter()
    try:
        sat, atrib, nos, _ = resolver_3sat(n, cls)
    except ValueError as e:
        sys.exit(f"Erro: {e}. Use sat.py para fórmulas com cláusulas maiores.")
    t = time.perf_counter() - ini
    imprimir(n, cls, sat, atrib, nos, t)
