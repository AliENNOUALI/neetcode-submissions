class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hsh = {}
        n = len(nums)
        for num in nums:
            hsh[num] = 1 + hsh.get(num,0)
            if hsh[num] > n/2:
                return num
            





        