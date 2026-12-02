import random
coin = random.randint(0,1) # 0 for head 1 for tail
user = int(input("Enter any number, 0 - head , 1 - tail"))

if (coin == 0):
    print("Coin landed on head")
else:
    print("Coin landed on tail")
if (user == coin):
    print("Congratulations, you won the toss")
else:
    print("Uff, you loss the toss ")