# n=int(input("Enter the row:"))
# for i in range(n):     #outer loop helps to increase the row ,it will increment after the value passed 
#     for j in range(n):     #inner loop is for colounms increment
#         print('*',end=' ')   #end is for overighting a new line
#     print()          #print here is to print the star pattern in a new line not all together in a single line
    
# #pattern for upper triangle
# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end='')
#     n-=1
#     print()

#for lower traingle 
# n=int(input("enter the row:"))
# for i in range(n):
#     for j in range(n):
#         print("*",end='')
#     n-=1
#     print()


n=5
for i in range(n):
    for j in range(i-1):
        print("*",end='')
    print()
        