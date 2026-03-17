a, b = 1, 1 # 피보나치 수열의 1,2 항
for i in range(500): #500번 반복
    print(a, end=" ")
    a, b = b, a + b # a항과 b항을 다시 b항과 a+b항으로 정의
    # 여기까지가 피보나치 수열을 만드는 것
    fibonacci_ratio = a / b # 피보나치 수열의 연속된 두 항 사이의 비율 -> 황금비가 나오는 과정
    print(fibonacci_ratio)

phi_minus1 = (1 + 5 ** 0.5)/2 - 1 #실제 황금비의 값에서 1을 뺀 값
print(phi_minus1)

# 0.6180339887498949  
# 0.6180339887498949
