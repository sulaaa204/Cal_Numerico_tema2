from arquivo_dados import ler_matriz, ler_vetor
from fatoracao_lu import resolver_lu
from gauss_seidel import resolver_gauss_seidel
from lagrange import ordenar_pontos, interpolar_linear

def main():
    pasta = "dados"
    A1 = ler_matriz(f"{pasta}/A1.txt")
    b1 = ler_vetor(f"{pasta}/b1.txt")
    A2 = ler_matriz(f"{pasta}/A2.txt")
    b2 = ler_vetor(f"{pasta}/b2.txt")
    epsilon = 1e-4

    pontos = resolver_lu(A1, b1)
    poluicoes, iteracoes, convergiu = resolver_gauss_seidel(A2, b2, epsilon)

    if not convergiu:
        print("Gauss-Seidel não convergiu.")
        return

    amostras = ordenar_pontos(pontos, poluicoes)

    print("Pontos amostrais e poluição (ordenados):")
    for i, (x, y) in enumerate(amostras):
        print(f"x{i} = {x:.6f} | Poluição = {y:.6f}")

    # Interpretação adotada: cidade no ponto médio entre os extremos amostrais.
    cidade = (amostras[0][0] + amostras[-1][0]) / 2
    poluicao_cidade = interpolar_linear(amostras, cidade)

    print(f"\nGauss-Seidel convergiu em {iteracoes} iterações.")
    print(f"Precisão utilizada: {epsilon:.1e}")
    print(f"Ponto central da cidade: x = {cidade:.6f}")
    print(f"Poluição estimada na cidade: {poluicao_cidade:.6f}")

if __name__ == "__main__":
    main()
