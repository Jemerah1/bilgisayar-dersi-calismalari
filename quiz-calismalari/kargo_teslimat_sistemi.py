#AKILLI KARGO VE TESLIMAT SISTEMI 

kullanici = input("Ad Soyad:").strip().title()
takip_no = (input("Takip numaranizi girin:"))
paket_kg = float(input("Paket agirligini girin (kg):"))
paket_x = float(input("Paket uzunlugunu girin (cm):"))
paket_y = float(input("Paket yukseklik girin (cm):"))
paket_z = float(input("Paket genisligi girin (cm)"))
teslimat_msf = float(input("Teslimat mesafesini girin (km):"))
uyelik = input("Uyelik turunuz (GOLD/SILVER/NORMAL):").upper()
teslimat_oncelik = input("Teslimat secenegi (1:Normal/2:Acil):")

if paket_kg <= 0 or paket_x <= 0 or paket_y <= 0 or paket_z <= 0 or teslimat_msf <= 0:
    print("Gecersiz deger girdiniz")
    exit()
else:
  
  if takip_no.isdigit():
    print("Gecerli takip numarasi")
  else:
    print("Gecersiz takip numarasi")
    exit()
  
  if uyelik in ("GOLD", "SILVER", "NORMAL"):
        print("Gecerli uyelik")
  else:
    print("Gecersiz uyelik")
    exit()
      
  if teslimat_oncelik in ("1", "2"):
    print("Gecerli Teslimat numarasi")
  else: 
    print("Gecersiz Teslimat numarasi")
    exit()

  hcm = paket_x * paket_y * paket_z 
  hcm_agirlik = hcm / 3000

  if hcm_agirlik > paket_kg : 
    ftr_agrlk = hcm_agirlik 
  else:
    ftr_agrlk = paket_kg

  if ftr_agrlk <= 5:
    ucret = ftr_agrlk * 40
  else:
    ucret = ((ftr_agrlk - 5) * 25) + 5 * 40 

  if teslimat_msf > 100 :
    ftr_msf_ucrt = (teslimat_msf - 100) * 2 
  else:
    ftr_msf_ucrt = 0

  if teslimat_oncelik == "2":
    ftr = (ftr_msf_ucrt + ucret) * 1.25
  else:
    ftr = ftr_msf_ucrt + ucret

  match uyelik: 
        case "GOLD" :
          son_ftr = ftr * 0.85 
        case "SILVER" :
          son_ftr = ftr * 0.92
        case "NORMAL" : 
          son_ftr = ftr

print("=" * 5 , "Fatura Belgesi", "=" * 5)
print("Alici:", kullanici )
print(f"Teslimat yol ucreti: {ftr_msf_ucrt:.2f} TL")
print(f"Agirlik ucreti: {ucret:.2f} TL")
print(f"{abs(son_ftr - ftr):.2f} Tl indirim uygulandi." , end=" ")
print(f"Odenecek ucret {son_ftr:.2f} TL")
print("Teslimat numarasinin ilk dort hanesi", takip_no[:4], "\nTeslimat numarasinin son uc hanesi:", takip_no[-3:])
print("Teslimat numarasinin tersi", takip_no[::-1])
print("=" * 30)

