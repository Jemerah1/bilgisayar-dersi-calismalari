olcumler = []
deger = input("Ölçüm (bitirmek için boş bırak): ")
while deger != "":
    # GÖREV 1: deger'i float'a çevirip listeye ekle
    olcumler.append(float(deger))
    deger = input("Ölçüm (bitirmek için boş bırak): ")
print(olcumler)

# GÖREV 2-5: buradan sonra yaz
print("Adet:", len(olcumler))
print("En büyük:" ,max(olcumler))

ort = sum(olcumler) / len(olcumler)
print(f"Ortalama: {ort:.2f}")

ustu =[]
for sira in olcumler:
    if sira > ort:
        ustu.append(sira)

print(ustu)