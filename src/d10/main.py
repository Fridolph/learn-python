class ClassName: 
    """类的文档字符串"""

    # 类属性，所有实例共享
    class_attribute = "共享属性"

    # 初始化方法，构造函数
    def __init__(self, param1, param2):
        # 实例属性，每个对象独有
        self.instance_attr1 = param1
        self.instance_attr2 = param2
    
    # 实例方法
    def instance_method(self):
        return f"实例方法访问：{self.instance_attr1}"

# 创建对象
obj1 = ClassName("值1", "值2")
obj2 = ClassName("x", "y")

# 访问属性和方法
print(obj1.instance_attr1)
print(obj1.instance_method())

print(ClassName.class_attribute) # 通过类名访问类属性
obj2.class_attribute = "修改了共享属性"
print(obj2.instance_method())
print(obj2.class_attribute) # 通过实例访问类属性