# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = input()
y = input()

c = 0
for i in range(len(x)):
    if x[i] == y:
        c += 1
print(c)