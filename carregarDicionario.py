def carregarDicionario(caminho):
    dicionario = set()
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavra = linha.strip().lower()
            if palavra.isalpha():
                dicionario.add(palavra)
    return dicionario
