import math

tries = int(input("자연수 몇까지 넣을까요?"))
n = 1

while n <= tries:
    print(str(n) + " : " + str(math.sin(1 / n) / (1 / n)))
    n += 1
    
print("기준값:1")