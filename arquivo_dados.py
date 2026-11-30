def ler_matriz(caminho):
    matriz = []
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha or linha.startswith("#"):
                continue
            matriz.append([float(v) for v in linha.replace(",", " ").replace(";", " ").split()])
    if not matriz or any(len(linha) != len(matriz[0]) for linha in matriz):
        raise ValueError(f"Matriz vazia ou irregular: {caminho}")
    return matriz

def ler_vetor(caminho):
    vetor = []
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha or linha.startswith("#"):
                continue
            vetor.extend(float(v) for v in linha.replace(",", " ").replace(";", " ").split())
    return vetor
