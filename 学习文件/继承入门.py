
class Father1:
    # def __init__(self):
    #     super().__init__()
    #     print("我是Father1")

    # def __str__(self):
    #     return 'Father1'
    
    def walk(self):
        print('Father1')
    pass


class Father2:
    # def __init__(self):
    #     super().__init__()
    #     print("我是Father2")

    # def __str__(self):
    #     return 'Father2'
    
    # def walk(self):
    #     print('Father2')
    pass

class Son(Father2, Father1):
    def __init__(self):
        # super().__init__()
        # print("我是Son")
        pass

    # def walk(self):
    #     print('Son')

    def Father1_walk(self):
        super().walk()

    # def Father2_walk(self):
    #     Father2.walk(self) 

    def __str__(self):
        return 'Son'
    

son1 = Son()
son1.Father1_walk()
