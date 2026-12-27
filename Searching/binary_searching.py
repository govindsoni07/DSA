# arrays must be sorted in ascending or descending

def binary_search(nums,key):
    low=0
    high=len(nums)-1
    while low<=high:
        mid=(low+high)//2
        if nums[mid]==key:
            return f"Found at {mid+1} position"
        elif nums[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return "Not Found"
    

nums=[10,20,30,40,55,67,89,99,100]
print(nums)
key=int(input("Enter a no. to search : "))
print(binary_search(nums,key))