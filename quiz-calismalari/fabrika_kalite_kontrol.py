saglam_sayac = 0
bozuk_sayac = 0

while True:
  durum = input("Ürünün durumunu gir (Sağlam/Bozuk/Bitti):").strip().lower()
  if durum == "bitti":
    print("Sayım bitti.")
    break
  elif durum == "sağlam":
    print("Ürün durumu:",durum.title())
    saglam_sayac += 1
  elif durum == "bozuk":
    print("Ürün durumu:",durum.title())
    bozuk_sayac += 1
  else: 
    print("YANLIŞ GİRDİNİZ TEKRAR GİRİN")
    
  
print("Sağlam ürün sayısı: ",saglam_sayac)
print("Bozuk ürün sayısı: ",bozuk_sayac)