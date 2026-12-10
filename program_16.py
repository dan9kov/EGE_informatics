import sys

sys.setrecursionlimit(900000000)

def f(n):
    if (n >= 2025):
        return n
    print(n)
    return f(n + 1) - f(n + 2) + 7
    
print(f(15) - f(24))