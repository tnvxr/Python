# a=4+5j
# print(type(a))
# b=5.4
# print(b)
# name="tanveer"
# print(name[0:7:2],name[0:7])
# a=input("enter you number")
# result=a*2
# print(result)


# print(a[0:7])
# name = "Tanveer"
# age="19"
# a="Bhaiya Hello"
# b=int(input("Enter your number"))
# print(name,a)
# print("my name is",name)
# print(b**2)

# print(f"my name is {name} and my age is {age}")  #this is formated string


#driving age 
# a=int(input("My age is: "))
# if a>=18:
#     print("you are eligible to drive")
# else:
#     print("you are not eligible to drive at this age")



# a=12
# b=20
# print(a+b)
# print(5**200)


# print(True != False)
# print((443==443) != (445==435))

# a, b, c= map(int,input().split())
# print(a,b,c)

# print("hello world")
# for i in range(1,6):
#     print("*")
 

# a="Tanveer"
# print(len(a))

# for i in range(len(a)):
#          print(a[i])

# a=sum(i for i in range(0,51) if i%3==0 or i%5==0)
 




# list=[82, 15, 4, 95, 36, 32, 29, 18, 95, 14, 87, 95, 70, 12, 76, 55, 5, 4, 12, 28, 30, 65, 78, 4, 72, 26, 92, 84, 90, 70, 54, 29, 58, 76, 36, 1, 98, 21, 90, 55, 44, 36, 20, 28, 98, 44, 14, 12, 49, 13, 46, 45, 78, 34, 6, 94, 59, 69, 16, 49, 11, 71, 38, 81, 80, 47, 74, 25, 91, 9, 6, 85, 30, 99, 38, 11, 30, 13, 49, 36, 59, 82, 47, 21, 48, 46, 27, 86, 35, 90, 88, 83, 10, 78, 82, 22, 69, 94, 32, 21]       
# larg=list[0]
# seclarg=list[0]
# for i in range(len(list)):
#     if list[i]>larg:
#         larg=list[i]
#     elif list[i]>seclarg:
#         seclarg=list[i]
# print(f"{larg} and {seclarg}")

# import random
# random.seed(43)
# numbers = [random.randint(1, 100) for _ in range(100)]
# print(numbers)


# a={1,4,5,6,7,2,3,4,5}
# # for i in a:
# #     print(i)
# # a[2]=12
# a.remove(4)
# print(a)

# a=int(0)
# b=int(1)
# next=int()
# n=int(input("Enter the number"))
# print(a)
# print(b)
# for i in range(a,n):
#     next=a+b
#     print(next)
#     a=b
#     b=next

# a=int(0)
# b=int(1)
# next=int()
# n=int(input("Enter the number"))

# for i in range(a,n):
#     next=a+b
#     a=b
#     b=next
# print(next)


r=3
c=3
matrix=[[int(input(f"Enter [{i}][{j}]") )for j in range(1,c+1)]for i in range(1,r+1)]
print(matrix)
r2=3
c2=3
matrix2=[[int(input(f"Enter [{i}][{j}]") )for j in range(c2)]for i in range(r2)]
print(matrix2)

print("Enter the elements of matrix 1:")
a = []
for i in range(3):
    row = []
    for j in range(3):
        val = int(input(f"a[{i}][{j}]: "))
        row.append(val)
    a.append(row)

print("\nEnter elements of matrix 2:")
b = []
for i in range(3):
    row = []
    for j in range(3):
        val = int(input(f"b[{i}][{j}]: "))
        row.append(val)
    b.append(row)
mul = [[0 for j in range(3)] for i in range(3)]

for i in range(3):
    for j in range(3):
        mul[i][j] = 0
        for k in range(3):
            mul[i][j] += a[i][k] * b[k][j]

print("\nThe result after multiplication is:")
for i in range(3):
    for j in range(3):
        print(mul[i][j], end="\t")
    print()
    



print(sum(i for i in range(0,)))