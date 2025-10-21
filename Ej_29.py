# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = int(input())
t = 0
for j in range(x):
    n = float(input())
    t += n

if x > 0:
    a = t / x
    print(a)
else:
    print(0)
