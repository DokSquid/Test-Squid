from tkinter import *

root = Tk()
root.title("GUI") #GUI 제목
root.geometry("640x480+100+300") #(가로x세로+x좌표+y좌표)

root.resizable(False, False) #x,y 값(창 크기)변경 불가

#--------------------------------------------------------------------------------------

def buttoncommand1():
    print("버튼이 클릭되었어요")

button8 = Button(root, text="동작하는 버튼", command=buttoncommand1)
button8.pack()

def justpasscommand():
    pass
#큰 틀만 써놓고 오류는 나지 않기 위해 그냥 지나가는 pass 명령어를 사용

#--------------------------------------------------------------------------------------

root.mainloop()