def to_SS(n, k):
    if n == 0:
        return '0'
    s = ''
    while n > 0:
        s = str(n % k) + s
        n //= k
    return s


def iz_SS(x, k):
    cnt = 0
    s = str(x)
    for i in range(len(s)):
        cnt += int(s[len(s) - i - 1]) * k ** i
    return cnt

r = 0
ind = 0
for n in range(0, 1000):
    r = bin(n)[2:]
        
    if (r % 2 == 0):
        r = r + '11'
    else:
        r = r + '00'
    r = int(r, 2)
    if (r > 54):
        ind = r
print(ind)