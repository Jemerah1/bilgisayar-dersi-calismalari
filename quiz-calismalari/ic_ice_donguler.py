öğrenci = 1

while öğrenci <= 3:


  sayaç = 1

  while sayaç < 3:
    sınav_not = int(input(f"{öğrenci}. Öğrencinin {sayaç}. sınav notunu gir:"))
    print(f"{öğrenci}. Öğrencinin {sayaç}. sınav notu: {sınav_not}")
    sayaç += 1

  öğrenci += 1


for makine in range(1,5):
  for ürün in range(1,4):
    print(f"{makine}. Makine, {ürün}. Ürün")