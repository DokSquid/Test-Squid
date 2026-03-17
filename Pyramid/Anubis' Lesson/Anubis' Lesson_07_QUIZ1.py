#다음 출력이 나오도록 코드를 만드십시오.
#*
#**
#***
#****
#*****


#*힌트 : 자동으로 줄바꿈이 되지 않도록 하는 방법: print("프린트 내용", end="")

#단, 단순히 직접 반복 print() 사용 불가능
# 이런거
#print()
#print()
#print()
#print()
#print()


a = "*"
n = 1
while n <= 5:
    print(str(a) * n)
    n += 1

   
#모범 답안
for i in range(5):
  for j in range(i):
    print("*", end="")
  print()
    


