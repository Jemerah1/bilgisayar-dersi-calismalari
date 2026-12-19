puanlar = [7, 3, 9, 3, 10, 6, 3, 8]
print(puanlar)

print(10 in puanlar)

print(puanlar.count(3))

print(puanlar.index(9))

sirali = sorted(puanlar)
print(sirali)
print(puanlar)

puanlar.sort(reverse=True)
print(puanlar)

x = puanlar.sort(reverse=True)
print(x)