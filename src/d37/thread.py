from threading import Thread
import time

g_num = 100

def work1():
    global g_num
    for i in range(3):
        g_num += 1

    print(f"--- in work1, g_num is {g_num}")

def work2():
    global g_num
    g_num += 1
    print(f"--- in work2, g_num is {g_num}")

print(f"线程创建之前 g_num is {g_num}")

t1 = Thread(target = work1)
t1.start()

# 延迟一会儿，保证t1线程执行完
time.sleep(1)

t2 = Thread(target = work2)
t2.start()