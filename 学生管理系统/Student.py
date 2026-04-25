"""
该文件用于记录学生类，学生的属性有：
姓名，年龄，性别，手机号，描述信息
"""


class Student:
    # 初始化方法，创建学生对象时需要传入姓名，年龄，性别，手机号，描述信息
    def __init__(self, name, age, gender, phone, desc):
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.desc = desc


    def __str__(self):
        return f'姓名：{self.name}, 年龄：{self.age}, 性别：{self.gender}, 手机号：{self.phone}, 描述信息：{self.desc}'



if __name__ == "__main__":
    student1 = Student("张三", 20, "男", "12345678901", "这是一个学生")
    student2 = Student("李四", 22, "女", "10987654321", "这是另一个学生")
    
    print(student1)
    print(student2)