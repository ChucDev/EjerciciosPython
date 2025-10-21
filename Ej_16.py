# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = False
y = False

for i in range(5):
    n = int(input())

    if not x and not y:
        x = n
        y = n    

    if n > x:
        x = n

    if n <= y:
        y = n

print(x, y)