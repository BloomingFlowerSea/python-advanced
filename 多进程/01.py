import multiprocess
import time

def coding():
    for i in range(1, 11):
        # if i == 5:
            # time.sleep(1)
        time.sleep(0.1)
        print(f'正在敲第 {i} 遍代码！')


def music():
    for i in range(1, 11):
        # if i == 5:
        #     time.sleep(1)
        time.sleep(0.1)
        print(f'正在听第 {i} 遍音乐......')



# coding()
# music()

# 创建两个进程对象，分别关联上述的两个 目标函数。
# 单任务
p1 = multiprocess.Process(target=coding)
p2 = multiprocess.Process(target=music)

p1.start()
p2.start()
