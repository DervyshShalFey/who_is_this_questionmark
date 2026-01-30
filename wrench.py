

print(range(10))
print(range(3, 8))
wrench = range(5)
print(type(wrench))

for i in range(3):
    print(i, end=' ')
    for j in range(5):
        print(i, end=' ')
    print()

counter_outer = 0
while counter_outer < 3:
    print(counter_outer)
    counter_inner = 0
    while counter_inner < 5:
        print(counter_inner, end=' ')
        counter_inner += 1
    print()
    counter_outer +=1