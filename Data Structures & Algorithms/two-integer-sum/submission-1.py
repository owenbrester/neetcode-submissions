class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        firstNum = 0
        runs = 1
        total = 0

        for i in range(len(nums)):
            firstNum = nums[i]
            for j in range(i + 1, len(nums)):
                total = firstNum + nums[j]
                if total == target:
                    return [i, j]
            runs += 1