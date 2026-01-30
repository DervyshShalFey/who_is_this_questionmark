import random
z = 0
ho = random.randint(1, 500)
new = 0
while True:
    z += 1
    if new == 0:
        print("WHAT WILL IT BE!?")
    elif new > ho:
        print("lesssssss")
    elif new < ho:
        print("moreeeeeee")
    else:
        print("YAYAYAYAYAYAYAYAY YOU WIN")
        print(f"{z} guesses lil bro")
        break
    new = int(input())
    if new == 0:
        break
