import os 

# print(os.name) 
# linux 系统返回 posix
# windows 系统返回 nt

# 返回系统环境变量
# print(os.environ)

# 返回用于系统路径的分割符
# print(os.sep)

# 返回文件换行的分割符
# print(f"{os.linesep}")
# print(f"{os.linesep!r}")  # mac 是 '\n'

# 返回当前工作的目录路径
print(os.getcwd())

