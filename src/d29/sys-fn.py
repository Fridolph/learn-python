import sys

# 退出程序，正常退出时 exit(0)
# print(sys.exit(0))

# 返回系统导入的模块字段，key 模块名， value 为模块
# print(sys.modules)

# 返回所有导入的模块名列表
# print(sys.modules.keys())

# 返回unicode 实现使用的当前默认字符串编码的名称
# print(sys.getdefaultencoding()) # utf-8

# 返回用于在unicode文件名和字节文件名之间进行转换的编码名称
# print(sys.getfilesystemencoding()) # utf-8

# 返回最大递归次数
# print(sys.getrecursionlimit()) # 1000

# 获取对象占用的内存大小（用字节表示）
# for obj in [int(), float(), list(), tuple(), set(), dict(), object()]:
    # print(str(obj.__class__).ljust(20), sys.getsizeof(obj))

# objs = { 'int': int(), 'float': float(), 'list': list(), 'tuple': tuple(), 'set': set(), 'dict': dict(), 'object': object() }
# for name, obj in objs.items():
#     print(f"{name:<10} {str(type(obj)):<20} {sys.getsizeof(obj)} bytes")
# int        <class 'int'>        28 bytes
# float      <class 'float'>      24 bytes
# list       <class 'list'>       56 bytes
# tuple      <class 'tuple'>      40 bytes
# set        <class 'set'>        216 bytes
# dict       <class 'dict'>       64 bytes
# object     <class 'object'>     16 bytes

# 返回obj引用计数，返回的计数通常比预期高一个。
# 因为它包含（临时）引用作为参数
# print(sys.getrefcount(objs)) # 2

# 获取当前正在处理的异常类
# exc_type, exc_value, exc_traceback 当前处理的异常详细信息
# print(sys.exc_info)

# 从标准输入读一行，会读取末尾的换行符
# print(r"请输入文本：")
# print(sys.stdin.readline())

# 向校准输出写入内容
# print(sys.stdout.write('hello python\n')) # 13