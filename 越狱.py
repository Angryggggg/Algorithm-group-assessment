def fib(n):
    if n <= 2:
        r = 1
    else:
        r = fib(n - 1) + fib(n - 2)
    return r
t = int(input())
res = fib(t)
final_res = res % 1e9 + 7
print(final_res)



