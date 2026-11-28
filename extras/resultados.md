| Problema | Instância | Entrada | Resultado | Nós B&B | Tempo (s) |
|---|---|---|---|---|---|
| Clique | clique_1 | n=9 | |K|=3 | 6 | 0.0000 |
| Clique | clique_2 | n=50 | |K|=8 | 41 | 0.0007 |
| Clique | clique_3 | n=150 | |K|=12 | 23145 | 0.3852 |
| Conj. Indep. | ci_1 | n=9 | |S|=5 | 1 | 0.0000 |
| Conj. Indep. | ci_2 | n=50 | |S|=7 | 94 | 0.0011 |
| Conj. Indep. | ci_3 | n=150 | |S|=13 | 12202 | 0.2368 |
| 3-SAT | sat3_1 | n=3, m=5, |V(G)|=12 | UNSAT | 4 | 0.0000 |
| 3-SAT | sat3_2 | n=12, m=40, |V(G)|=120 | SAT | 67 | 0.0027 |
| 3-SAT | sat3_3 | n=12, m=45, |V(G)|=135 | SAT | 61507 | 0.6242 |
| SAT | sat_1 | n=5, m=8 -> m3=8, |V(G)|=24 | UNSAT | 45 | 0.0002 |
| SAT | sat_2 | n=10, m=25 -> m3=62, |V(G)|=186 | SAT | 116 | 0.0071 |
| SAT | sat_3 | n=8, m=16 -> m3=34, |V(G)|=102 | SAT | 38035 | 0.5213 |

Escalabilidade (Clique, G(n,p), média de 5 grafos, semente fixa)

| n | p | tamanho médio do clique | nós médios | tempo médio (s) |
|---|---|---|---|---|
| 50 | 0.5 | 7.6 | 55 | 0.0008 |
| 100 | 0.5 | 9.6 | 729 | 0.0137 |
| 150 | 0.5 | 10.2 | 4101 | 0.0805 |
| 200 | 0.5 | 11.0 | 14370 | 0.3250 |
| 50 | 0.7 | 11.4 | 184 | 0.0023 |
| 100 | 0.7 | 14.6 | 7518 | 0.1293 |
| 150 | 0.7 | 16.4 | 99831 | 2.0316 |

Evolução Exaustiva -> Backtracking -> Branch-and-Bound (Clique, G(n,0.5), média de 5 grafos)

| n | Exaustiva: nós | Backtracking: nós | B&B: nós | tempo Exaust. (s) | tempo Backtr. (s) | tempo B&B (s) |
|---|---|---|---|---|---|---|
| 12 | 8191 | 135 | 3 | 0.0029 | 0.0000 | 0.0000 |
| 16 | 131071 | 368 | 4 | 0.0555 | 0.0001 | 0.0000 |
| 20 | 2097151 | 536 | 6 | 0.8592 | 0.0002 | 0.0001 |
FIM
