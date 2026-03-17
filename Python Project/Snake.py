#Snake
from tkinter import *
root = Tk()
root.title("Snake") #GUI 제목
root.geometry("480x480+100+300") #(가로x세로+x좌표+y좌표)

root.resizable(False, False) #x,y 값(창 크기)변경 불가

timegap = 1000 #ms단위
root.grid_rowconfigure((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15), weight=1) 
root.grid_columnconfigure((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13), weight=1)

photo = PhotoImage(file = "Pyramid/Ra.png")
photo2 = PhotoImage(file = "Pyramid/Cactus.png")
snake1label = Label(root, image = photo)
snake2label = Label(root, image = photo2)

(x1, y1) = (7, 7)
(x2, y2) = (6, 7)

def griding():
    snake1label.grid(row = y1, column = x1)
    snake1label.tkraise()
    snake2label.grid(row = y2, column = x2)
    snake2label.tkraise()


#x좌표 y좌표는 계속 변할거고 1초마다 griding함수로 그 좌표를 갱신할거임



def xdirection():
    return x1 - x2

def ydirection():
    return y1 - y2

def x():
    global x1
    return x1
    
def y():
    global y1
    return y1

snake1label.grid(row = y1, column = x1)

xmedium = 0
ymedium = 0
def xmove():
    global x1
    global x2
    global xmedium
    medium = x1
    if xdirection() > 0:
        x1 += 1
    elif xdirection() < 0:
        x1 -= 1
    x2 = medium
def ymove():
    global y1
    global y2
    global ymedium
    ymedium = y1
    if ydirection() > 0:
        y1 += 1
    elif ydirection() < 0:
        y1 -= 1
    y2 = ymedium


    

bump = False
def bumpT():
    global bump
    bump = True

def bumpF():
    global bump
    bump = False

def startcmd():
    global bump
    global x1
    if bump == False:
        if y1 == y2:
            root.after(timegap, xmove)
            if 1 < x1 and x1 < 13:
                root.after(timegap + 1, griding)
            root.after(timegap + 2, startcmd)
            if x1 == 14 or x1 == 0:
                bumpT()





for i in range(1, 14): #좌표평면에 좌표 꽉 채우는 코드
    for j in range(1, 14):
        squarelabel = Label(root, text="□")
        squarelabel.grid(row=i, column=j)


def leftbtncmd():
    global x1
    global x2
    if x1 - x2 > 0:
        pass
    elif x1 - x2 <= 0:
        x1 -= 1

def rightbtncmd():
    pass

def upbtncmd():
    pass

def downbtncmd():
    pass

leftbtn = Button(root, text = "←", command = leftbtncmd)
rightbtn = Button(root, text = "→", command = rightbtncmd)
upbtn = Button(root, text = "↑", command = upbtncmd)
downbtn = Button(root, text = "↓", command = downbtncmd)

leftbtn.grid(row = 15, column = 6)
rightbtn.grid(row = 15, column = 8)
upbtn.grid(row = 14, column = 7)
downbtn.grid(row = 15, column = 7)


startcmd()


root.mainloop()