"""
Gabriel Mateus Souza - RA 832254
Letícia Ramos Fernandes - RA 834748
Otávio Inácio de Oliveira - RA 831718

link vídeo:
"""

import sys

# Carrega o dicionário, mantendo apenas palavras válidas e sem repetições
def carregarDicionario(caminho: str) -> set:
    dicionario = set()
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavra = linha.strip().lower()
            if palavra.isalpha():
                dicionario.add(palavra)
    return dicionario

# Extrai as palavras do texto, registrando sua linha e coluna inicial
def extrairPalavras(texto: str) -> list[tuple[int, int, str]]:
    linhas = texto.splitlines()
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

# Calcula a distância de Levenshtein entre duas palavras usando programação dinâmica
# através da construção e o preenchimento iterativo de uma tabela bidimensional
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

# Encontra as k palavras mais próximas, ordenando por distância e ordem alfabética
def sugerirCorrecoes(
    palavra: str, dicionario: set, k: int = 3
) -> list[tuple[str, int]]:
    # Encontra as k palavras mais próximas, ordenando por distância e ordem alfabética
    cache = {}

    memo = cache.get(palavra)

    if memo is not None:
        return memo

    tuplas = []

    for registro in dicionario:
        distancia = distanciaLevenshtein(palavra, registro)
        tuplas.append((registro, distancia))

    tuplas.sort(key=lambda x: (x[1], x[0]))

    cache[palavra] = tuplas[:k]

    return cache[palavra]

# Formata os resultados no padrão de saída definido pelo enunciado
def formatar_saida(
    palavras_desconhecidas: list[tuple[int, int, str]],
    sugestoes_desconhecidas: list[list[tuple[str, int]]],
    total_palavras: int
) ->  str:

    linhas = [
        f"TOTAL_PALAVRAS {total_palavras}",
        f"TOTAL_DESCONHECIDAS {len(palavras_desconhecidas)}",
    ]

    for i in range(len(palavras_desconhecidas)):
        linha, coluna, palavra = palavras_desconhecidas[i]
        sugestoes = sugestoes_desconhecidas[i]

        linhas.append(f"{linha} {coluna} {palavra} {len(sugestoes)}")

        for candidata, distancia in sugestoes:
            linhas.append(f"{candidata} {distancia}")

    return "\n".join(linhas) + "\n"

# Escreve o resultado formatado no arquivo de saída
def escrever_saida(
    palavras_desconhecidas: list[tuple[int, int, str]],
    sugestoes_desconhecidas: list[list[tuple[str, int]]],
    total_palavras: int,
    arquivo_saida: str
) -> None:

    saida = formatar_saida(
        palavras_desconhecidas, sugestoes_desconhecidas, total_palavras
    )

    with open(arquivo_saida, "w", encoding="utf-8") as f:
        f.write(saida)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(
            "O comando deve ser no formato 'python corretor.py br-utf8.txt entrada.txt saida.txt'"
        )
        exit(0)

    arquivo_dicionario = sys.argv[1]
    arquivo_entrada = sys.argv[2]
    arquivo_saida = sys.argv[3]

    dicionario = carregarDicionario(arquivo_dicionario)

    with open(arquivo_entrada, "r", encoding="utf-8") as f:
        texto = f.read()

    palavras_texto = extrairPalavras(texto)

    palavras_desconhecidas = []
    sugestoes_desconhecidas = []
    for linha, coluna, palavra in palavras_texto:
        if palavra.lower() not in dicionario:
            sugestoes = sugerirCorrecoes(palavra.lower(), dicionario, 3)
            palavras_desconhecidas.append((linha, coluna, palavra))
            sugestoes_desconhecidas.append(sugestoes)

    escrever_saida(
        palavras_desconhecidas,
        sugestoes_desconhecidas,
        len(palavras_texto),
        arquivo_saida,
    )
