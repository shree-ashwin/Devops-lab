def remove_duplicates(nums):
    return len(list(set(nums)))

nums = [1,1,2,2,3]
print(remove_duplicates(nums))
