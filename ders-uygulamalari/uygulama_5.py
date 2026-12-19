yapilacak = ["çamaşır", "bulaşık", "market", "ödev", "spor"]
print(yapilacak)

yapilacak.remove("market")
print(yapilacak)

son = yapilacak.pop()
print("Bitti:", son)

bas = yapilacak.pop(0)
print("Bitti:" ,bas, end=" ve ")
print(yapilacak)

if "sinema" in yapilacak:
    yapilacak.remove("sinema")
    print(yapilacak)
else:
    print("Listede yok")


yapilacak.clear()
print(yapilacak)