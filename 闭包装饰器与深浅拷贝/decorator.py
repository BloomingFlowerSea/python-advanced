import time

# # 多个装饰器的执行顺序：从内到外
# def timer_decorator(func):

#     def wrapper():
#         print('*' * 23)
#         print("计时装饰器")
#         start = time.time()
#         func()
#         end = time.time()
#         print(f"函数执行时间: {end - start} 秒")    
#         print('*' * 23)
#     return wrapper

# @timer_decorator
# def work():
#     print("正在工作...")


# def out_side(func):

#     def wrapper():
#         print('*' * 23)
#         print("外部装饰器")
#         func()
#         print('*' * 23)
#     return wrapper

# @timer_decorator
# @out_side
# def my_add():
#     print("正在执行 my_add 函数...")

# 带有参数的装饰器

def fun1(a):
    def timer_decorator(func):
        def wrapper(*args, **kwargs):
            print('*' * 23)
            print("计时装饰器")
            start = time.time()
            print(a + func(*args, **kwargs))
            end = time.time()
            print(f"函数执行时间: {end - start} 秒")    
            print('*' * 23)
        return wrapper

    return timer_decorator

@fun1(100000)
def fun2(*args, **kwargs):
    print("正在执行 fun2 函数...")
    return sum(args)


if __name__ == "__main__":
    print(f"装饰器带参数的示例：{fun2(1, 2, 3)}")