import math
for n in range(1, 1000):
    i = math.ceil(math.log2(n))
    v1 = math.ceil(280 * i / 8) # math.ceil округление вверх
    if v1 * 510000 <= 75 * 1024 * 1024:
        print(n)