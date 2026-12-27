for a in range(7):
  for b in range(7):
    if a == 0 or a == b or a == 6 or a + b == 6:
      print("*", end="")
    else:
      print(" ", end="")
  print()

print()

for c in range(7):
  for d in range(7):
    if d == 0 or d == 6 or c == d or c + d == 6:
      print("*", end="")
    else:
      print(" ", end="")
  print()

print()

for e in range(7):
  for f in range(7):
    if (f == 0 or f == 6 or e == f or e + f == 6 or e == 3) or (e == 2 and (f == 1 or f == 5)) or (e == 4 and (f == 1 or f == 5)):
      print("*", end="")
    else:
      print(" ", end="")
    
  print()

print()

for ı in range(7):
  for i in range(7):
    if ı + i == 3 or i - ı == 3 or ı - i == 3 or i + ı == 9:
       print("*", end="")
    else:
      print(" ", end="")
  print()  