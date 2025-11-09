user = 'chaiaurcode'


def test():
    pass

def func():
    user= 'chai'
    print(user)
    return 1

print(user)

print(func())

x =99

def Func2(y):
    z = x+y
    return z


print(Func2(1))

def f1():
    x = 88
    def F2():
        print(x)
    F2()
f1()

print("new Answer----------------------------")
def CheckNum(num):

    def xxx(x):
        return x**num
    return xxx

f = CheckNum(2)
g = CheckNum(3)

print(f(3))
print(g(3))
