nums = [10,23,13,54,67,43,45]

nums.sort()

# def BinarySearch(arr,start,end,target):
#     if start>end:
#         return -1;
#     mid = (start+end)//2;
#     if arr[mid] == target:
#         return mid;
#     else:
#         if arr[mid]>target:
#             return BinarySearch(arr,start,mid-1,target)
#         elif arr[mid]<target:
#             return BinarySearch(arr,mid+1,end,target)
#         else:
#             return -1;

# result = BinarySearch(nums,0,len(nums)-1,55)
# print(nums)
# print(result)


def BinarySearch(arr,start,size,target):
    end = size-1;
    while start<=end:
        mid = (start+end)//2;
        if arr[mid] == target:
            return mid;
        elif arr[mid]>target:
            end = mid-1;
        elif arr[mid]<target:
            start = mid+1;
        else:
            return -1;
    return -1;

result = BinarySearch(nums,0,len(nums),10)
print(nums)
print(result)