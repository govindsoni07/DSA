def linear_serach(nums,key):
    for i in range(len(nums)):
        if nums[i]==key:
            return f"Found at {i+1} Position"
    else:
        return "Not Found"

nums=[100,2,45,66,78,80]
print(nums)
key=int(input("Enter a no. to serach : "))
print(linear_serach(nums,key))