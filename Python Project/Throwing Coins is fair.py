import random

tries = int(input("시도 횟수를 입력하세요"))

front, back = 0, 0

for i in range(tries):
    coin = random.randint(0, 1)
    print(coin)
    if (coin == 0):
        front += 1
    elif (coin == 1):
        back += 1
        
ratiofront = front / tries
ratioback = back / tries

print("앞면, 뒷면의 비율 순서입니다")
print(ratiofront, ratioback)

print("기준값:" + str(1 / 2))