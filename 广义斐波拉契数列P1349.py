p,q,a_1,a_2,n,m = map(int,input().split())
if n == 1:
    print(a_1 % m)
elif n==2:
    print(a_2 % m)
else:
    x,y = a_1,a_2
    for _ in range(n - 2):
        z = p * x + q * y
        x = y
        y = z
    res = y % m
    print(res)


