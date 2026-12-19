fiyatlar = [120, 45, 300, 80, 210]
for f in fiyatlar:
    print(f"{f} TL")

toplam = 0

for i in fiyatlar:
    toplam += i
print("Toplam:",toplam, "TL")

pahali = []

for fi in fiyatlar:
    if fi > 100:
        pahali.extend([fi])
print(pahali)

for sira, t in enumerate(fiyatlar, 1):
    print(f"{sira}. ürün: {t} TL")

for indirim in range(len(fiyatlar)):
    fiyatlar[indirim] = fiyatlar[indirim] * 0.9
print(fiyatlar)