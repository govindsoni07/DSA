def bubble_sort(nums):
    n=len(nums)
    for i in range(n):
        is_swaped=False
        for j in range(n-i-1):
            if nums[j]>nums[j+1]:
                nums[j],nums[j+1]=nums[j+1],nums[j]
                is_swaped=True
        if is_swaped==False:
            break
    return nums

nums=[10,99,67,5,11,1]
print("Before Sorted : ",nums)
print("After Sorted : ",bubble_sort(nums))