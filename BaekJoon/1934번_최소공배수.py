testcasenum = int(input("테스트 케이스의 개수를 입력하세요 : "))
hey = 0

for i in range(testcasenum):
    a, b = map(int, input("두 수를 입력하세요 : ").split(" "))
    for s in range(1, min(a, b) + 1):
        if a % s == 0 and b % s == 0:
            hey = s
    lcm = int(a * b / hey)
    print(lcm)
