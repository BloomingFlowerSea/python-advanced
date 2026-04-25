from Student import Student
import os


class StudentCMS:
    def __init__(self):
        self.stu_list = []
    
    def show_view(self):
        
        print('*' * 23)
        print('学生管理系统V2.0')
        print('1. 添加学生')
        print('2. 删除学生')
        print('3. 修改学生信息')
        print('4. 查询单个学生信息')
        print('5. 查询所有学生信息')
        print('6. 保存学生信息')
        print('0. 退出系统')
        print('*' * 23)

    def add_student(self):
        name = input('请输入学生姓名：')
        age = input('请输入学生年龄：')
        gender = input('请输入学生性别：')
        phone = input('请输入学生手机号：')
        desc = input('请输入学生描述信息：')
        stu = Student(name, age, gender, phone, desc)
        self.stu_list.append(stu)
        print(f'添加{stu.name}成功！\n')

    def del_student(self):
        name = input('请输入要删除的学生姓名：')
        ok = False
        for stu in self.stu_list:
            if stu.name == name:
                self.stu_list.remove(stu)
                print(f'删除{stu.name}成功！\n')
                ok = True
                break
        if not ok:
            print(f'未找到{name}学生！\n')

    def update_student(self):
        name = input('请输入要修改的学生姓名：')
        ok = False
        for stu in self.stu_list:
            if stu.name == name:
                age = input('请输入学生年龄：')
                gender = input('请输入学生性别：')
                phone = input('请输入学生手机号：')
                desc = input('请输入学生描述信息：')
                stu.age = age
                stu.gender = gender
                stu.phone = phone
                stu.desc = desc
                print(f'修改{stu.name}信息成功！\n')
                ok = True
                break
        if not ok:
            print(f'未找到{name}学生！\n')

    def search_one_student(self):
        name = input('请输入要查询的学生姓名：')
        for stu in self.stu_list:
            if stu.name == name:
                print(stu)
                return
        print(f'未找到{name}学生！\n')

    def search_all_student(self):
        if not self.stu_list:
            print('没有学生信息！\n')
            return
        for stu in self.stu_list:
            print(stu)

    def save_student(self):
        with open('students.txt', 'w', encoding='utf-8') as f:
            for stu in self.stu_list:
                f.write(f'{stu.name},{stu.age},{stu.gender},{stu.phone},{stu.desc}\n')

    def load_student(self):
        if not os.path.exists('students.txt'):
            return
        with open('students.txt', 'r', encoding='utf-8') as f:
            for line in f:
                name, age, gender, phone, desc = line.strip().split(',')
                stu = Student(name, age, gender, phone, desc)
                self.stu_list.append(stu)

    def start(self):
        self.load_student()
        while True:
            self.show_view()
            choice = input('请输入操作编号：')
            if choice == '1':
                print('添加学生信息\n')
                self.add_student()
            elif choice == '2':
                print('删除学生信息\n')
                self.del_student()
            elif choice == '3':
                print('修改学生信息\n')
                self.update_student()   
            elif choice == '4':
                print('查询单个学生信息\n')
                self.search_one_student()
            elif choice == '5':
                print('查询所有学生信息\n')
                self.search_all_student()
            elif choice == '6':
                print('保存学生信息\n')
                self.save_student()
            elif choice == '0':
                sure = input('确定要退出系统吗？（y/n）')
                if sure.lower() == 'y':
                    print('谢谢使用，再见！')
                    break
            else:
                print('输入错误，请重新输入\n')
            # os.system('cls' if os.name == 'nt' else 'clear')
            
            