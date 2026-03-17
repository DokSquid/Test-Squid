import random

n = int(input("몇번?"))

for hello in range(n):
    new = []
    num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for i in range(10):
        merong = random.randint(0, len(num) - 1)
        hey = num[merong]
        num.pop(merong)
        new.append(hey)    

    new1 = new[0:5]
    new2 = new[5:10]
    new1.sort()
    new2.sort(reverse = True)

    s0 = abs(new1[0] - new2[0])
    s1 = abs(new1[1] - new2[1])
    s2 = abs(new1[2] - new2[2])
    s3 = abs(new1[3] - new2[3])
    s4 = abs(new1[4] - new2[4])

    print(new1)
    print(new2)
    print(s0 + s1 + s2 + s3 + s4)
    print()




#카드 개수가 n개일 때 합이 (n/2)^2



