class Parent:
    def greet(self):
        print("父类问候")


class Child(Parent):
    def greet(self):
        print("子类问候（重写父类方法）")
        super().greet()  # 调用父类方法


c = Child()
c.greet()
