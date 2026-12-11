# 进程

一个程序运行起来后，代码 + 用到的资源称之为进程，它是操作系统分配资源的基本单元。可以通过线程完成多任务

进程的状态：

- 就绪态：运行的条件都已满足，正在等待cpu执行
- 执行态：CPU正在执行其功能
- 等待态：等待某些条件满足，如sleep时，此时就处于等待态

## 进程的创建

multiprocessing 模块通过创建一个 Process 对象然后调用它的 start() 方法来生成进程，Process与threading.Thread API 相同

### 进程间同步 Queue

Process 之间需要通信，操作系统提供了许多机制来实现进程间的通信

可以使用 multiprocessing 模块的 Queue实现多进程之间的数据传递；
Queue本身是一个消息队列程序：

```py
# coding=utf-8

from multiprocessing import Queue

# 初始化队列，最多容纳三条消息
q = Queue(3)

q.put("消息1")
q.put("消息2")

print(q.full())  # False

q.put("消息3")
print(q.full())  # True

# 队列已满：
# 第一次尝试最多等待 2 秒，第二次立即返回
try:
    q.put("消息4", True, 2)
except:
    print("消息队列已满，现有消息数量：%s" % q.qsize())

try:
    q.put_nowait("消息4")
except:
    print("消息队列已满，现有消息数量：%s" % q.qsize())

# 判断队列是否已满，再尝试写入
if not q.full():
    q.put_nowait("消息4")

# 判断队列是否为空，再尝试读取
if not q.empty():
    for i in range(q.qsize()):
        print(q.get_nowait())

```

### queue 实例

在父进程中创建两个子进程，一个往 queue 里写数据，一个往queue 里读数据

```py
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

```

这个程序通过多进程实现了一个简单的生产者-消费者模型，生产者负责将数据写入队列，消费者则从队列中读取数据。

## 进程间同步 Lock

锁是为了确保数据一致性。比如读写锁，每个进程给一个变量增加1，但是如果在一个进程读取但还没有写入时，另外的进程同时也读取并写入该值，则最后写入的值是错误的。这时就需要加锁来保持数据一致性。

通过使用Lock来控制一段代码在同一时间只能被一个进程执行。

Lock对象的两个方法:

- `acquire()` 用来获取锁
- `release()` 用来释放锁

当一个进程调用 `acquire()` 时，如果锁的状态为 `unlocked` 那么会立即修改 `locked` 并返回，这时该进程即获得了锁。

如果锁的状态为 `locked` 那么调用 `acquire()` 的进程则阻塞

Lock 的语法说明：

- lock = multiprocessing.Lock() 创建一个锁
- lock.acquire() 获取锁
- lock.release() 释放锁
- with lock 自动获取、释放锁，类似于 `with open() as f:`

## 进城池 Pool

当需要创建的字进程数量不多时，可以直接利用 multiprocessing 中的 Process 动态生成多个进程，但如果是上百甚至上千个目标，手动的创建进程的工作量巨大，此时就可以利用到 multiprocessing 模块提供的 Pool 方法

语法说明：

`multiprocessing.pool.Pool([processes, [, initializer[, initargs[, maxtasksperchild[, context]]]]])`

- process 工作进程数目，如果processes为None，则使用 os.cpu_count() 返回的值
- initializer 如果 initializer 不为None，则每个工作进程将会在启动时调用 initializer(*initargs) 
- maxtasksperchild 一个工作进程在它退出或被一个新的工作进程代替之前能完成的任务数量，为了释放未使用的资源
- context 用于指定启动的工作进程的上下文

两种方式向进程池提交任务：

- `apply(fn[, args[, kwds]])` 阻塞方式
- `apply_async(fn[, args[, kwds]])` 非阻塞方式

使用非阻塞方式调用 fn 并行执行，阻塞方式必须等待上一个进程退出才能执行下一个进程；
args为传递给fn的参数列表，kwds为传递给fn的关键字参数列表