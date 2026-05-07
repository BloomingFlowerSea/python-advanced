import multiprocess
import time
import threading

l = [1]
cnt = 1
def coding():
    global cnt
    for i in range(1, 11):
        # if i == 5:
            # time.sleep(1)
        time.sleep(0.1)
        cnt += 1
        l.append(cnt)
        # print(f'正在敲第 {i} 遍代码！')


def music():
    global cnt
    for i in range(1, 11):
        # if i == 5:
        #     time.sleep(1)
        time.sleep(0.1)
        cnt += 1
        l.append(cnt)
        # print(f'正在听第 {i} 遍音乐......')



# coding()
# music()

p1 = threading.Thread(target=coding)
p2 = threading.Thread(target=music)

p1.start()
p2.start()

time.sleep(2)
print(l)