import random

tries = int(input("시도 횟수를 입력하세요")) # 50000번 정도를 추천합니다!

one, two, three, four, five, six = 0, 0, 0, 0, 0, 0

for i in range(tries):
    dice = random.randint(1, 6)
    print(dice)
    if (dice == 1):
        one += 1 # one 변수에 1을 더한다
    elif (dice == 2):
        two += 1
    elif (dice == 3):
        three += 1
    elif (dice == 4):
        four += 1
    elif (dice == 5):
        five += 1
    elif (dice == 6):
        six += 1
        
# IDEA BANK
# ratioone, ratiotwo, ratiothree, ratiofour, ratiofive, ratiosix = map(/tries, [one, two, three, four, five, six] )
# 트라이 함수를 "/ 트라이" 로 정의 했을 때 가능 

ratioone = one / tries
ratiotwo = two / tries
ratiothree = three / tries
ratiofour = four / tries
ratiofive = five / tries
ratiosix = six / tries

print("왼쪽부터 1, 2, 3, 4, 5, 6이 나온 비율을 의미합니다")
print(ratioone, ratiotwo, ratiothree, ratiofour, ratiofive, ratiosix)
print()
print("기준값:" + str(1 / 6))
