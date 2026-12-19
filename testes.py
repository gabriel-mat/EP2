"""
Gabriel Mateus Souza - RA 832254
Letícia Ramos Fernandes - RA 834748
Otávio Inácio de Oliveira - RA 831718
"""

import sys
import tempfile
from pathlib import Path
from difflib import unified_diff

from corretor import (
    carregarDicionario,
    extrairPalavras,
    sugerirCorrecoes,
    formatar_saida,
)


testes = [
    {
        "nome": "Teste 00 - Exemplo",
        "entrada": "testes/entrada.txt",
        "saida_esperada": "testes/saida_esperada.txt",
    },
    {
        "nome": "Teste 01 - Entrada vazia",
        "entrada": "testes/entrada01.txt",
        "saida_esperada": "testes/saida_esperada1.txt",
    },
    {
        "nome": "Teste 02 - Texto sem letras",
        "entrada": "testes/entrada02.txt",
        "saida_esperada": "testes/saida_esperada2.txt",
    },
    {
        "nome": "Teste 03 - Texto inteiramente reconhecido",
        "entrada": "testes/entrada03.txt",
        "saida_esperada": "testes/saida_esperada3.txt",
    },
    {
        "nome": "Teste 04 - Texto com vários parágrafos e linhas vazias",
        "entrada": "testes/entrada04.txt",
        "saida_esperada": "testes/saida_esperada4.txt",
    },
    {
        "nome": "Teste 05 - Texto com maiúsculas e minúsculas",
        "entrada": "testes/entrada05.txt",
        "saida_esperada": "testes/saida_esperada5.txt",
    },
    {
        "nome": "Teste 06 - Texto com palavras acentuadas",
        "entrada": "testes/entrada06.txt",
        "saida_esperada": "testes/saida_esperada6.txt",
    },
    {
        "nome": "Teste 07 - Texto com pontuação junto às palavras",
        "entrada": "testes/entrada07.txt",
        "saida_esperada": "testes/saida_esperada7.txt",
    },
    {
        "nome": "Teste 08 - Texto com números, hífens e apóstrofos como separadores",
        "entrada": "testes/entrada08.txt",
        "saida_esperada": "testes/saida_esperada8.txt",
    },
    {
        "nome": "Teste 09 - Texto com espaços e tabulações",
        "entrada": "testes/entrada09.txt",
        "saida_esperada": "testes/saida_esperada9.txt",
    },
    {
        "nome": "Teste 10 - Palavra desconhecida repetida na mesma linha e em linhas diferentes",
        "entrada": "testes/entrada10.txt",
        "saida_esperada": "testes/saida_esperada10.txt",
    },
    {
        "nome": "Teste 11 - Inserção, remoção e substituição",
        "entrada": "testes/entrada11.txt",
        "saida_esperada": "testes/saida_esperada11.txt",
    },
    {
        "nome": "Teste 12 - Combinação de operações",
        "entrada": "testes/entrada12.txt",
        "saida_esperada": "testes/saida_esperada12.txt",
    },
    {
        "nome": "Teste 13 - Empates entre mais de três candidatas",
        "entrada": "testes/entrada13.txt",
        "saida_esperada": "testes/saida_esperada13.txt",
    },
]


def executar_teste(teste, dicionario, diretorio_temporario):
    """
    Executa o corretor para uma entrada
    e compara o resultado com a saída esperada.
    """

    with open(teste["entrada"], "r", encoding="utf-8") as arquivo:
        texto = arquivo.read()

    palavras_texto = extrairPalavras(texto)

    palavras_desconhecidas = []
    sugestoes_desconhecidas = []

    # Guarda sugestões já calculadas para evitar repetições
    cache = {}

    for linha, coluna, palavra in palavras_texto:
        palavra_minuscula = palavra.lower()

        if palavra_minuscula not in dicionario:
            if palavra_minuscula not in cache:
                cache[palavra_minuscula] = sugerirCorrecoes(
                    palavra_minuscula, dicionario, 3
                )

            palavras_desconhecidas.append((linha, coluna, palavra))
            sugestoes_desconhecidas.append(cache[palavra_minuscula])

    # Gera a saída em um arquivo temporário.
    obtido = formatar_saida(
        palavras_desconhecidas, sugestoes_desconhecidas, len(palavras_texto)
    )

    with open(teste["saida_esperada"], "r", encoding="utf-8") as arquivo:
        esperado = arquivo.read()

    return esperado, obtido


if __name__ == "__main__":
    caminho_dicionario = sys.argv[1] if len(sys.argv) > 1 else "br-utf8.txt"

    dicionario = carregarDicionario(caminho_dicionario)

    aprovados = 0
    reprovados = 0

    with tempfile.TemporaryDirectory() as diretorio:
        diretorio_temporario = Path(diretorio)

        for teste in testes:
            esperado, obtido = executar_teste(teste, dicionario, diretorio_temporario)

            if obtido == esperado:
                print(f"{teste['nome']}: OK\n")
                aprovados += 1

            else:
                print(f"{teste['nome']}: FALHOU")
                reprovados += 1

                diferenca = unified_diff(
                    esperado.splitlines(keepends=True),
                    obtido.splitlines(keepends=True),
                    fromfile="Saída esperada",
                    tofile="Saída obtida",
                )

                print("".join(diferenca))

    print("\n========== RESULTADO DOS TESTES ==========")
    print(f"Aprovados: {aprovados}")
    print(f"Reprovados: {reprovados}")
    print(f"Total: {aprovados + reprovados}")

