s = int(input("Sayı girin:"))
adet = 0

for i in range(2,s+1):
  asal = True

  for a in range(2,i):
    if i % a == 0:
      asal = False
      break

  if asal:
    print(i)
    adet += 1

print("Asal sayı adeti:",adet)

print("=" * 20)

sayımız = int(input("Sayı gir:"))
adetimiz = 0
ilk_bölen = 2

while ilk_bölen <= sayımız:
  asal = True
  ikinci_bölen = 2

  while ikinci_bölen < ilk_bölen:

    if ilk_bölen % ikinci_bölen == 0:
      asal = False
      break

    ikinci_bölen += 1


  if asal:
    print(ilk_bölen)
    adetimiz +=1

  ilk_bölen += 1
print("Adet:", adetimiz)