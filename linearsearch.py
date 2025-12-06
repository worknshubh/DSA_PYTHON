nums = [10,23,13,54,67,43,45]
flag = -1;
count = 0;

def LinearSearch(arr,n):
    global flag,count
    for i in arr:
    
        if(i==n):
            flag = 1;
            break;
        count = count+1
    if(flag==1):
        print(f"Item found at {count} index")
    else:
        print("Not Found")

LinearSearch(nums,33)