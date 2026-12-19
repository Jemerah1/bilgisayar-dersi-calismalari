sepet = ["ekmek", "süt", "yumurta"]
sepet[1] = "ayran"

print(sepet)

sepet2 = ["ekmek", "süt", "yumurta"]
sepet2[1] = "ayran"
sepet2.append("peynir")
print(sepet2)

sepet2.insert(0, "su")
print(sepet2)

sepet2.extend(["zeytin","bal"])
print(sepet2)
print("Ürün sayısı:", len(sepet2))
