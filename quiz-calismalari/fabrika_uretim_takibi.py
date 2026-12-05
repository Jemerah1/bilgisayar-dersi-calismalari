saglam_parca = 0
bozuk_parca = 0

for hat in range(1, 4):
    while True:
        durum = input(f"{hat}. Hat için ürün durumunu gir (Sağlam/Bozuk/Bitti): ").strip().lower()
        
        if durum == "bitti":
            print(f"{hat}. Hat bitti.")
            break

        elif durum == "sağlam":
            print(f"{hat}. Hat - Ürün durumu: {durum.title()}")
            saglam_parca += 1

        elif durum == "bozuk":
            print(f"{hat}. Hat - Ürün durumu: {durum.title()}")
            bozuk_parca += 1

        else:
            print("Yanlış girdiniz, tekrar deneyin.")

print("")
print("Sağlam ürün sayısı:", saglam_parca)
print("Bozuk ürün sayısı:", bozuk_parca)
print("Toplam ürün sayısı:", saglam_parca + bozuk_parca)