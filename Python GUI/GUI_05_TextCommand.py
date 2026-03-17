from tkinter import *

root = Tk()
root.title("Semi Pharoh's Curses") # 창 이름
root.geometry("640x480+100+300") # 가로 * 세로 +x좌표 +y좌표

root.resizable(False, False) # x사이즈 변경:False, y사이즈 변경:False

#--------------------------------------------------------------------------------------

text1 = Text(root, width = 30, height = 1)
text1.pack()
# Text 입력란 만들기

text2 = Text(root, width = 30, height = 1)
text2.pack()
text2.insert(END, "글자를 입력하세요") #텍스트 입력란에 들어갈 문구
#위 문구는 지우기 가능, 건들이기 가능

e = Entry(root, width = 300)
e.pack()
#enter를 입력할 수 없는 text 입력 란

def buttoncommand2():
    print(text1.get("1.0", END)) #text1.get("a.b", END) text1의 a줄 b번째 글자부터 END(끝)까지 얻어온 값
    print(e.get()) #entry의 값
    
    text1.delete("1.0", END)
    e.delete(0, END)
    #내용 삭제
    

BUTTON = Button(root, text = "클릭", command = buttoncommand2)
BUTTON.pack()

#--------------------------------------------------------------------------------------

root.mainloop()