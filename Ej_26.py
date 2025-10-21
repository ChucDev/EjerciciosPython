# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = input()
s = 0
for d in x:
    if d.isdigit():
        s += int(d)
print(s)