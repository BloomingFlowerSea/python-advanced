import multiprocess
import time
import os

mylist = [1]
def coding(name, num):
    print(f'coding的pid:{os.getpid()},我的父pid:{os.getppid()}')
    for i in range(1, num):
        mylist.append(i + 1)
    for i in mylist:
       print(f'coding中的列表有{i}')
    #     # if i == 5:
    #         # time.sleep(1)
    #     time.sleep(0.1)
    #     print(f'{name} 正在敲第 {i} 遍代码！')


def music(name, num):
    print(f'coding的pid:{os.getpid()},我的父pid:{os.getppid()}')
    for i in mylist:
        print(f'music中的列表有{i}')
    # for i in range(1, num + 1):
        # if i == 5:
        #     time.sleep(1)
        # time.sleep(0.1)
        # print(f'{name} 正在听第 {i} 遍音乐......')

print(f'主的pid:{os.getpid()}')

if __name__ == '__main__':
    p1 = multiprocess.Process(target=coding, args=('小明', 10))
    p2 = multiprocess.Process(target=music, kwargs={'name': '刘备', 'num': 10})

    p1.start()
    p2.start()
