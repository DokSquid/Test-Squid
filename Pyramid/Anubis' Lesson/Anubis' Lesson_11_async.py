import asyncio #Async Input Output

#코루틴을 만들어야해
#코루틴:asyncio에서 쓰는 이상한 자기만의 함수

#async def greeting(): 
#    print('Hello, World')
##코루틴 함수 정의하기


#* Scope / 지역변수 : 그 해당 칸에서만 이 변수를 씀

async def task_one():
    for i in range(5):
        print("A", str(i))
        await asyncio.sleep(3) #나 멈추는 동안 다른 거 해주세요, 돌아오면 다시 저좀 봐주세요
        # await : await이 붙은 함수를 처리 완료 할 때 까지 다른거에 신경써주세요

async def task_two():
    for i in range(5):
        print("B", str(i))
        await asyncio.sleep(1)
        
#여기서 이 과정을 해야함
# event loop : 관리자! 실행 순서 결정

#프로그램 시작 시 가장 먼저 시행 main()

async def main():
    await asyncio.gather(task_one(), task_two())
asyncio.run(main())