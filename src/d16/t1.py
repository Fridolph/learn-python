# class MusicPlayer(object):
#     """python 中的单例"""

#     # 定义类属性记录单例对象引用
#     instance = None

#     def __init__(self):
#         print("初始化执行")

#     def __new__(cls, *args, **kwargs):
#         # 1. 判断类属性是否已经被赋值
#         if cls.instance is None:
#             cls.instance = super().__new__(cls)
        
#         # 2. 返回类属性的单例引用
#         return cls.instance

# mp = MusicPlayer()

# print(mp)

class MusicPlayer(object):
    # 记录第一个被创建对象的引用
    instance = None

    # 记录是否执行过初始化动作
    init_flag = False

    def __new__(cls, *args, **kwargs):
        # 1. 判断类属性是否为空对象
        if cls.instance is None:
            # 2. 调用父类的方法，为第一个对象分配空间
            cls.instance = super().__new__(cls)

        # 3. 返回类属性保存的对象引用
        return cls.instance

    def __init__(self):
        if not MusicPlayer.init_flag:
            print("初始化 MusicPlayer 类实例")
            MusicPlayer.init_flag = True

# 创建多个对象

p1 = MusicPlayer()
print(p1)

p2 = MusicPlayer()
print(p2)

print(f'p1 和 p2 {"是" if p1 == p2 else "不是"}同一个实例')