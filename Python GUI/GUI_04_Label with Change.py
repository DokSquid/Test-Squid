from tkinter import *

root = Tk()
root.title("GUI") #GUI 제목
root.geometry("640x480+100+300") #(가로x세로+x좌표+y좌표)

root.resizable(False, False) #x,y 값(창 크기)변경 불가

#--------------------------------------------------------------------------------------

label1 = Label(root, text="안녕하세요")
label1.pack()
#글씨 추가하기

photo1 = PhotoImage(file="Pyramid/Ra.png")
label2 = Label(root, image=photo1)
label2.pack()
#글씨와 사진 함께 추가하기

def change():
    label1.config(text="안녕 못해요") 
    
    global photo2 #이거는 뭔지 모르지만 이렇게 해야 photo2를 시스템이 버리지 않는다네요;;
    photo2 = PhotoImage(file="Pyramid/Cactus.png")
    label2.config(image=photo2)
#change라는 command는 label1의 text를 "안녕 못해요"로 바꾼다
#change라는 command는 label2의 image를 photo2로 바꾼다

btn = Button(root, text="PUSH", command=change)
btn.pack()
#버튼을 누르면 change command가 시행되도록

#--------------------------------------------------------------------------------------

root.mainloop()