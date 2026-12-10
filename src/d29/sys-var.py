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