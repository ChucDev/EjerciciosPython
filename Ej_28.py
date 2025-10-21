# Levantese del asiento aquel que explique perfectamente que hace el ejercicio

import random

s = random.randint(1, 100)
a = 0
g = 0

while g != s:
    try:
        g = int(input())
        a += 1
        if g < s:
            print("L")
        elif g > s:
            print("H")
    except ValueError:
        print("I")

print(a)
