class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        self.total = 0

        def helper(i, curCalc):
            # base case
            if i == len(nums):
                self.total += curCalc
                return
            
            # include cur num
            helper(i + 1, curCalc ^ nums[i])
            # exclude cur num
            helper(i + 1, curCalc)

            return
        
        helper(0, 0)
        return self.total