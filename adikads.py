#task 1
num = int(input("number: "))
def digits(num):
    if num < 10:
        print(num)
        return
    digits(num // 10)
    print(num % 10, end = " ")
digits(num)
    
#task 2
n1 = int(input("n1: "))
n2 = []
for i in range(n1):
    n2.append(int(input("n2: ")))
def avg(n2 ,n1):
    if n1 == 0:
        return 0
    return n2[n1 - 1] + avg(n2, n1 - 1)
sum = avg(n2, n1)
print(sum / n1)

#task 3
n3 = int(input("n3: "))
def func(n3, i = 2):
    if n3 <= 1:
        return False
    if n3 % i == 0:
        return False
    if i * i > n3:
        return True
    return func(n3, i + 1)
if func(n3):
    print("Prime")
else:
    print("Composite")

#task 4
n = int(input("n: "))
def fact(n):
    if n <= 0:
        return 1
    return n * fact(n - 1)
print(fact(n))


#task 5 
def fib(n4):
    if n4 <= 0:
        return 0
    if n4 == 1:
        return 1
    return fib(n4 - 1) + fib(n4 - 2)
n4 = int(input("n4: "))
print(fib(n4))

#task 6
n5 = int(input("n5: "))
n6 = int(input("n6: "))
def darije(n5, n6):
    if n6 == 0:
        return 1
    return n5 * darije(n5, n6 - 1)
print(darije(n5, n6))

#task 7
n7 = int(input("n7: "))
n8 = []
def massoku(n7, n8):
    if n7 == 0:
        return n8
    n8.append(int(input("n8: ")))
    return massoku(n7 - 1, n8)

def reverse_massoku(n8):
    if not n8:
        return []
    return [n8[-1]] + reverse_massoku(n8[:-1])      
print(reverse_massoku(massoku(n7, n8)))

#task 8
n9 = input("n9: ")
def san(n9):
    if n9 == "":
        return "Yes"
    if not n9[0].isdigit():
        return "No"
    return san(n9[1:])
print(san(n9))

#task 9
n10 = input("n10: ")
def sanau(n10):
    if n10 == "":
        return 0
    return 1 + sanau(n10[1:])
print(sanau(n10))

#task 10
n11 = int(input("n11: "))
n12 = int(input("n12: "))
def gcd(n11, n12):
    if n12 == 0:
        return n11
    return gcd(n12, n11 % n12)
print(gcd(n11, n12))
