# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = int(input())

a, b = 0, 1
c = 0

if x <= 0:
    print("Error")
elif x == 1:
    print(a)
else:
    while c < x:
        print(a)
        n = a + b
        a = b
        b = n
        c += 1
