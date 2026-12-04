eps = 1e-8
def gauss(mat,n):
    r = 0                                  #r用来记录当前处理到第几行
    for c in range(n):                     #c代表当前处理的那一列
        pivot = -1                         #-1为标记值，代表到目前还未找到有效主元行（pivot）
        for i in range(r,n):
            if abs(mat[i][c]) > eps:       #即mat[i][c]不为零
                pivot = i
                break
        if pivot == -1:                    #若pivot仍然等于1，说明本列从r行往下全部都是0，没有主元
            continue
        mat[r],mat[pivot] = mat[pivot],mat[r]  #把找到的主元行交换到当前的r行
        div = mat[r][c]
        for j in range(c,n+1):
            mat[r][j] /= div               #把主元这一行，整体除以主元的值，让主元位置变成1,即归一化
        for i in range(n):                 #消去其他行
            if i != r and abs(mat[i][c]) > eps:
                factor = mat[i][c]         #factor表示该行当前列的值
                for j in range(c,n+1):     #该行=该行-factor*主元行
                    mat[i][j] -= factor * mat[r][j]  #做完之后这一列只有主元是1，其余全0，最后直接得到对角单位矩阵
        r += 1
    for i in range(r,n):
        if abs(mat[i][n]) > eps:
            return(-1,None)
    if r < n:
        return(0,None)
    ans = [mat[i][n] for i in range(n)]
    return(1,ans)
def main():
    import sys
    input = sys.stdin.read().split()
    ptr = 0
    n = int(input[ptr])
    ptr += 1
    mat = []
    for _ in range(n):
        row = list(map(float,input[ptr:ptr+n+1]))
        ptr += n+1
        mat.append(row)
    res,ans = gauss(mat,n)
    if res == -1:
        print(-1)
    elif res == 0:
        print(0)
    else:
        for idx,val in enumerate(ans):
            print(f"x{idx+1}={val:.2f}")
if __name__ == "__main__":
    main()


