import random

s=""
for i in range(0,8):
    m = random.randint(65,122)
    if m<=90 or m>=97:
        s+=chr(m)

print(s)