#교란순열

n = int(input("n명의 교란순열\nn을 입력하세요 : "))

def derangement(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return (n - 1) * (derangement(n - 1) + derangement(n - 2))

result = derangement(n)

print(f"{n}명의 교란순열 결과 : {result}")

