#Akilli fabrika enerji ve maliyet sistemi 


ad = input("Kullanici adi girin:").strip().title()
uretim_mktr = int(input("Uretim miktarini girin:"))

if uretim_mktr <= 0:
  print("Yanlis miktar girdiniz")
else:
  makine_tuk = float(input("Makinelerin saatlik enerji tuketimini girin (kWh):"))
  calisma_sure_sa = int(input("Calisma suresini girin (saat):"))

  if calisma_sure_sa <= 0:
   print("Gecersiz sure girdiniz")
  else:
    brm_elektrik_fyt = float(input("Elektrik birim fiyatini girin (Tl):"))
    makine_tur = input("Makine turunu girin (1/2/3):")
    vardiya = input("Vardiyanizi girin (GUNDUZ/AKSAM/GECE):").strip().lower()

    if vardiya == "gunduz":
       brm_elektrik_fyt = brm_elektrik_fyt
    elif vardiya == "aksam":
       brm_elektrik_fyt = brm_elektrik_fyt * 1.1
    elif vardiya == "gece":
       brm_elektrik_fyt = brm_elektrik_fyt *1.18
    else:
       print("Gecersiz vardiya girdiniz")
       exit()

    if makine_tur == "1":
      tplm_enerji_tuk = (makine_tuk * calisma_sure_sa)
    elif makine_tur == "2":
      tplm_enerji_tuk = (makine_tuk * calisma_sure_sa) * 0.85
    elif makine_tur == "3":
      tplm_enerji_tuk = (makine_tuk * calisma_sure_sa) * 1.2
    else:
      print("Gecersiz makine turu")   
      exit()
      
    fatura = tplm_enerji_tuk * brm_elektrik_fyt

    uretim_hcm = uretim_mktr / calisma_sure_sa

    if uretim_hcm >= 100:
      uretim_hcm = "YUKSEK"
    elif uretim_hcm >= 60:
      uretim_hcm = "ORTA"
    else:
      uretim_hcm = "DUSUK"


    print("Operator:", ad)
    print("Vardiyaniz:", vardiya)
    print(f"Toplam enerji tuketimi: {tplm_enerji_tuk:.2f} kWh")
    print(f"Elektrik faturasi: {fatura:.2f} TL")
    print("Uretim hacmi:", uretim_hcm)