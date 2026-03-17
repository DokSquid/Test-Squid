# Rock Scissors Paper

import random


from tkinter import *

root = Tk()
root.title("Rock! Scissors! paper!") #GUI 제목
root.geometry("640x480+100+300") #(가로x세로+x좌표+y좌표)

root.resizable(False, False) #x,y 값(창 크기)변경 불가

root.grid_rowconfigure((1, 2, 3, 4, 5, 6, 7, 8, 9, 10), weight=1) 
root.grid_columnconfigure((1, 2, 3, 4, 5, 6, 7, 8, 9, 10), weight=1)
#그리드의 격자 형성

#------------------------------------------------------------

def hidestartbtn():
    startbtn.grid_forget()
    
def showRlabel():
    Rlabel.grid(row = 4, column =4)
    
def hideRlabel():
    Rlabel.grid_forget()
    
def showSlabel():
    Slabel.grid(row = 4, column =5)
    
def hideSlabel():
    Slabel.grid_forget()
    
def showPlabel():
    Plabel.grid(row = 4, column =6)
    
def hidePlabel():
    Plabel.grid_forget()
    
def showpcresultlabel():
    pcresultlabel.grid(row = 5, column =6)
    
def hidepcresultlabel():
    pcresultlabel.grid_forget()
    
    
def ROCKSCISSORSPAPER():
    root.after(500, showRlabel)
    root.after(999, hideRlabel)
    root.after(1000, showSlabel)
    root.after(1499, hideSlabel)
    root.after(1500, showPlabel)
    root.after(1999, hidePlabel)

    
def showAllbtn():
    Rbtn.grid(row = 3, column = 4)
    Sbtn.grid(row = 3, column = 5)
    Pbtn.grid(row = 3, column = 6)
    
def Rcmd():
    global value
    value = 1
def Scmd():
    global value
    value = 2
def Pcmd():
    global value
    value = 3

def startcommand():
    global value
    pcresultmake()
    hidestartbtn()
    ROCKSCISSORSPAPER()
    showAllbtn()
    root.after(2000, showpcresultlabel)
    root.after(2000, userresultcmd)
    value = 0
    
def pcresultmake():
    global pcintresult
    global pcresult
    global pcprintresult
    pcintresult = random.randint(1, 3)
    if pcintresult == 1:
        pcresult = "ROCK"
    elif pcintresult == 2:
        pcresult = "SCISSORS"
    elif pcintresult == 3:
        pcresult = "PAPER"
    pcprintresult = f"Computer's Result : {pcresult}"
    pcresultlabel.config(text = pcprintresult) #pcresultlabel 갱신 코드
    
def winmake():
    global youwin
    if (pcintresult == 1 and value == 3) or (pcintresult == 2 and value == 1) or (pcintresult == 3 and value == 2): #playerwin
        youwin = "YOU WIN"
    elif (pcintresult == 1 and value == 2) or (pcintresult == 2 and value == 3) or (pcintresult == 3 and value == 1): #playerlose
        youwin = "YOU LOSE"
    elif (pcintresult == 1 and value == 1) or (pcintresult == 2 and value == 2) or (pcintresult == 3 and value == 3): #DRAW
        youwin = "DRAW"
        
def reallyvalue(): # USER의 누른 버튼 값을 문자열로 realvalue에 저장
    global realvalue
    if value == 1:
        realvalue = "ROCK"
    elif value == 2:
        realvalue = "SCISSORS"
    elif value == 3:
        realvalue = "PAPER"

def userresultcmd():
    global value
    global youwin
    reallyvalue()
    userresultlabel.config(text = f"Your Result : {realvalue}")
    userresultlabel.grid(row = 5, column = 4)
    winmake()
    winlabel.config(text = youwin)
    winlabel.grid(row = 6, column = 5)
    if value == 0:
        userresultlabel.grid_forget()
        pcresultlabel.grid_forget()
        winlabel.grid_forget()
        fastlabel.grid(row = 5, column = 5)
    restartbtn.grid(row = 7, column = 5)
        
def restartcmd():
    restartbtn.grid_forget()
    fastlabel.grid_forget()
    Rbtn.grid_forget()
    Sbtn.grid_forget()
    Pbtn.grid_forget()
    startbtn.grid(row = 2, column =5)
    winlabel.grid_forget()
    userresultlabel.grid_forget()
    pcresultlabel.grid_forget()
    


#------------------------------------------------------------
realvalue = "ERROR"
value = 0
pcresult = "this is a value which is indicator of computer's random choice (ROCK, SCISSORS, PAPER)"
pcintresult = 0
pcprintresult = ""
youwin = 3
userresult = realvalue  

#------------------------------------------------------------

explabel = Label(root, text='Press "Press to Start"\n2. three images will appear, Rock, Scissors and Paper\n3. You should press one of them\n  before the message disappears')
explabel.grid(row = 1, column = 5)

startbtn = Button(root, text = "Press to Start", command = startcommand)
startbtn.grid(row = 2, column =5)

Rlabel = Label(root, text = "ROCK!")
Rlabel.grid()
Rlabel.grid_forget()

Slabel = Label(root, text = "SCISSORS!")
Slabel.grid()
Slabel.grid_forget()

Plabel = Label(root, text = "PAPER!")
Plabel.grid()
Plabel.grid_forget()

Rimage = PhotoImage(file = "Python Project\Project Images\Rock.png").zoom(2, 2)
Rbtn = Button(root, image = Rimage, command = Rcmd)
Rbtn.grid()
Rbtn.grid_forget()


Simage = PhotoImage(file = "Python Project\Project Images\Scissors.png").zoom(2, 2)
Sbtn = Button(root, image = Simage, command = Scmd)
Sbtn.grid()
Sbtn.grid_forget()


Pimage = PhotoImage(file = "Python Project\Project Images\Paper.png").zoom(2, 2)
Pbtn = Button(root, image = Pimage, command = Pcmd)
Pbtn.grid()
Pbtn.grid_forget()

userresultlabel = Label(root, text = "Hello")
userresultlabel.grid()
userresultlabel.grid_forget()

magiclabel = Label(root, text = "")
magiclabel.grid(row = 6, column = 5)

pcresultlabel = Label(root, text = pcresult)
pcresultlabel.grid()
pcresultlabel.grid_forget()

winlabel = Label(root, text = youwin)
winlabel.grid()
winlabel.grid_forget()

fastlabel = Label(root, text = 'CLICK FASTLY! "Are you snail...?"')
fastlabel.grid()
fastlabel.grid_forget()

restartbtn = Button(root, text = "Restart", command = restartcmd)
restartbtn.grid()
restartbtn.grid_forget()


#------------------------------------------------------------
root.mainloop()