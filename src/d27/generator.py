"""创建生成器"""

# 创建一个列表
# l = [x * 2 for x in range(5)]
# print(l)
# print("*" * 30)

# # 创建一个生成器
# g = (x * 2 for x in range(5))
# print(g)
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))

# def createNum():
#     print("-" * 20, "start", "-" * 20)
#     a, b = 0, 1
#     for i in range(5):
#         yield b
#         a, b = b, a + b
#     print("-" * 20, "stop", "-" * 20)

# a = createNum()

# while True:
#     try:
#         x = next(a)
#         print(f"value: {x}")
#     except StopIteration as e:
#         # print(f"生成器返回值 {e.value}")
#         break

# 生成器使用案例：处理大量数据
# import time

# start = time.time()
# print(sum([i for i in range(100000000)]))
# end = time.time()
# print(f"使用推导式的耗时: {end - start}", "\n这是一个分割线")

# start1 = time.time()
# print(sum(i for i in range(100000000)))
# end1 = time.time()
# print(f"使用生成器的耗时: {end1 - start1}")

"""读取大文件"""
def read_file(file_path):
    BLOCK_SIZE = 200

    with open(file_path, 'r', encoding='utf-8') as f:
        while True:
            block = f.read(BLOCK_SIZE)
            if block:
                yield block
            else:
                return

a = read_file("/Users/fri/Desktop/github/learn-python/src/d27/generator.py")
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))

