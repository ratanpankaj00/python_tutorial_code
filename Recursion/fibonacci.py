l = [];
def fibo(n, ):
    if n <= 1:
        return 1
    if(l[n]!=0): return l[n]
    return l[n] = fibo(n-1) + fibo(n-2)
print(fibo(6))