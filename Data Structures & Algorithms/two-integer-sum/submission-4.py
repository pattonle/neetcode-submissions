class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = {}
        final = []
        for i,n in enumerate(nums):
            compliment = target - n
            if compliment in m:
                final = [m[compliment],i]
            else:
                m[n] = i
        return final



        