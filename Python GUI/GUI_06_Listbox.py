from tkinter import *

root = Tk()
root.title("Semi Pharoh's Curses") # 창 이름
root.geometry("640x480+100+300") # 가로 * 세로 +x좌표 +y좌표

root.resizable(False, False) # x사이즈 변경:False, y사이즈 변경:False

#--------------------------------------------------------------------------------------

listbox = Listbox(root, selectmode = "extended", height = 0) 
#selectmode = single :단일선택, extended :다중선택)
#height = 0:모든 리스트 보여줌, height = 3 : 3번째까지만 list보여줌( 스크롤하면 아래에 나옴)
listbox.insert(0, "사과") # (0번째, 사과)
listbox.insert(1, "딸기")
listbox.insert(2, "바나나")
listbox.insert(END, "수박")
listbox.insert(END, "포도")
listbox.pack()

def buttoncommand():
    listbox.delete(END) #마지막 항목 삭제
    print("리스트에는", listbox.size()) # 리스트의 항목 개수 확인
    print("리스트에는" , listbox.get(0,2)) # 0~2번쨰 항목까지 나타냄
    print("선택된 항목", listbox.curselection()) #선택하고 있는 항목을 알려줌( 몇번째 항목을 선택하고 있는지(위치로 반환))

#--------------------------------------------------------------------------------------

root.mainloop()