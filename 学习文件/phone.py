class Phone:
    price = 100
    def open(self):
        print("打开手机")

    def close(self):
        print("关闭手机")

    def take_photo(self):
        print("拍照")

    def how(self):
        print(f"我的价格是{self.price}")

    def __str__(self):
        return "其实我是假的"

# for i in range(24):
    # name = 'a' + i

a = Phone()
a.price = 998
a.how()
print(f"{a}")