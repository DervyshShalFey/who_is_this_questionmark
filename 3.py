sixseven = int(input("How many numbers do ya want fella"))
m = 0
d = 0
for i in range(sixseven):
    m += 1
    if m == 1:
       b = int(input(f"{m}st number?"))
    elif m == 2:
       b = int(input(f"{m}nd number?"))
    elif m == 3:
       b = int(input(f"{m}rd number?"))
    else:
       b = int(input(f"{m}th number?"))
    if d < b:
       d = b
print(d)