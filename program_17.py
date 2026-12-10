f = open('file.txt')
a = [int(s) for s in f]
pari = []
mn = min(a)
for i in range(0, len(a) - 1):
    if (a[i] % 176 == mn or a[i + 1] % 176 == mn):
        pari.append(a[i], a[i + 1])
print(len(pari), min(pari))
