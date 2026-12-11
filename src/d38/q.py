from multiprocessing import Process, Queue
import random
import time


# 写入进程执行的代码
def write(q):
    for value in ["A", "B", "C"]:
        print("Put %s to queue..." % value)
        q.put(value)
        time.sleep(random.random())


# 读取进程执行的代码
def read(q):
    while True:
        if not q.empty():
            value = q.get(True)
            print("Get %s from queue." % value)
            time.sleep(random.random())
        else:
            break


if __name__ == "__main__":
    # 父进程创建队列，并传给各个子进程
    q = Queue()

    pw = Process(target=write, args=(q,))
    pr = Process(target=read, args=(q,))

    # 启动写入进程，并等待其结束
    pw.start()
    pw.join()

    # 启动读取进程，并等待其结束
    pr.start()
    pr.join()

    print()
    print("所有数据都写入并且读完")
