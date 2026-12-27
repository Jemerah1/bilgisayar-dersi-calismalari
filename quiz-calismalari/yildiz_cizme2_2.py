for x in range(7):
  for y in range(7):
    if x == 0 or x == 3 or x == 6 or x == y or x + y == 6:
      print("*", end="")
    else:
      print(" ", end="")
  print()

print()

for a in range(7):
  for b in range(7):
    if (a == 3 and b == 3) or ((a == 0 or a == 2 or a == 4 or a == 6) and (b != 3)) or ((b != 1 and b != 5 and b != 3) and (a == 1 or a == 5)):
      print("*", end="")
    else:
      print(" ", end="")
  print()

print()

for c in range(7):
  for d in range(7):
    if (c == 0 or c == 6) or (d == 0 or d == 6) or (c == d or c + d == 6):
      print("*", end="")
    else:
      print(" ", end="")
  print()

 
print() 

for x in range(7):
  for y in range(7):
    if (x == 0 or x == 6) or (y == 6) or (x == 2 and (y != 5)) or (y == 0 and x != 1) or (x == 3 and y == 4) or ((y != 1 and y != 5) and x == 4):
      print("*", end="")
    else:
      print(" ", end="")
  print()