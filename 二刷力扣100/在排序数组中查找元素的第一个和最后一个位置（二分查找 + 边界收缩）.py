"""
本题目要求了时间复杂度，很自然想到二分查找。
核心思路：分别找 target的左边界和右边界，做两次二分

关键点：普通二分找到 target 就可以了，但这里即使找到了也不能停，要继续往一边收缩来锁定边界。

找左边界：
nums[mid] == target的时候，不要停，记录答案后让 right = mid - 1继续往左找

找有边界同理：
nums[mid] == target的时候，不要停，记录答案后让 left = mid + 1继续往右找
"""

from typing import List

def searchRange(nums: List[int], target: int) -> List[int]:
    def findLeft(nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if (target <= nums[mid]):
                right = mid - 1
            else:
                left = mid + 1
        return left

    def findRight(nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if (target >= nums[mid]):
                left = mid + 1
            else:
                right = mid - 1
        return right

    left, right = findLeft(nums, target), findRight(nums, target)

    if left <= right:
        return [left, right]
    return [-1, -1]

# 测试
if __name__ == '__main__':
    nums = [5, 7, 7, 8, 8, 10]
    target = 8
    print(searchRange(nums, target))
