#    *
#   ***
#  *****
# *******
#*********
#잘했어 하지만
#이것@도 가능할까?

n = 1
while n <= 5:
    blank = " " * (5 - n)
    star = "*" * (2 * n - 1)
    line = blank + star
    print(line)
    n += 1
