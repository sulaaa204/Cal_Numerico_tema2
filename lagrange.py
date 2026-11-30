def ordenar_pontos(xs, ys):
    if len(xs) != len(ys):
        raise ValueError("Quantidade de pontos e poluições incompatível.")
    return sorted(zip(xs, ys), key=lambda p: p[0])

def interpolar_linear(pontos, x):
    """Lagrange de grau 1 usando o par que envolve x; extrapola pelos extremos."""
    if len(pontos) < 2:
        raise ValueError("São necessários ao menos dois pontos.")
    if x <= pontos[0][0]:
        p1, p2 = pontos[0], pontos[1]
    elif x >= pontos[-1][0]:
        p1, p2 = pontos[-2], pontos[-1]
    else:
        p1, p2 = next((pontos[i], pontos[i+1]) for i in range(len(pontos)-1)
                       if pontos[i][0] <= x <= pontos[i+1][0])
    x1, y1 = p1
    x2, y2 = p2
    if abs(x2-x1) < 1e-12:
        raise ValueError("Abscissas repetidas.")
    L1 = (x-x2)/(x1-x2)
    L2 = (x-x1)/(x2-x1)
    return L1*y1 + L2*y2
