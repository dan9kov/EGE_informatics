#копируем данные из excel и переносим в txt файл рядом с прогой

f = open('file.txt')
cnt = 0
for i in f:
    arr = list(map(int, i.split()))
    povtorenie = [x for x in arr if arr.count() > 1]
    povtorenie3 = [x for x in arr if arr.count() == 3]
    nepovtorenie = [x for x in arr if arr.count() == 1]
    if len(povtorenie3) == 6 and len(nepovtorenie) == 1 or max(povtorenie) >= max(nepovtorenie):
        cnt += 1
print(cnt)