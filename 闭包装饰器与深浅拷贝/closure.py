def fn_outer():
    x = 1

    def fn_inner():
        b = x
        b = b + 1

        print(f'x = {x}')
        print(f'b = {b}')

    return fn_inner



    def inner(b):
        return a + b

    return inner
b = 1

def test():
    global b
    b = b + 1
    print(f'b = {b}')


if __name__ == '__main__':
    for i in range(2):
        test()