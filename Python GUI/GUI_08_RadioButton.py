from tkinter import *

root = Tk()
root.title("Semi Pharoh's Curses") # 창 이름
root.geometry("640x480+100+300") # 가로 * 세로 +x좌표 +y좌표

root.resizable(False, False) # x사이즈 변경:False, y사이즈 변경:False

#--------------------------------------------------------------------------------------
#RadioButton : n지선다 같은것

label1 = Label(root, text = "메뉴를 선택하세요").pack() #pack 여기에 가능
burgervar = IntVar() #여기에 int형으로 값을 저장

burgerbtn1 = Radiobutton(root, text = "햄버거1", value = 1, variable = burgervar)
burgerbtn2 = Radiobutton(root, text = "햄버거2", value = 2, variable = burgervar)
burgerbtn3 = Radiobutton(root, text = "햄버거3", value = 3, variable = burgervar)


burgerbtn2.select() #먼저 눌러져 있음

burgerbtn1.pack()
burgerbtn2.pack()
burgerbtn3.pack()

label2 = Label(root, text = "음료도 선택").pack()

drinkvar = StringVar()
drinkbtn1 = Radiobutton(root, text = "음료1", value = "문자1", variable = drinkvar)
drinkbtn2 = Radiobutton(root, text = "음료2", value = "문자2", variable = drinkvar)

drinkbtn1.select()

drinkbtn1.pack()
drinkbtn2.pack()

def buttoncommand():
    print(burgervar.get()) #선택된 햄버거의 value값
    print(drinkvar.get()) #선택된 음료의 value값 출력
btn = Button(root, text = "클릭", command = buttoncommand)
btn.pack()

#--------------------------------------------------------------------------------------

root.mainloop()
