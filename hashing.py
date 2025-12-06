
nums = [5,3,2,2,1,5,5,7,5,10]
nums = sorted(nums)
hash_list = [0]*(nums[len(nums)-1]+1)

for i in nums:
    if hash_list[i]!=0:
        hash_list[i]+=1
    else:
        hash_list[i]=1;

print(hash_list)