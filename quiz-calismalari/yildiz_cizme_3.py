for h in range(1,10,2):
  print(f"{"*" * h:^{10}}")
    
print("")

for ı in range(9,0,-2):
  print(f"{"*" * ı:^{10}}")

print("")

for i in range(1,6,1):
  print("*" * i)
  if i == 5:
    for j in range(4,0,-1):
      print("*" * j)
