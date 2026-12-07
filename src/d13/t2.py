class A:
    def method(self):
        print("A的方法")


class B:
    def method(self):
        print("B的方法")


class C(A, B):
    # def method(self):
        # print("C的方法")
    # 方法解析顺序（MRO）：C -> A -> B -> object
    pass


c = C()
c.method()  # 输出：A的方法
print(C.mro())  # 查看方法解析顺序
