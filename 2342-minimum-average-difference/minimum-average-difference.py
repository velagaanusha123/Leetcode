class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        arr = []
        sum1 = 0
        a = sum(nums)
        for i in range(len(nums)):
            sum1 += nums[i]
            sum2 = a - sum1
            val = sum1 // (i+1)
            if i == (len(nums) - 1):
                val1 = 0
            else:
                val1 = sum2 // (len(nums) - i - 1)
            result = abs(val - val1 )
            arr.append(result)
        return arr.index(min(arr)) 
 

        