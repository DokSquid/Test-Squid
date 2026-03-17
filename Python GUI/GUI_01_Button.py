from tkinter import *

root = Tk()
root.title("GUI") #GUI 제목
root.geometry("640x480+100+300") #(가로x세로+x좌표+y좌표)

root.resizable(False, False) #x,y 값(창 크기)변경 불가

#--------------------------------------------------------------------------------------

button1 = Button(root, text="버튼1") #버튼 위젯 생성
button1.pack() #버튼 위젯 실제로 메인에 추가

button2 = Button(root, padx=5, pady=10, text="버튼2")
button2.pack()

button3 = Button(root, padx=10, pady=5, text="버튼3333333333")
button3.pack()
 #padx=글자가 있는 기본 버튼 크기에서 x방향 늘리는 사이즈 값     (안고정크기)
 # pady=글자가 있는 기본 버튼 크기에서 y방향 늘리는 사이즈 값     (안고정크기)

button4 = Button(root, width=10, height=3, text="버튼4")
button4.pack()

button5 = Button(root, width=10, height=3, text="버튼5555555555")
button5.pack()
#width=넓이, height=높이     (고정크기)

button6 = Button(root, fg="red", bg="yellow", text="버튼6")
button6.pack()
#fg: Forground color(글자색깔), bg: Background color(배경색깔)

#--------------------------------------------------------------------------------------

root.mainloop()