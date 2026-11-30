def resolver_lu(A, b):
    """Resolve Ax=b por LU (Doolittle), sem pivotamento."""
    n = len(A)
    if n == 0 or len(b) != n or any(len(row) != n for row in A):
        raise ValueError("Dimensões incompatíveis: A deve ser quadrada e b compatível.")

    L = [[0.0]*n for _ in range(n)]
    U = [[0.0]*n for _ in range(n)]
    for i in range(n):
        L[i][i] = 1.0

    for k in range(n):
        for j in range(k, n):
            soma = sum(L[k][i]*U[i][j] for i in range(k))
            U[k][j] = A[k][j] - soma
        if abs(U[k][k]) < 1e-12:
            raise ValueError("Pivô nulo ou muito pequeno na fatoração LU.")
        for i in range(k+1, n):
            soma = sum(L[i][j]*U[j][k] for j in range(k))
            L[i][k] = (A[i][k] - soma) / U[k][k]

    # Substituição progressiva: L*y=b
    y = [0.0]*n
    for i in range(n):
        y[i] = b[i] - sum(L[i][j]*y[j] for j in range(i))

    # Substituição regressiva: U*x=y
    x = [0.0]*n
    for i in range(n-1, -1, -1):
        soma = sum(U[i][j]*x[j] for j in range(i+1, n))
        x[i] = (y[i] - soma) / U[i][i]
    return x
