"""
Gabriel Mateus Souza - RA 832254
Letícia Ramos Fernandes - RA 834748
Otávio Inácio de Oliveira - RA 831718

link vídeo: 
"""

import sys

def carregarDicionario(caminho: str) -> set:
    dicionario = set()
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavra = linha.strip().lower()
            if palavra.isalpha():
                dicionario.add(palavra)
    return dicionario


def extrairPalavras(texto: str)-> list[tuple[int, int, str]]:
    linhas = texto.split('\n')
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
    
def distanciaLevenshtein(a : str, b: str)-> int: 
    return

def sugerirCorrecoes(palavra: str, dicionario: set, k: int = 3) -> list[tuple[str, int]]:
    tuplas = []

    for registro in dicionario:
        distancia = distanciaLevenshtein(palavra, registro)
        tuplas.append((registro, distancia))

    tuplas.sort(key=lambda x: (x[1], x[0]))

    return tuplas[:k]


def escrever_saida(palavras_desconhecidas,sugestoes_desconhecidas,total_palavras: int,arquivo_saida: str,) -> None:
    with open(arquivo_saida, "w", encoding="utf-8") as f:
        f.write(f"TOTAL_PALAVRAS {total_palavras}\n")
        f.write(f"TOTAL_DESCONHECIDAS {len(palavras_desconhecidas)}\n")


        for i in range(len(palavras_desconhecidas)):
            palavra, linha, coluna = palavras_desconhecidas[i]
            sugestoes = sugestoes_desconhecidas[i]
            
            f.write(f"{linha} {coluna} {palavra} {len(sugestoes)}\n")

            for candidata, distancia in sugestoes:
                f.write(f"{candidata} {distancia}\n")


if __name__ == "__main__":
    """
    python corretor.py br-utf8.txt entrada.txt saida.txt

    """

    if len(sys.argv) < 4:
        print(
            "O comando deve ser no formato 'python corretor.py br-utf8.txt entrada.txt saida.txt'"
        )
        exit(0)

    arquivo_dicionario = sys.argv[1]
    arquivo_entrada= sys.argv[2]
    arquivo_saida = sys.argv[3] 

    dicionario = set()
    dicionario = carregarDicionario(arquivo_dicionario)

    with open(arquivo_entrada, "r", encoding="utf-8") as f:
        texto = f.read()

    palavras_texto = extrairPalavras(texto)

    palavras_desconhecidas = []
    sugestoes_desconhecidas = []
    for linha, coluna, palavra in palavras_texto:
        if palavra.lower() not in dicionario:
            sugestoes = sugerirCorrecoes(palavra.lower(), dicionario, 3)
            palavras_desconhecidas.append((palavra, linha, coluna))
            sugestoes_desconhecidas.append(sugestoes)

    escrever_saida(palavras_desconhecidas, sugestoes_desconhecidas, len(palavras_texto), arquivo_saida)
