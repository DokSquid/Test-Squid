# map(a,b) : 모든 b의 값에 a함수를 적용한다

x, y = map(int, input().split("/"))
print(x + y)

#map은 무언가 바로 조치를 취하지 않으면 효율적으로 저장하기 위해 아무도 알아보지 못하는 이상한 문자로 저장한다.

a, b, c, d = map(int, ["1", "2", "3", "4"])
print(a + b + c + d)
# map 다음에는 무조건 대입 연산자를 사용해야함;;



