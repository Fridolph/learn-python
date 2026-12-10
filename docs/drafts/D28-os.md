OS库介绍：

os 模块提供了操作系统的功能接口函数，当os模块被导入后，它会自动适应不同的操作平台，根据不同的平台进行相应的操作。

`import os`

## 系统相关变量和操作

```py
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
```