"""Gera as instâncias em instancias/ (sementes fixas => reprodutível)."""
import random, itertools, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PASTAS = {"clique_": "1_clique", "ci_": "2_conjunto_independente", "sat3_": "3_3sat", "sat_": "4_sat"}


def caminho(nome):
    pref = "sat3_" if nome.startswith("sat3_") else next(p for p in PASTAS if nome.startswith(p))
    return os.path.join(RAIZ, PASTAS[pref], "instancias", nome + ".txt")



def grafo(nome, n, p, seed):
    r = random.Random(seed)
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if r.random() < p:
                m[i][j] = m[j][i] = 1
    with open(caminho(nome), "w") as f:
        f.write(f"{n}\n")
        for l in m:
            f.write(" ".join(map(str, l)) + "\n")


def formula(nome, n, clausulas):
    with open(caminho(nome), "w") as f:
        f.write(f"{n}\n")
        for c in clausulas:
            lin = [-1] * n
            for l in c:
                lin[abs(l) - 1] = 1 if l > 0 else 0
            f.write(" ".join(map(str, lin)) + "\n")


def planted(n, m, kmin, kmax, seed):
    """Fórmula com solução plantada (garantidamente satisfazível)."""
    r = random.Random(seed)
    sol = [r.random() < .5 for _ in range(n + 1)]
    cls = []
    while len(cls) < m:
        k = r.randint(kmin, kmax)
        vs = r.sample(range(1, n + 1), k)
        c = [v if r.random() < .5 else -v for v in vs]
        if any(sol[abs(l)] == (l > 0) for l in c):
            cls.append(c)
    return cls


def aleatoria(n, m, k, seed):
    r = random.Random(seed)
    return [[v if r.random() < .5 else -v for v in r.sample(range(1, n + 1), k)] for _ in range(m)]


def main():
    [os.makedirs(os.path.join(RAIZ, p, "instancias"), exist_ok=True) for p in PASTAS.values()]
    # Clique (3 instâncias)
    open(caminho("clique_1"), "w").write("""9
    0 0 1 0 0 0 0 0 0
    0 0 1 0 0 0 0 0 0
    1 1 0 1 1 0 0 0 0
    0 0 1 0 0 0 1 0 0
    0 0 1 0 0 1 0 1 0
    0 0 0 0 1 0 0 0 0
    0 0 0 1 0 0 0 1 1
    0 0 0 0 1 0 1 0 1
    0 0 0 0 0 0 1 1 0
    """)  # exemplo do enunciado
    grafo("clique_2", 50, 0.5, 2)
    grafo("clique_3", 150, 0.6, 3)
    # Conjunto independente (3 instâncias)
    open(caminho("ci_1"), "w").write(open(caminho("clique_1")).read())
    grafo("ci_2", 50, 0.5, 12)
    grafo("ci_3", 150, 0.4, 13)
    # 3-SAT (3 instâncias): exemplo do enunciado (insatisfazível), planted, aleatória
    formula("sat3_1", 3, [[1, 2, 3], [1, -2], [2, -3], [3, -1], [-1, -2, -3]])
    formula("sat3_2", 12, planted(12, 40, 3, 3, 5))
    formula("sat3_3", 12, aleatoria(12, 45, 3, 3))
    # SAT (3 instâncias): clauses de tamanho variado
    formula("sat_1", 5, [list(s) for s in itertools.product(*[(v, -v) for v in (1, 2, 3)])])  # 8 cláusulas sobre x1..x3: insat.
    formula("sat_2", 10, planted(10, 25, 3, 6, 3))
    formula("sat_3", 8, planted(8, 16, 3, 5, 1))


if __name__ == "__main__":
    main()
