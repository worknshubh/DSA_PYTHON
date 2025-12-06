# sum of all digits

# num = 5873
# s = 0
# n = num

# while n>0:
#     r = n%10;
#     s = s+r;
#     n = n//10;

# print(s)


# Count Digits

# count = 0;
# n = num;

# while n>0:
#     count = count+1;
#     n = n//10;
# print(count)

# from math import *

# count = int(log10(num)+1)

# print(count)


# palindrome 

# num = 111

# r = 0;
# s = 0;

# n = num;

# while n>0:
#     r = n%10;
#     s = (s*10)+r;
#     n = n//10;

# if s == num:
#     print("Yes palindrome")
# else:
#     print("Not Palindrome")

# name = "nitin"
# x = len(name)
# flag = -1;
# start = 0;
# end = x-1;

# while start<end:
#     if name[start]==name[end]:
#         start+=1;
#         end-=1;
#         flag = 1;
#     else:
#         print("Not a palindrome")
#         break

# if flag == 1:
#     print("Palindrome")

# name = "nitin"
# name_reversed = name[::-1]
# print(name_reversed)


# ArmStrong Number

# num = 1634
# # size = str(num)
# # print(len(size))

# size = 0;
# x = num;
# while x>0:
#     size = size+1;
#     x = x//10
# temp = num

# s = 0
# while temp>0:
#     r = temp%10;
#     s = s+(r**size)
#     temp = temp//10;

# if(s==num):
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")


#Prime Factors
# num = 36;
# for i in range(1,num+1//2):
#     if num%i==0:
#         print(i)
# print(num)
