## sys

python 中的 sys 模块提供访问由解释器使用后维护的变量的接口，并提供了一些函数用来和解释器交互，操控python的运行时环境

## 常用变量

```py
import sys

# print(f"返回 python 版本号: {sys.version}\n")

# print(f"表示操作系统承载的最大int值: {sys.maxsize}\n")

# print(f"当前脚本的path环境变量，: {sys.path}\n")

"""sys.platform
返回操作系统平台，在编写跨平台应用时很有用
windows -> 'win32'
linux -> 'linux'
mac -> 'darwin'
"""
# print(f"返回操作系统平台，在编写跨平台应用时很有用: {sys.platform}\n")


# print(f"将 python 脚本运行时的脚本名以及参数作为一个list 并输出。实现从程序外部向程序内容传递参数: \n{sys.argv}\n")
# python sys.py --haha -D
# ['sys.py', '--haha', '-D']

"""sys.executable
一个字符串，个基础python解释器的可执行二进制文件的绝对路径。
如果python无法检索其可执行文件的真实路径，sys.executable则将为空字符串或None
"""
# print(sys.executable) 
# /Users/fri/.local/bin/python

"""sys.byteorder
本地字节顺序的指示符——在大端序（最高有效位优先）操作系统上值为'big'
在小端序（最底有效位优先）操作系统上为'little'
"""
# print(sys.byteorder)

"""sys.version_info
包含版本号的五个组件的元组：major, minor, micro, releaselevel, serial
"""
# print(sys.version_info)
# sys.version_info(major=3, minor=13, micro=15, releaselevel='final', serial=0)

# print(sys.stdin) # 标准输入
# print(sys.stdout) # 标准输出
# print(sys.stderr) # 标准错误
```

## 常用方法


```py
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
```