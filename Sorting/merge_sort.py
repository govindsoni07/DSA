def merge_array(left,right):
    result=[]
    n=len(left)
    m=len(right)
    i=0
    j=0

    while i<n and j<m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i<n:
        while i<n:
            result.append(left[i])
            i+=1
    else:
        while j<m:
            result.append(right[j])
            j+=1
    return result

def merge_sort(nums):
    if len(nums)<=1:
        return nums
    mid=len(nums)//2
    left_arr=nums[:mid]
    right_arr=nums[mid:]
    left=merge_sort(left_arr)
    right=merge_sort(right_arr)

    return merge_array(left,right)


nums=[10330,49,1,88,18,10]
print("Before Sorted : ",nums)
print("After Sorted : ",merge_sort(nums))
