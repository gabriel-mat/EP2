# EP2 — Corretor Ortográfico Baseado em Distância de Levenshtein

**Projeto e Análise de Algoritmos — Bacharelado em Ciência da Computação, UFSCar**

Prof. Dr. Eduardo Takeo Ueda

**Autores**

- Gabriel Mateus Souza — RA 832254
- Letícia Ramos Fernandes — RA 834748
- Otávio Inácio de Oliveira — RA 831718

**Vídeo da apresentação:** [link do vídeo]

## Visão Geral do Problema

O problema consiste em implementar um corretor ortográfico capaz de identificar palavras que não estão presentes em um dicionário e sugerir possíveis correções com base na proximidade entre as sequências de caracteres.

Para medir essa proximidade, utiliza-se a distância de Levenshtein, que corresponde ao menor número de operações necessárias para transformar uma palavra em outra. São consideradas três operações, todas com custo 1: inserção, remoção e substituição de caracteres. A manutenção de um caractere igual possui custo 0.

O programa recebe um texto e um dicionário de palavras em português brasileiro. Para cada ocorrência de uma palavra ausente do dicionário, são selecionadas até três sugestões com as menores distâncias de Levenshtein.

As sugestões são ordenadas por distância crescente e, em caso de empate, pela ordem lexicográfica padrão das strings em Python.

## Execução e Formatos de Arquivo

**Requisitos:** Python 3.15.2. O programa utiliza apenas módulos da biblioteca padrão do Python.

Para executar o programa, a partir da pasta do projeto:

```bash
python corretor.py br-utf8.txt entrada.txt saida.txt
```

Os três argumentos são obrigatórios:

- `br-utf8.txt`: arquivo do dicionário fornecido junto com o enunciado;
- `entrada.txt`: arquivo contendo o texto a ser analisado;
- `saida.txt`: arquivo em que será escrito o relatório de sugestões.

**Entrada:** o arquivo contém o texto completo a ser analisado, podendo possuir uma ou mais linhas, parágrafos, linhas vazias, letras maiúsculas, acentos, pontuação e números. Não há cabeçalho ou contagem inicial de palavras.

**Saída:** o relatório começa com duas linhas:

```text
TOTAL_PALAVRAS p
TOTAL_DESCONHECIDAS q
```

Em seguida, para cada ocorrência desconhecida, é apresentado um bloco contendo a posição da palavra no texto, sua grafia original, a quantidade de sugestões e as respectivas candidatas e distâncias:

```text
linha coluna palavra_original s
candidata1 distancia1
candidata2 distancia2
candidata3 distancia3
```

As ocorrências são apresentadas na ordem em que aparecem no texto. Palavras repetidas são consideradas individualmente no relatório.

Se não houver palavras desconhecidas, a saída contém somente os dois totais. Para um texto sem palavras, ambos serão zero.

### Exemplo de execução

```bash
python corretor.py br-utf8.txt entrada.txt saida.txt
```

Exemplo de entrada:

```text
Minha terra tem palmeirass,
Onde cnta o Sabiá;
As aves, que aquu gorjeiam,
Não gorjeiam como lá.
```

Exemplo de saída:

```text
TOTAL_PALAVRAS 17
TOTAL_DESCONHECIDAS 4
1 17 palmeirass 3
palmeiras 1
palmeira 2
baleeiras 3
2 6 cnta 3
anta 1
canta 1
cata 1
2 13 Sabiá 3
sabia 1
saciá 1
adiá 2
3 14 aquu 3
aqui 1
acua 2
acue 2
```

## Organização e Funcionamento do Programa

Todo o código está em `corretor.py`. A implementação está organizada em funções, cada uma responsável por uma etapa do processamento.

### Carregamento do Dicionário

A função `carregarDicionario(caminho)` realiza a leitura do arquivo do dicionário e retorna um conjunto (`set`) de palavras distintas.

Durante a leitura:

- Cada linha é convertida para minúsculas utilizando `lower()`.
- Os espaços das extremidades são removidos com `strip()`.
- Entradas vazias ou que não sejam formadas exclusivamente por letras são descartadas, utilizando `isalpha()`.
- As palavras são armazenadas em um conjunto, eliminando automaticamente as repetições.

Os acentos e a cedilha são preservados, conforme as especificações do EP.

### Extração das Palavras

A função `extrairPalavras(texto)` percorre o texto linha por linha e identifica as sequências máximas de caracteres alfabéticos.

Uma palavra começa quando é encontrado um caractere alfabético após um separador e termina quando é encontrado um caractere que não seja uma letra ou quando a linha acaba.

Para cada palavra identificada, são armazenadas três informações:

- **Linha:** número da linha em que a palavra aparece, começando em 1.
- **Coluna:** posição do primeiro caractere da palavra na linha, também começando em 1.
- **Palavra:** sequência de caracteres na grafia original do texto.

As posições são calculadas considerando caracteres, e não bytes. Espaços, tabulações e pontuações são contabilizados como caracteres.

A função retorna uma lista de triplas `(linha, coluna, palavra)`, mantendo a ordem de leitura do texto.

### Cálculo da Distância de Levenshtein

A função `distanciaLevenshtein(a, b)` é responsável por calcular a distância entre duas sequências de caracteres utilizando Programação Dinâmica.

**[    
    EXPLICAÇÃO DA IMPLEMENTAÇÃO:     
    - Significado das células da tabela e definição dos subproblemas.
    - Casos básicos e inicialização da primeira linha e da primeira coluna.
    - Recorrência utilizada e justificativa de sua correção.
    - Ordem de preenchimento da tabela.
    - Exemplo de cálculo, ilustrando o preenchimento das células.
    - Análise de complexidade de tempo e espaço. 
]**

### Seleção das Sugestões

A função `sugerirCorrecoes(palavra, dicionario, k=3)` recebe uma palavra desconhecida, o conjunto de palavras do dicionário e a quantidade máxima de sugestões desejadas.

Para cada palavra do dicionário, a função:

1. Calcula a distância de Levenshtein entre a palavra desconhecida e a candidata, utilizando `distanciaLevenshtein`.
2. Armazena um par `(candidata, distancia)` em uma lista.
3. Ordena a lista pela distância crescente e, em caso de empate, pela ordem lexicográfica da candidata.
4. Retorna as primeiras `k` candidatas.

Como não existe limite máximo de distância, todas as palavras do dicionário são consideradas candidatas.

### Processamento Principal

O programa principal executa as seguintes etapas:

1. Lê os argumentos informados na execução.
2. Carrega o dicionário por meio de `carregarDicionario`.
3. Lê integralmente o arquivo de entrada.
4. Extrai as palavras e suas posições com `extrairPalavras`.
5. Percorre as ocorrências extraídas e consulta cada palavra no dicionário, utilizando sua versão em minúsculas.
6. Para cada ocorrência desconhecida, chama `sugerirCorrecoes` para obter as três sugestões mais próximas.
7. Armazena as ocorrências desconhecidas e suas respectivas sugestões.
8. Gera o relatório final e grava o resultado no arquivo de saída.

A grafia original das palavras é preservada para o relatório, enquanto a versão em minúsculas é utilizada nas consultas e nos cálculos de distância.

### Formatação da Saída

A função `formatar_saida` organiza as informações em uma única string, seguindo exatamente o formato especificado no enunciado.

A função `escrever_saida` utiliza o resultado da formatação para gravar o relatório no arquivo de saída, com codificação UTF-8.

## Correção e Análise de Complexidade

### Correção do Cálculo da Distância de Levenshtein

**[    JUSTIFICATIVA DA CORREÇÃO DA RECORRÊNCIA     ]**

### Correção do Processamento do Texto

A extração das palavras percorre cada linha do texto, identificando sequências máximas de caracteres alfabéticos. Dessa forma, cada palavra é identificada individualmente, respeitando os separadores definidos no enunciado.

Como a posição inicial é armazenada no momento em que o primeiro caractere de cada palavra é encontrado, a função também preserva corretamente as coordenadas de linha e coluna.

Além disso, como as palavras são armazenadas na ordem em que são encontradas, o processamento posterior mantém a ordem de ocorrência exigida pelo relatório.

### Complexidade de Tempo

Para analisar a complexidade do programa, consideramos as seguintes variáveis:

- $L$: quantidade total de caracteres do texto de entrada.
- $P$: quantidade total de ocorrências de palavras extraídas do texto.
- $D$: quantidade de palavras distintas no dicionário.
- $C$: quantidade total de caracteres das palavras do dicionário.
- $U$: quantidade de ocorrências de palavras desconhecidas no texto.
- $m$: comprimento de uma palavra desconhecida.
- $n$: comprimento de uma palavra candidata do dicionário.

**Carregamento do dicionário**

A função `carregarDicionario` percorre todas as linhas do arquivo, realizando operações de remoção de espaços, conversão para minúsculas e verificação dos caracteres.

Considerando $C$ como a quantidade total de caracteres das entradas do dicionário, o custo de leitura e processamento é $\Theta(C)$.

A inserção das palavras no conjunto permite consultas de pertencimento em tempo esperado $O(1)$ por palavra.

**Extração das palavras**

A função `extrairPalavras` percorre cada caractere do texto uma única vez, identificando as palavras e suas posições.

Portanto, sua complexidade de tempo é:

$$\Theta(L)$$

**Consulta das palavras no dicionário**

O programa percorre as $P$ ocorrências extraídas e verifica se cada palavra pertence ao conjunto do dicionário.

Considerando o custo esperado constante de consulta em um conjunto Python, essa etapa possui complexidade esperada:

$$O(P)$$

**Seleção e ordenação das sugestões**

Para cada ocorrência desconhecida, a função `sugerirCorrecoes` percorre as $D$ palavras distintas do dicionário e calcula a distância entre a palavra desconhecida e cada candidata.

Para uma palavra desconhecida de comprimento $m$ e uma candidata de comprimento $n$, o cálculo da distância possui complexidade:

$$\Theta((m+1)(n+1))$$

Assim, para uma ocorrência desconhecida, o custo de calcular todas as distâncias é:

$$\Theta\left(\sum_{w \in dicionario}(m+1)(|w|+1)\right)$$

Após os cálculos, a lista com as $D$ candidatas é ordenada. Como a ordenação utiliza `sort()` do Python, seu custo é $O(D\log D)$ no pior caso.

Para as $U$ ocorrências desconhecidas, considerando os comprimentos individuais das palavras, o custo total dessa etapa é:

$$O\left(\sum_{u=1}^{U}\sum_{w \in dicionario}(|u|+1)(|w|+1)+UD\log D\right)$$

**Complexidade total**

Somando as etapas, a complexidade de tempo esperada do programa é:

$$O\left(C+L+P+\sum_{u=1}^{U}\sum_{w \in dicionario}(|u|+1)(|w|+1)+UD\log D\right)$$

### Complexidade de Espaço

As principais estruturas utilizadas pelo programa são:

- **Dicionário:** o conjunto armazena as $D$ palavras distintas, ocupando espaço proporcional à quantidade total de caracteres armazenados, $O(C)$.
- **Texto de entrada:** o conteúdo completo do arquivo é armazenado em uma string, ocupando $O(L)$.
- **Lista de palavras extraídas:** armazena as $P$ ocorrências, incluindo suas posições e grafias originais. Seu espaço é $O(P)$, além dos caracteres das palavras.
- **Tabela de Levenshtein:** para duas palavras de comprimentos $m$ e $n$, a tabela possui $(m+1)$ linhas e $(n+1)$ colunas, ocupando:

$$\Theta((m+1)(n+1))$$

- **Lista de sugestões:** durante o processamento de uma ocorrência desconhecida, são armazenados os pares correspondentes às $D$ candidatas, ocupando $O(D)$ posições, além dos caracteres das palavras.
- **Resultados desconhecidos:** as ocorrências e suas respectivas sugestões são armazenadas até a geração do arquivo de saída, ocupando espaço proporcional ao número de ocorrências desconhecidas e às informações associadas.

Como a tabela de distâncias é criada novamente para cada comparação, seu espaço pode ser reutilizado após o término de cada cálculo. Assim, considerando as estruturas mantidas simultaneamente, o espaço auxiliar depende principalmente do dicionário, do texto, das palavras extraídas, dos resultados armazenados e da maior tabela utilizada durante uma comparação.

## Casos de Teste

Os testes devem utilizar exclusivamente o arquivo `br-utf8.txt` fornecido junto com o enunciado, variando os textos de entrada.

Os casos de teste contemplam os seguintes cenários:

| Arquivo | Caso de teste | Descrição |
|---|---|---|
| `entrada.txt` | Exemplo do enunciado | Texto com erros intencionais de digitação. |
| `entrada01.txt` | Texto vazio | Arquivo sem nenhum caractere. |
| `entrada02.txt` | Texto sem letras | Texto contendo apenas números e pontuação. |
| `entrada03.txt` | Texto reconhecido | Todas as palavras estão presentes no dicionário. |
| `entrada04.txt` | Vários parágrafos | Texto com múltiplas linhas e linhas vazias. |
| `entrada05.txt` | Maiúsculas e minúsculas | Palavras com diferentes combinações de letras maiúsculas e minúsculas. |
| `entrada06.txt` | Acentos e cedilha | Palavras com caracteres acentuados. |
| `entrada07.txt` | Pontuação | Pontuações junto às palavras. |
| `entrada08.txt` | Separadores | Números, hífens e apóstrofos separando palavras. |
| `entrada09.txt` | Espaços e tabulações | Diferentes quantidades de espaços e tabulações. |
| `entrada10.txt` | Palavra repetida | Ocorrências desconhecidas repetidas na mesma linha e em linhas diferentes. |
| `entrada11.txt` | Inserção | Palavra que apresenta um caractere a mais em relação à candidata. |
| `entrada12.txt` | Remoção | Palavra que apresenta um caractere a menos em relação à candidata. |
| `entrada13.txt` | Substituição | Palavra com um caractere diferente em relação à candidata. |
| `entrada14.txt` | Operações combinadas | Palavra que exige mais de uma operação para chegar à candidata. |
| `entrada15.txt` | Empates | Mais de três candidatas com a mesma distância. |

Cada caso de teste possui um arquivo de entrada e seu respectivo arquivo de saída esperada.

**Execução dos testes:**

```bash
python testes.py
```

Para executar um caso isolado:

```bash
python corretor.py br-utf8.txt testes/entrada<num>.txt saida.txt
```

O conteúdo de `saida.txt` pode ser comparado com o respectivo arquivo de saída esperada.

Os testes verificam:

- os totais de palavras e ocorrências desconhecidas;
- as posições de linha e coluna;
- a preservação da grafia original;
- as distâncias calculadas;
- a quantidade de sugestões;
- a ordenação por distância e ordem lexicográfica;
- a presença de todas as ocorrências desconhecidas, inclusive as repetidas.

## Uso de Ferramentas de Inteligência Artificial

Durante o desenvolvimento do trabalho, foram utilizadas ferramentas de Inteligência Artificial, como ChatGPT, em algumas etapas:

- apoio na revisão e organização do texto deste README;
- esclarecimento de dúvidas conceituais relacionadas à Programação Dinâmica e à distância de Levenshtein;
- auxílio na análise de complexidade e na organização dos casos de teste;
- revisão e sugestões de melhorias em partes pontuais da implementação.

As ferramentas foram utilizadas apenas como recursos auxiliares durante o desenvolvimento. Todos os integrantes devem compreender e ser capazes de explicar a solução implementada, sendo responsáveis pelas decisões e pelo resultado final do trabalho.