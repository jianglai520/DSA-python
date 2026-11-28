from typing import List

"""
何为时间复杂度？
就是算法执行时间随输入规模增长而变化的趋势。
该方法在时间复杂度上 O(m * n) -- 不符合题目要求（但注意本题目中的二维数组转一个的两层列表推导式的写法）
"""

def searchMatrix(matrix: List[List[int]], target: int) -> bool:
    matrix = [num for row in matrix for num in row]
    left, right = 0, len(matrix) - 1

    while (left <= right):
        mid = (left + right) // 2
        if (target == matrix[mid]):
            return True
        elif (target > matrix[mid]):
            left = mid + 1
        else:
            right = mid - 1
    return False


# 测试
if __name__ == '__main__':
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    target = 3
    print(searchMatrix(matrix, target))