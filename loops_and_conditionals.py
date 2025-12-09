# x=1
# while (x<101):#omar's goofy ahh way
#   #  print(x)
#     if (x % 2 == 1):
#         print(x)
#     x+=1
# x = 1 #ell's way
# while(x < 101):
#     print(x)
#     x += 2
x = 54
while (x % 7 !=0):
    number = int(input("put in a random number:"))
    x = x + number
    print (x)
    if (x % 7 == 0):
        print ("DONE")
    elif (x % 7 != 0):
        x = 54

x = 54
while(x % 7 != 0):
    x = 54
    number = int(input("enter number: "))
    x += number
    print(x)
print("DONE")
