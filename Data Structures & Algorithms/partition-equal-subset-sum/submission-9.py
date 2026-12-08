class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0: return False

        target = total // 2
        sumSet = {0}
        for n in nums:
            temp = sumSet.copy()
            for t in sumSet:
                if n + t == target:
                    return True
                elif n + t > target:
                    continue
                temp.add(n + t)
            sumSet = temp
        
        return False
                
                
                
