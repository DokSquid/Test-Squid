import random # Random System
import time #Time System

from tkinter import * #Tkinter

root = Tk() 
root.title("Reaction Speed Test") #GUI 제목
root.geometry("480x360+100+300") #(가로x세로+x좌표+y좌표)

root.resizable(False, False) #x,y 값(창 크기)변경 불가


#Definite Functions--------------------------------------------------------------------------------------

def passing(): # pass 명령어를 실행하는 함수
    pass

def showbtn(): # "Press to Start" 버튼 드러내기
    startbtn.pack()
    
def hidebtn(): # "Press to Start" 버튼 숨기기
    startbtn.pack_forget()
    
def showclickbtn(): # "CLICK!" 버튼 드러내기
    clickbtn.pack()
    
def hideclickbtn(): # "CLICK!" 버튼 숨기기
    clickbtn.pack_forget()
    

def comparetime(): # start 이후 몇 ms 지났는지 재는 함수
    global timer
    if endnumber == 0: #endnumber는 기본적으로 0이고 CLICK! 버튼을 누르면 endnumber == 999999가 됨 즉 CLICK을 누르기 전까지 반복
        timer = int((time.perf_counter() - starttime) * 1000) #Start할 때의 시간과 현재 시간의 차이를 ms 단위로 변환해 저장
        root.after(1, comparetime) # 1ms정도 지나고 다시 함수로 (즉 반복의 역할)
        
    
def showfaillabel(): #실패 했을 때 문구 보여주기
    faillabel.pack()
    
def hidefaillabel(): #실패 했을 때 나오는 문구 없애기
    faillabel.pack_forget()
    
def showrestartbtn(): #start버튼 띄우기
    restartbtn.pack()
    
def hiderestartbtn(): #start버튼 없애기
    restartbtn.pack_forget()
    
def restart(): #restart버튼의 명령어
    hideresult() #반응속도 결과 없애기
    hiderestartbtn() #restart버튼 없애기
    hidenowlabel() #NOW! 라벨 없애기
    showbtn() # start버튼 띄우기
    hidefaillabel() #만약을 대비한 실패라벨 숨기기
    timemake() #띄우는 타이밍 랜덤!
    

def showresult(): #반응속도 결괏값 띄우기
    resultlabel.pack()
    
def hideresult(): #반응속도 결괏값 없애기
    resultlabel.pack_forget()

def shownowlabel(): #NOW!라벨 띄우기
    if failfail != 1: # NOW!라벨이 실패 후 시작 전에 뜨지 못하도록
        nowlabel.pack()
    else:
        pass
    
def hidenowlabel(): #NOW!라벨 없애기
    nowlabel.pack_forget()
    
def rooster(): #랜덤한 시간(=timing)이후 NOW!라벨 띄우기
    global strangerooster
    strangerooster = root.after(timing, shownowlabel)
    

def startcommand(): # 시작 버튼 커맨드
    global starttime
    global failfail
    global endnumber
    global timing
    failfail = 333 #시작 버튼을 누르면 NOW!라벨이 뜰 수 있도록
    endnumber = 0
    hidebtn() # 시작 버튼 숨기기
    starttime = time.perf_counter() #시작 시간 체크
    comparetime() #timer 값 1ms 씩 증가시키기 반복 시작 커맨드
    showclickbtn()# CLICK 버튼 띄우기
    rooster() #랜덤한 시간(=timing) 이후 NOW!라벨 띄우기
    
    
def pressed(): # CLICK 버튼 커맨드
    global endnumber
    global timer
    global timing
    endnumber += 999999
    
    if timing > timer: #실패했을때
        global failfail
        hideclickbtn() # CLICK 버튼 숨기기
        showfaillabel() #실패 메시지 보여주기
        showrestartbtn() #restart버튼 띄우기
        failfail = 1 #NOW!라벨이 실패이후 (시작전) 뜨지 못하도록
        root.after_cancel(strangerooster) # 실패했을때 실패한 그 판에서 예약되어있던 NOW!라벨 띄우기 취소
        
    elif timing <= timer: #실패하지 않았을때
        hideclickbtn() # CLICK버튼 숨기기
        hidenowlabel() # NOW!라벨 숨기기
        RS = str(int(timer) - int(timing)) + "ms" #반응속도 값을 문자열형의 반응속도ms 값으로 저장
        resultlabel.config(text = "Reaction Speed : " + RS) #Reaction Speed : 반응속도ms 로 결과값을 변경(config)
        showresult() #결과값 보여주기
        showrestartbtn() # Restart버튼 띄우기
        
def timemake():
    global timing
    timing = random.randint(2000, 6000)
        


#Definite Variables--------------------------------------------------------------------------------------

timing = random.randint(2000, 6000) # timing(NOW!를 띄우는 타이밍) 값을 2초~6초의 랜덤 값으로 정하기
timer = 0 # 시작 후 누르기까지의 시간을 저장하는 변수
endnumber = 1
failfail = 333



#Making Widgets--------------------------------------------------------------------------------------

label1 = Label(root, text='\n\n\nREACTION SPEED TEST!\nGAME RULE!\n 1. Waiting for "NOW!" appeared\n 2. When "NOW!" is appeared, click the "CLiCK!" button\n 3. "NOW!" is printed at the random time')
label1.pack()

faillabel = Label(root, text = 'You pressed "NOW!" too early. You need to be patient')

resultlabel = Label(root, text = "MERONG")
resultlabel.pack()
resultlabel.pack_forget()

nowlabel = Label(root, text = "NOW!")
nowlabel.pack()
nowlabel.pack_forget()


startbtn = Button(root, text = "Press to Start", command = startcommand)
startbtn.pack()

clickbtn = Button(root, text = "CLICK!", command = pressed)

restartbtn = Button(root, text = "Restart", command = restart)

#Error Test Codes--------------------------------------------------------------------------------------

#def test():
#    print(timing, timer)
#    root.after(100, test)
#    
#test()


#Mainloop--------------------------------------------------------------------------------------

root.mainloop()