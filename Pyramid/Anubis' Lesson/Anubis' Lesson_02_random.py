import random
print(random.randint(0, 10)) #radint : random integer 0~10

dice = random.randint(1, 6)
one, two, three, four, five, six = 0, 0, 0, 0, 0, 0

#if (조건):
#   구문~~~~~

# == <= >= < > !=
# two = two + 1      <=>    two += 1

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

