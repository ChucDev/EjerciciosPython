# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = int(input())
y = int(input())

if x > y:
    for i in range(y, x):
        print(i)
else:
    for i in range(x, y):
        print(i)