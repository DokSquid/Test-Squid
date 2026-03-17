from tkinter import *

root = Tk()
root.title("Semi Pharoh's Curses") # 창 이름
root.geometry("640x480+100+300") # 가로 * 세로 +x좌표 +y좌표

root.resizable(False, False) # x사이즈 변경:False, y사이즈 변경:False

#--------------------------------------------------------------------------------------

checkvar = IntVar() #checkvar에 int형으로 값을 저장한다
checkbox = Checkbutton(root, text ="체크", variable = checkvar)
#checkbox.select() #자동 선택 처리
#checkbox.deselect() #자동 선택 해제 처리
checkbox.pack()

checkvar2 = IntVar()
checkbox2 = Checkbutton(root, text = "체크2", variable = checkvar2)
checkbox2.pack()

def buttoncommand():
    print(checkvar.get()) #0: 체크 해제, 1: 체크 완료
    #체크 여부를 정수로 변환한 값인 IntVar의 값을 반환받아 출력
    print(checkvar2.get())

btn = Button(root, text = "클릭", command = buttoncommand)
btn.pack()

#--------------------------------------------------------------------------------------

root.mainloop()


