# Tema 2 — Cálculo Numérico (Python)

Implementação dos métodos:
- Fatoração LU (S1), sem pivotamento.
- Gauss-Seidel (S2), com verificação de convergência usando epsilon=1e-4.
- Ordenação das amostras.
- Interpolação linear de Lagrange para estimar a poluição no ponto central.

## Executar
Requer Python 3 (não requer bibliotecas externas).

Na pasta do projeto:
```bash
python main.py
```

## Arquivos de entrada
Os arquivos estão na pasta `dados`: A1.txt, b1.txt, A2.txt e b2.txt.
Matrizes: uma linha por linha da matriz. Vetores: um valor por linha.
Valores podem ser separados por espaços, vírgulas ou ponto e vírgula.

<<<<<<< HEAD


## Diagrama de Classes
 ![Diagrama de Classes](Cal_Numerico_tema2/imagens/diagrama_de_Classes.jpg)


## Observação sobre o ponto central
A implementação interpreta o ponto central como a média entre o menor e o maior ponto amostral. A interpolação linear usa os dois pontos que delimitam o ponto estimado. Se o ponto ficar fora da faixa, usa os dois pontos extremos mais próximos.
