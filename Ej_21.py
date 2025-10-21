# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = int(input())
if x <= 1:
    p = False
else:
    p = True
    for j in range(2, int(x**0.5) + 1):
        if x % j == 0:
            p = False
            break
print(p)
