from tkinter import *

root = Tk()
root.title("Semi Pharoh's Curses")
root.geometry("640x480+100+300")

root.resizable(False, False)


checkvar = IntVar() 
checkbox = Checkbutton(root, text ="체크", variable = checkvar)
checkbox.pack()


def buttoncommand():
    print(checkvar.get()) 

btn = Button(root, text = "클릭", command = buttoncommand)
btn.pack()

root.mainloop()



#chevar.get()에서 .get()을 뺴면 왜 정상 작동이 안될까....

#from Python GUI\GUI_07_Checkbox.py
