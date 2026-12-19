"""
Gabriel Mateus Souza - RA 832254
Letícia Ramos Fernandes - RA 834748
Otávio Inácio de Oliveira - RA 831718

link vídeo:
"""


def carregarDicionario(caminho: str) -> set:
    dicionario = set()
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavra = linha.strip().lower()
            if palavra.isalpha():
                dicionario.add(palavra)
    return dicionario


def extrairPalavras(texto: str) -> list[tuple[int, int, str]]:
    linhas = texto.split("\n")
    linha = 1
    tuplas = []

    for oracao in linhas:
        coluna = 1
        palavra = ""
        for c in oracao:
            if not c.isalpha():
                if palavra:
                    tuplas.append((linha, colunaInicial, palavra))
                    palavra = ""
            else:
                if not palavra:
                    colunaInicial = coluna
                palavra += c
            coluna += 1

        if palavra:
            tuplas.append((linha, colunaInicial, palavra))

        linha += 1

    return tuplas


def distanciaLevenshtein(a: str, b: str) -> int:
    x, y = len(a), len(b)

    tab = [[0] * (y + 1) for _ in range(x + 1)]

    # Casos básicos (alguma sequência vazia)
    for l in range(x + 1):
        tab[l][0] = l
    for c in range(y + 1):
        tab[0][c] = c

    # Recorrência
    for l in range(1, x + 1):
        for c in range(1, y + 1):
            custo = 0 if a[l - 1] == b[c - 1] else 1

            tab[l][c] = min(
                tab[l - 1][c - 1] + custo,  # manutenção ou substituição
                tab[l - 1][c] + 1,  # remoção de a[l - 1]
                tab[l][c - 1] + 1,  # inserção de b[c - 1]
            )

    return tab[x][y]


def sugerirCorrecoes(
    palavra: str, dicionario: set, k: int = 3
) -> list[tuple[str, int]]:
    tuplas = []

    for registro in dicionario:
        distancia = distanciaLevenshtein(palavra, registro)
        tuplas.append((registro, distancia))

    tuplas.sort(key=lambda x: (x[1], x[0]))

    return tuplas[:k]

