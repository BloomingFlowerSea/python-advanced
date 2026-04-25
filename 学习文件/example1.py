class student:
    def __init__(self, weight):
        self.weight = weight


    def run(self):
        self.weight -= 0.5


    def eat(self):
        self.weight += 2


    def __str__(self):
        return f'体重为{self.weight}kg的学生'



if __name__ == '__main__':
    xiaomin = student(100)
    print(xiaomin)

    xiaomin.run()
    xiaomin.run()

    print(xiaomin)

    xiaomin.eat()
    xiaomin.eat()

    print(xiaomin)