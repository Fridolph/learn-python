class Base:
    def __init__(self):
        self.__value = 42  # 避免子类意外修改

    def get_value(self):
        return self.__value


class Derived(Base):
    def __init__(self):
        super().__init__()
        self.__value = 100  # 实际上是不同的属性

    def show_value(self):
        print(f"Derived 类的 __value是: {self.__value}")
        print(f"继承 Base 类的 __value是: {super().get_value()}")


obj = Derived()

# 可以看到 _Base__value 和 _Derived__value 两个不同的属性
obj.show_value()
