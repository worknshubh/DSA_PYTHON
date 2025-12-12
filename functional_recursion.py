# def print_name(num,target,word):
#     if(num>target):
#         return;
#     else:
#         print(word)
#         num +=1;
#         return print_name(num,target,word)
    

# print_name(0,4,"shubham")

# Sum of N Nstural Number

# def sum(target,value=0,count=1):
#     if count>target:
#         print(value)
#         return
#     else:
#         value = value+count
#         count = count+1
#         return sum(target,value,count)
    
# sum(5)


# #reverse an array using recursion 

# arr = [5,7,3,2,6,1,5,9]

# def reversing(num,start,end):
#     if start>end:
#         return num
#     else:
#         num[start],num[end] = num[end],num[start]
#         start+=1
#         end-=1
#         return reversing(num,start,end)


# x = reversing(arr,0,len(arr)-1)
# print(x)

# Check if a strig is palindrome or not

# def checking(stringg,start,end,flag=1):
#     if(start==end):
#         if flag==1:
#             return "Yes it's an palindrome"
#         else:
#             return " No it's not an palindrome"
#     else:
#         if stringg[start]==stringg[end]:
#             start+=1
#             end-=1
#             return checking(stringg,start,end,flag)
#         else:
#             start=end
#             flag=0
#             return checking(stringg,start,end,flag)
        
# x = checking("abcda",0,4,1)
# print(x)

# Fibonacci uding recursion 

# def fibo(target,first = 0,second = 1,count = 0):
#     if count >= target:
#         return first
#     else:
#         temp = first+second
#         first = second
#         second = temp
#         count = count+1
#         return fibo(target,first,second,count)
    
# x = fibo(7)
# print(x)