a = 1
b = 1

while True:
    print(f"{a}*{b}={a*b}")
    b += 1
    if b == 10:
        b = 1
        a += 1
    if a == 10:
        break
