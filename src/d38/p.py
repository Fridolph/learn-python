from multiprocessing import Queue
from queue import Empty, Full


def main():
    # 初始化队列，最多容纳三条消息
    q = Queue(3)

    q.put("消息1")
    q.put("消息2")

    print("放入两条后，队列是否已满：", q.full())  # False

    q.put("消息3")

    print("放入三条后，队列是否已满：", q.full())  # True

    # 队列已满时，最多等待 2 秒
    try:
        q.put("消息4", block=True, timeout=2)
    except Full:
        print("等待 2 秒后：队列仍然已满，无法放入消息4")

    # 队列已满时，立即抛出 Full
    try:
        q.put_nowait("消息4")
    except Full:
        print("立即写入失败：队列已满")

    # 读取消息
    print("开始读取消息：")

    while True:
        try:
            # 最多等待 0.5 秒，避免立即读取时数据尚未准备好
            message = q.get(timeout=0.5)
            print(message)
        except Empty:
            print("暂时没有更多消息，结束读取")
            break

    # 当前进程不再使用队列时，关闭并等待后台线程结束
    q.close()
    q.join_thread()


if __name__ == "__main__":
    main()
