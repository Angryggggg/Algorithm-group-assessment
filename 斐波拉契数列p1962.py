MOD = 10**9 + 7

def mat_mul(A, B, mod=MOD):
    n = len(A)
    C = [[0]*n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if A[i][k] == 0:
                continue
            aik = A[i][k]
            for j in range(n):
                C[i][j] = (C[i][j] + aik * B[k][j]) % mod
    return C

def mat_vec_mul(mat, vec, mod=MOD):
    n = len(mat)
    res = [[0] for _ in range(n)]
    for i in range(n):
        s = 0
        for k in range(n):
            s = (s + mat[i][k] * vec[k][0]) % mod
        res[i][0] = s
    return res

def mat_pow(A, e, mod=MOD):
    n = len(A)
    R = [[1 if i==j else 0 for j in range(n)] for i in range(n)]
    while e > 0:
        if e & 1:
            R = mat_mul(R, A, mod)
        A = mat_mul(A, A, mod)
        e >>= 1
    return R

def fib(n):
    if n <= 2:
        return 1
    M = [[1,1],[1,0]]
    P = mat_pow(M, n-2)
    v = [[1],[1]]
    rv = mat_vec_mul(P, v)
    return rv[0][0] % MOD

n = int(input())
print(fib(n))
