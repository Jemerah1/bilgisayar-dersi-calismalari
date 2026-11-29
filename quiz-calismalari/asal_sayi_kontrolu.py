s = int(input("Sayı girin:"))

for i in range(2,s):
  if s % i == 0:
    print(s,"Asal değil")
    break
else:
  print(s,"Asal")

print("=" * 20)

sayı = int(input("Sayı girin:"))
i = 2

while i < sayı:
  if sayı % i == 0:
    print(sayı,"Asal değil")
    i += 1
    break
  i += 1

print(sayı,"Asal")