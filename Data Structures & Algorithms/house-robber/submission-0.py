class Solution:
    def rob(self, nums: List[int]) -> int:
        house1, house2 = 0, 0
        for num in nums:
            tmp = max(num + house1, house2)
            house1 = house2
            house2 = tmp
        return house2
        