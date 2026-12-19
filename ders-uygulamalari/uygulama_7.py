adimlar = [6240, 8115, 4980, 7702, 9431, 5368, 10320]
print("Gün:", len(adimlar))

print("Toplam:", sum(adimlar))

print("En az:", min(adimlar))
print("En çok:", max(adimlar))

ort = sum(adimlar) / len(adimlar)
print(f"Ortalama: {ort:.1f}")

print("En iyi gün:",adimlar.index(max(adimlar)) + 1)