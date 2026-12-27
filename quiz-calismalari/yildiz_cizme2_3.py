for a in range(9):
  for b in range(9):
    if (a == 0 or a == 4 or a == 8) or (a == b or a + b == 8) or (b == 0 or b == 8):
      print("*", end="")
    else:
      print(" ", end="")
  print()

print()

for c in range(9):
  for d in range(9):
    if (c + d == 4 or c - d == 4 or d - c == 4 or c + d == 12 or c == 4) or ((c == 1) and (d == 4)) or ((c == 2) and (d == 4 or d == 3 or d == 5)) or ((c == 3) and (d == 4 or d == 3 or d == 5 or d == 2 or d == 6)) or ((c == 5) and (d == 4 or d == 3 or d == 5 or d == 2 or d == 6)) or ((c == 6) and (d == 4 or d == 3 or d == 5)) or ((c == 7) and (d == 4)):
      print("*", end="")
    else:
      print(" ", end="")
  print()

print()

for e in range(9):
  for f in range(9):
    if ((e + f == 0) or (e + f == 1) or (e + f == 2) or (e + f == 3)) or ((e + f == 16) or (e + f == 15) or (e + f == 14) or (e + f == 13)) or ((e - f == 5) or (e - f == 6) or (e - f == 7) or (e - f == 8)) or ((f - e == 5) or (f - e == 6) or (f - e == 7) or (f - e == 8)) or ((e == 4) and (f == 4)):
      print("*", end="")
    else:
      print(" ", end="")
  print()

print()

for x in range(9):
  for y in range(9):
    if (x == 0 or x == 8 or y == 0 or y == 8) or ((x == 2 or x == 6) and (y != 1 and y != 7)) or ((y == 2 or y == 6) and (x != 1 and x != 7)) or ((x == 4) and (y == 4)):
      print("*", end="")
    else:
      print(" ", end="")
  print()


print()

for k in range(9):
  for l in range(9):
    if (k == 0 or k == 8) or (l == 0 or l == 8) or ((k == l) or (k + l == 8)) or ((k == 4) and (l != 1 and l != 7)) or ((l == 4) and (k != 1 and k != 7)):
      print("*", end="")
    else:
      print(" ", end="")
  print()
