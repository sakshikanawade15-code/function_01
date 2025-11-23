class Sum:
    def mySum(self, a, b):
        return a + b

obj1 = Sum()
n1 = int(input("Obj1 Num1: "))
n2 = int(input("Obj1 Num2: "))
s1 = obj1.mySum(n1, n2)

obj2 = Sum()
n3 = int(input("Obj2 Num1: "))
n4 = int(input("Obj2 Num2: "))
s2 = obj2.mySum(n3, n4)

print("Sum1:", s1)
print("Sum2:", s2)

total = s1 + s2

if total % 2 == 0:
    print("Even")
else:
    print("Odd")
