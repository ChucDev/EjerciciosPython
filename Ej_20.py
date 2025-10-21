# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = int(input())
f = 1
if x < 0:
    print("Error")
elif x == 0:
    print(1)
else:
    for j in range(1, x + 1):
        f *= j
    print(f)
