"""SAT por redução ao 3-SAT e depois ao Clique.  Uso: python sat.py formula.txt"""
import sys, time
from sat3 import ler_formula
from sat3 import resolver_3sat, verificar, imprimir


def sat_para_3sat(n, clausulas):
    """Cláusula (l1 ∨ ... ∨ lk), k > 3, vira (l1∨l2∨y1)(¬y1∨l3∨y2)...(¬y_{k-3}∨l_{k-1}∨l_k)
    com k-3 variáveis novas y. Cláusulas com k <= 3 ficam inalteradas (3-SAT aceita "no máximo 3").
    Equisatisfazível; tamanho final O(soma dos k) => tempo e espaço lineares."""
    prox = n
    novas = []
    for c in clausulas:
        k = len(c)
        if k <= 3:
            novas.append(list(c))
            continue
        prox += 1
        y = prox
        novas.append([c[0], c[1], y])
        for i in range(2, k - 2):
            prox += 1
            novas.append([-y, c[i], prox])
            y = prox
        novas.append([-y, c[k - 2], c[k - 1]])
    return prox, novas


def resolver_sat(n, clausulas):
    n3, cls3 = sat_para_3sat(n, clausulas)
    sat, atrib, nos, tam = resolver_3sat(n3, cls3)
    if sat:
        atrib = {v: atrib[v] for v in range(1, n + 1)}  # descarta variáveis auxiliares
    return sat, atrib, nos, tam, len(cls3)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python sat.py <arquivo_de_entrada.txt>")
    n, cls = ler_formula(sys.argv[1])
    ini = time.perf_counter()
    sat, atrib, nos, _, _ = resolver_sat(n, cls)
    t = time.perf_counter() - ini
    imprimir(n, cls, sat, atrib, nos, t)
