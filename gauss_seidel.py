def resolver_gauss_seidel(A, b, epsilon=1e-4, max_iter=100000):
    """Resolve Ax=b com chute inicial zero e critério de erro entre iteradas."""
    n = len(A)
    if n == 0 or len(b) != n or any(len(row) != n for row in A):
        raise ValueError("Dimensões incompatíveis.")
    if any(abs(A[i][i]) < 1e-12 for i in range(n)):
        raise ValueError("A matriz contém diagonal nula.")

    x = [0.0]*n
    for iteracao in range(1, max_iter+1):
        anterior = x.copy()
        for i in range(n):
            soma = sum(A[i][j]*x[j] for j in range(n) if j != i)
            x[i] = (b[i] - soma) / A[i][i]
        erro = max(abs(x[i]-anterior[i]) for i in range(n))
        if erro < epsilon:
            return x, iteracao, True
    return x, max_iter, False
