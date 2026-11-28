# Trabalho Prático – Projeto e Análise de Algoritmos (UFOP)

Python 3, só biblioteca padrão (nada para instalar). Um problema por pasta; cada pasta é independente.

| Pasta | Programa | Como rodar (dentro da pasta) | Estratégia |
|---|---|---|---|
| `1_clique/` | `clique.py` | `python clique.py instancias/clique_2.txt` | Branch and Bound |
| `2_conjunto_independente/` | `conjunto_independente.py` | `python conjunto_independente.py instancias/ci_2.txt` | Redução ao Clique (grafo complementar) |
| `3_3sat/` | `sat3.py` | `python sat3.py instancias/sat3_2.txt` | Redução 3-SAT -> Clique (Karp) |
| `4_sat/` | `sat.py` | `python sat.py instancias/sat_2.txt` | Redução SAT -> 3-SAT -> Clique |

Em cada pasta:
- `instancias/*.txt` = ENTRADAS (3 instâncias, formato do enunciado).
  - Grafo: 1ª linha = nº de vértices; depois matriz de adjacência 0/1.
  - Fórmula: 1ª linha = nº de variáveis; cada linha = uma cláusula (1 = variável positiva, 0 = negada, -1 = ausente).
- `saidas.txt` = SAÍDAS reais do programa nessas instâncias (solução, nós do B&B, tempo).
- `clique.py` aparece copiado nas pastas 2, 3 e 4 porque as reduções chamam o B&B do Clique.

Vértices e variáveis são numerados a partir de 1 na saída.

## extras/
- `executar_tudo.py`: roda tudo e imprime as tabelas do relatório (`resultados.md` é a saída).
- `validar_forca_bruta.py`: compara os algoritmos com força bruta em casos pequenos aleatórios.
- `gerar_instancias.py`: recria as instâncias (sementes fixas).

## O que entregar no Moodle
Códigos (pastas 1 a 4), instâncias (dentro das pastas) e o relatório (Word ou PDF exportado do doc).
