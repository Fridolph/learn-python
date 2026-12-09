# with

在 python 中，文件操作，数据库操作都需要在程序执行完毕进行清理操作。这会导致经常忘记手动关闭，因此python集成了自动操作，例如文件使用后，自动释放资源。

上述场景描述 转换成 python语法就是 with ... as 语句，即上下文管理，它在python中实现了自动分配并释放资源。

```py
with 表达式 as 变量名:
    # todo 代码块
```

其中 as 变量名可以省略，若使用 表示将前文表达式的结果保存到一个变量中。

with 语句可以自动管理上下文资源，无论什么原因跳出 with 块，都能确保文件正确地关闭，以此来达到释放资源的目的，简单来说就是不用手写 close()

## with 工作原理

定义原则，是with 所求值的对象必须有一个enter() 方法， 一个 exit()方法

执行步骤：

1. 紧跟with 后面的语句被求值后，返回对象的 enter() 方法被调用，这个方法的返回只被赋值给as 后面的变量
2. 当with 后面的代码块全部被执行完之后，将调用前面返回对象的 exit() 方法

```py
"""定义一个类具体说明 with 是如何工作的
实现了特殊 enter() exit() 称为该类对象遵守了上下文管理器协议
该类对象的实例对象，被称为上下文管理器
"""

class MyContentMgr(object):
    def __enter__(self):
        print("enter 方法被调用执行了")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("exit 方法被调用执行了")

    def show(self):
        print("show 方法被调用执行了")

with MyContentMgr() as file:
    file.show()

# 打印结果为：
# enter 方法被调用执行了
# show 方法被调用执行了
# exit 方法被调用执行了
```
