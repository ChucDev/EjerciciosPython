# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

x = input()
v = "aeiouAEIOU"
c = 0
for ch in x:
    if ch in v:
        c += 1
print(c)
