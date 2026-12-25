for k in range(1,10,2):
    print(f"{'*' * k:^10}")

for l in range(7,0,-2):
    print(f"{'*' * l:^10}")

print("")

for m in range(9,0,-2):
    print(f"{'*' * m:^10}")

for n in range(3,10,2):
    print(f"{'*' * n:^10}")
    
print("")

for i in range(7):
    for j in range(7):
        if i == j or i + j == 7 - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print("")