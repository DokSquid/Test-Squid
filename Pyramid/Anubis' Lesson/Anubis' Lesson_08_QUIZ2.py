#    *
#   **
#  ***
# ****
#*****
#이거 그려보자

n = 1
while n <= 5:
    blank = " " * (5 - n)
    star = "*" * n
    line = blank + star
    print(line)
    n += 1
    
