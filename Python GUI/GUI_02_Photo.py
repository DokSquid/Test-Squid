from tkinter import *

root = Tk()
root.title("GUI") #GUI 제목
root.geometry("640x480+100+300") #(가로x세로+x좌표+y좌표)

root.resizable(False, False) #x,y 값(창 크기)변경 불가

#--------------------------------------------------------------------------------------

photo = PhotoImage(file="Pyramid/Ra.png")
button7 = Button(root, image=photo)
button7.pack()
#글자 대신 이미지가 버튼의 속성이 되

#--------------------------------------------------------------------------------------

root.mainloop()