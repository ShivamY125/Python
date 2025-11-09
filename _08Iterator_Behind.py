import time

print("chai is here")
print(time.strftime("%H:%M:%S", time.localtime()))

mylist = [1,2,3,4]
I=iter(mylist)
print(I.__next__())
print(I.__next__())
print(I.__next__())

myList = [1,2,3,4]

I = iter(mylist);

print(I.__next__())
print(I)

f = open('chai.py')
print(iter(f) is f)

