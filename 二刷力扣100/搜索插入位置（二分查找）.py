"""
给定一个排序数组和一个目标值，在数组中找到目标值，并返回其索引。如果目标值不存在于数组中，返回它将会被按顺序插入的位置

本题的难点在于如果目标值不存在这个数组中，那它的位置跟谁有关？
返回 left  -- left指向的是第一个大于目标值的位置！
"""
def searchInsert(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1

    while (left <= right):
        mid  = (left + right) // 2
        if (target == nums[mid]):
            return mid
        elif (target > nums[mid]):
            left = mid + 1
        else:
            right = mid - 1
    return left

# 测试
if __name__ == '__main__':
    nums = [1, 3, 5, 6]
    target = 7
    print(searchInsert(nums, target))
