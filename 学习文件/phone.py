class Phone:
    
    def __init__(self, color, number):
        self.color = color
        self.number = number


    def open(self):
        print("打开手机")

    def close(self):
        print("关闭手机")

    def take_photo(self):
        print("拍照")

    def how(self):
        print(f"我的价格是{self.price}")

    def __str__(self):
        return f'我是一个手机，我的属性:\n颜色：{self.color}, 数量：{self.number}'

    def __del__(self):
        print(f'{self}被删除了')


a = Phone("蓝色", 4)
b = Phone("红色", 6)
print(a)
print(b)


