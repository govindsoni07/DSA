def partitionn(nums, low, high):
    pivot = nums[low]
    i = low
    j = high

    while i < j:

        while i <= high - 1 and nums[i] <= pivot:
            i += 1

        while j >= low + 1 and nums[j] > pivot:
            j -= 1

        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    nums[low], nums[j] = nums[j], nums[low]

    return j


def quick_sort(nums, low, high):
    if low < high:
        p = partitionn(nums, low, high)

        quick_sort(nums, low, p - 1)
        quick_sort(nums, p + 1, high)

    return nums


nums = [10330, 49, 1, 88, 18, 10]

print("Before Sorting:", nums)
quick_sort(nums, 0, len(nums) - 1)
print("After Sorting:", nums)