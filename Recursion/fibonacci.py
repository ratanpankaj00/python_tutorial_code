def fibo(n, ):
    if n <= 1:
        return 1
    return fibo(n-1) + fibo(n-2)
print(fibo(6))

# Using dynamic programming:
def good_fibo(n):
    l = [0] * (n + 1) # creates a list containing n + 1 zeros
    def solve(n):
        if n <= 1:
            return n

        if l[n] != 0:
            return l[n]

        l[n] = solve(n-1) + solve(n-2)
        return l[n]

good_fibo(4)