class Car:
    def __init__(self, price=10000):
        self.price = price

    def run(self):
        print("Car is running")

    def work(self):
        print("Car is working")
        print(f"我是一个汽车，{self}在工作")
        print(f"我的价格是{self.price}元")



a = Car(29)
a.run()
a.work()
print(f"{a}")
b = Car(30)
b.run()
b.work()