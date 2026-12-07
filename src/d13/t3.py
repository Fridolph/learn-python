class Engine:
    def start(self):
        print("引擎启动")

class Car:
    def __init__(self):
        self.engine = Engine() # 组合关系
    
    def drive(self):
        self.engine.start()
        print("汽车行驶")

my_car = Car()
my_car.drive()