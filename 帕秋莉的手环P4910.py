MOD = 10**9 + 7

def mat_mul(a, b):
    res = [[0]*2 for _ in range(2)]
    for i in range(2):
        for k in range(2):
            if a[i][k] == 0:
                continue
            for j in range(2):
                res[i][j] = (res[i][j] + a[i][k] * b[k][j]) % MOD
    return res

def mat_pow(x, p):
    res = [[1, 0], [0, 1]]
    while p:
        if p & 1:
            res = mat_mul(res, x)
        x = mat_mul(x, x)
        p >>= 1
    return res

def solve():
    import sys
    input = sys.stdin.read
    data = input().split()
    T = int(data[0])
    trans = [[1, 1], [1, 0]]
    for i in range(1, T + 1):
        n = int(data[i])
        m = mat_pow(trans, n - 1)
        ans = (m[0][0] + m[0][1] + m[1][0]) % MOD
        print(ans)

if __name__ == "__main__":
    solve()
