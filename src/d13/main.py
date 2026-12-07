class MyClass:
    def instance_method(self): 
        print(f"实例方法调用，self: {self}")

    @classmethod
    def class_method(cls): 
        print(f"类方法调用, cls: {cls}")

    @staticmethod
    def static_method():
        print(f"静态方法调用，不接受任何特殊参数")

obj = MyClass()
obj.instance_method() # 实例方法
MyClass.class_method() # 类方法（也可以通过实例调用
MyClass.static_method() # 静态方法，也可通过实例调用