from itertools import product

x = product('abcde', repeat=5)
cnt = 0
for i in x:
    if i[0] not in 'ae' and i[-1] not in 'bcd':
        cnt += 1
print(cnt)